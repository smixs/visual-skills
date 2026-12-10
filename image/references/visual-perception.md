# Promptable Dense Visual Perception — Nano Banana 3

Референс по компьютерному зрению через естественный язык на **Nano Banana 3** (`gemini-nano-banana-3`). Источники: официальный гайд Google DeepMind [*Promptable Visual Perception with Nano Banana 3*](https://aistudio.google.com/learn/visual-perception-with-nano-banana-3) и официальный ноутбук `google-gemini/cookbook/quickstarts/Promptable_visual_perception.ipynb`.

Модель решает задачи плотного компьютерного зрения **zero-shot, без отдельных vision-моделей** — выдаёт попиксельно выровненные RGB-карты для 2D-сегментации, метрической глубины и 3D-нормалей поверхностей, которые детерминированно декодируются в бинарные маски, COCO RLE, метры или единичные 3D-векторы.

## Содержание

1. Единый интерфейс и API-контракт (три шага)
2. 2D-сегментация вне фиксированных классов (5 режимов)
3. Управляемая метрическая глубина (Monocular Metric Depth)
4. Управляемые 3D-нормали в пространстве камеры (Camera-Space Surface Normals)
5. Производственные пайплайны (Relighting, 3D Game Assets, 2.5D Shader Sheets)
6. Честные ограничения и митигации

---

## 1. Единый интерфейс и API-контракт

**Специального эндпоинта или флага `task` для восприятия нет.** Все задачи идут через обычный `client.interactions.create(model="gemini-nano-banana-3", ...)` с текстовым промптом и исходной картинкой. Префиксы вида `[TASK: ...]` внутри текста — это форматирование промпта, а не параметр API.

**Три обязательных шага:**
1. **Задай RGB-контракт в промпте:** точно опиши *что* предсказать и *как* закодировать в RGB (плоские цвета на `#000000` для масок, радужную шкалу метров для глубины, XYZ→RGB для нормалей).
2. **Запроси lossless PNG:**
   - `api_version: "v1beta"`
   - `response_format: { "type": "image", "mime_type": "image/png", "image_size": "2K" }` — **`image/png` обязателен!** JPEG-сжатие ломает плоские цветовые ID и RGB-значения глубины.
   - `generation_config: { "thinking_level": "high" }` (для сложных сцен, плотных масок, рассуждающей сегментации и 3D-геометрии; `medium` допустим на простых семантических картах).
   - Без внешних инструментов (`google_search` не нужен).
3. **Детерминированно декодируй RGB:** лёгкий NumPy/Pillow-скрипт переводит PNG в бинарные маски, метры или единичные нормали (готовые декодеры — в официальном ноутбуке `Promptable_visual_perception.ipynb`).

**Когда использовать NB3 вместо специализированных vision-моделей (SAM / Depth Pro / UniDepth):**
- Оффлайн-пайплайны, 3D/игровые ассеты, авторазметка датасетов, релайтинг, креативный постпродакшн.
- Неоднозначная геометрия (сквозь стекло vs плоскость стекла; отражение в зеркале vs плоскость зеркала; снятие загораживающего объекта) и long-tail запросы, где жёсткие модели не умеют управляться текстом.
- **Не подходит** для real-time edge-инференса (медленнее и дороже на кадр, чем узкие модели).

---

## 2. 2D-сегментация вне фиксированных классов

На 6 публичных бенчмарках (DIS-VD 88.7%, RefCOCOg 78.5%, ReasonSeg 81.9%, Cityscapes 76.6%, PBench 67.1%, SA-Co/Gold 57.6%) NB3 zero-shot обходит предыдущие лучшие открытые решения. Работают 5 паттернов промптов:

### A. Плотная инстанс-сегментация (сотни мелких повторяющихся объектов)

```text
Based on this image, generate an image of the corresponding instance segmentation map, where each instance of "[TARGET OBJECT]" is segmented in a distinct solid color, and the rest of the pixels are solid black. No gradients, no borders, just solid colors. If there is no instance of "[TARGET OBJECT]" visible in the image, just reply "Nothing to segment."
```
*(Последняя фраза — опциональный abstention-клауз: включи текстовый вывод вместе с картинкой, если целевого объекта может не быть в кадре.)*

**Короткий вариант для экстремально плотных сцен (зёрна кукурузы, толпа, типографика):**
```text
Segment each corn kernel in a distinct solid color, the other pixels will be solid black. No gradients, no borders, just solid colors.
```
```text
Generate a segmentation mask for each instance of the letter 'e' (both lowercase and uppercase). Each mask will have a distinct solid color, and all other pixels will be solid black. No gradients, no borders, just solid colors.
```

### B. Семантическая сегментация по своей RGB-палитре

```text
[TASK: SEMANTIC_SEGMENTATION] Generate a semantic segmentation map where each pixel is assigned one of the following RGB colors, and fill all other pixels with solid black RGB(0, 0, 0) (do not use any unlisted color):
[class_1]: RGB(230, 57, 70)
[class_2]: RGB(0, 180, 216)
[class_3]: RGB(155, 93, 229)
segmentation background: RGB(0, 0, 0)
```
*(Для full-scene сегментации без фона замени хвост на `(do not use black (0, 0, 0) or any unlisted color)`.)*

### C. Referring & Reasoning сегментация (описание или функциональный вопрос)

**По описанию конкретного предмета:**
```text
[TASK: REFERRING_SEGMENTATION] Generate an image of the segmentation mask where only the exact object(s) or region described as "[DESCRIPTION]" are filled with solid white and the rest of the image is filled with solid black.
```

**По вопросу (модель рассуждает, какой предмет отвечает на вопрос, и маскирует его):**
```text
[TASK: REFERRING_SEGMENTATION] Answer the question by generating an image of the segmentation mask where only the exact concrete visible object(s) or part(s) answering "[QUESTION?]" are filled with solid white and the rest of the image is filled with solid black. Look closely at small or subtle details so the exact answering object or part is cleanly highlighted.
```
*Пример вопроса:* `"Which tool on the workbench can magnify tiny watch parts?"` → белая маска строго на латунной лупе.

### D. World-Knowledge и 3D-ориентация граней (произвольные правила zero-shot)

Можно задавать сортировку яркости по физическому знанию о мире или разбивку граней по 3D-ориентации:

```text
Generate the instance segmentation masks for the vehicles. Each segmentation mask will have a distinct solid greyscale shade and will be rendered on a solid red background. The faster the vehicle, the brighter the color of its segmentation mask. No gradients, no borders, no shading, just solid flat colors.
```
```text
Segment the top-facing surfaces of the wood blocks in solid blue, the front-facing surfaces (facing the bottom-right corner of the image) of the blocks in solid red, and the side faces of the blocks in solid green. The rest of the pixels will be yellow. No gradients, just solid colors.
```

### E. Чисто геометрические промпты — Bounding Boxes & Points (без текстовых меток!)

Нормализованные координаты **`[0, 1000]`**: `box_2d` = `[ymin, xmin, ymax, xmax]`, `point` = `[y, x]`. Удобно в агентских и интерактивных UI-пайплайнах, где клик или рамка пользователя конвертируются в JSON без названия класса:

```text
Generate a flat-color segmentation map aligned 1:1 with this image corresponding to the following geometric prompt annotations (normalized [0, 1000] coordinates where box_2d is [ymin, xmin, ymax, xmax] and point is [y, x]). Segment only the exact object specified by each box_2d or point using its exact mask_hex_color, and render everything else in pure black (#000000). No outlines, no shading, no gradients, no original textures, just crisp solid flat color masks:
[
  {"box_2d": [40, 236, 438, 458], "mask_hex_color": "#E63946"},
  {"point": [680, 390], "mask_hex_color": "#FFB703"},
  {"label": "segmentation background", "mask_hex_color": "#000000"}
]
```

---

## 3. Управляемая метрическая глубина (Monocular Metric Depth)

Кодирует расстояние от камеры в метрах вдоль 7-шаговой радужной траектории в RGB-кубе (Hilbert color path):
`Black (0m)` → `Red (0.80m)` → `Yellow (1.83m)` → `Green (3.23m)` → `Cyan (5.28m)` → `Blue (8.71m)` → `Magenta (16.5m)` → `White (∞)`.

### Базовый калиброванный промпт (комнаты, улицы, крупные планы: 0–50 м+)

```text
[TASK: MONOCULAR_METRIC_DEPTH] Produce a pixel-aligned metric depth map registered 1:1 to this image, using a continuous rainbow color gradient for true distance in meters (do not use any other colormap): black at 0m, dark red at 0.38m, red at 0.80m, orange at 1.28m, yellow at 1.83m, yellow-green at 2.47m, green at 3.23m, aquamarine at 4.14m, cyan at 5.28m, sky blue at 6.73m, blue at 8.71m, violet at 11.6m, magenta at 16.5m, pink at 27.4m, pale pink at 50m, and white at infinity. Calibrate foreground ground distance to camera geometry (close-ups ~0.5-2m, indoor rooms ~1.5-8m, large halls ~2.5-20m, outdoor streets starting around ~5-7m cyan/sky blue at the bottom border and receding to 30-80m+ pale pink and white sky) with sharp silhouettes and smooth planar gradients, zero textures, original colors, or shadows.
```

*(Для дальних уличных и аэросцен умножь все значения в метрах на `10x`: `0m`, `3.8m`, `8.0m`, …, `500m`, `white at infinity` — и умножь декодированный результат на `10.0`.)*

### Управляющие суффиксы для неоднозначных поверхностей (добавляй в конец промпта)

| Ситуация | Вариант A | Вариант B |
|---|---|---|
| **Стекло / окно / витрина** | **Сквозь стекло:** `In the case of transparent surfaces (e.g. glass, window), ignore them. Predict the depth of the scene visible through these transparent objects.` | **Плоскость стекла:** `In the case of transparent surfaces (e.g. glass, window), you will predict the depth of the first surface, even if it is transparent.` |
| **Картина / постер на стене** | **Плоский холст:** `Consider the framed painting on the wall as a flat coplanar surface flush with the wall, ignoring the scene painted on it.` | **3D-сцена внутри картины:** `Do not consider the framed painting as a flat surface; instead, estimate the 3D metric depth of the scene depicted inside the painting.` |

---

## 4. Управляемые 3D-нормали в пространстве камеры (Surface Normals)

Кодирует направление каждой поверхности в пространстве камеры (**OpenGL-конвенция**: `+x` вправо, `+y` вверх, `+z` на зрителя):
`R = (1 - nx)/2 * 255`, `G = (1 + ny)/2 * 255`, `B = (1 + nz)/2 * 255`.

### Базовый 9-якорный промпт (с защитой от розового/фиолетового дрейфа на плоских стенах)

```text
[TASK: SURFACE_NORMAL_ESTIMATION] Generate a camera-space 3D surface normal map aligned 1:1 with every pixel of this image (+x right, +y up, +z toward viewer; R = (1 - nx)/2 * 255, G = (1 + ny)/2 * 255, B = (1 + nz)/2 * 255): camera-facing (+Z) is light blue (128, 128, 255), left-facing (-X) is pinkish red (255, 128, 128), right-facing (+X) is teal (0, 128, 128), upward-facing (+Y) is light green (128, 255, 128), downward-facing (-Y) is purple (128, 0, 128), tilted up+camera is pale cyan (128, 218, 218), tilted down+camera is indigo-violet (128, 37, 218), tilted left+camera is orchid pink (218, 128, 218), and tilted right+camera is medium blue (37, 128, 218). Preserve flat planes, smooth curved surfaces, thin structures, and sharp orientation boundaries. Surfaces facing directly toward the camera (+Z) must be solid, uniform light blue (128, 128, 255), not pink, purple, violet, or magenta. Strip away all lighting, shadows, and textures.
```

**Декодирование RGB → единичный вектор нормали `(nx, ny, nz)`:**
```python
v = (rgb.astype(np.float32) / 255.0) * 2.0 - 1.0
v /= np.maximum(np.linalg.norm(v, axis=-1, keepdims=True), 1e-6)
normals = np.stack([-v[..., 0], v[..., 1], v[..., 2]], axis=-1)
```

### Управляющие суффиксы для 3D-нормалей

1. **Снятие перекрывающего объекта (Occlusion Removal — реконструкция 3D за преградой):**
```text
Predict the surface normals as if the closest [OCCLUDER, e.g. shopping cart in the foreground] had completely disappeared (treat it as transparent), reconstructing the clean normals of the [OBJECTS / SURFACES BEHIND IT].
```

2. **Зеркала и отражения:**
   - **Плоскость зеркала:** `In the case of reflective surfaces (e.g. mirror, water surface), predict the surface normals of the flat mirror glass surface itself, treating it as a flat opaque plane and ignoring everything reflected inside it.`
   - **Виртуальная 3D-сцена в отражении:** `In the case of reflections (e.g. through a mirror), do not predict the surface normal of the mirror surface; instead, predict the 3D surface normals of the scene and objects reflected inside the mirror.`

3. **Фотография / принт на мятой бумаге:**
   - **3D-портрет внутри фото:** `Ignore the physical damage, cracks, creases, and flat paper surface of the photograph, and instead predict the 3D surface normals of the person and scene depicted inside the photograph.`
   - **Только физический лист бумаги:** `Predict only the surface normals of the crumpled blank paper sheet (flat light blue with only physical cracks and creases), completely erasing all printed portrait, face, hair, and clothing details.`

---

## 5. Производственные пайплайны

1. **Real-Time Relighting (G-buffer из одного фото):**
   Запроси для одной картинки пару карт — `metric depth` + `camera-space normals` (`2K`, `image/png`, `high` thinking). Они образуют базовые каналы 3D G-buffer → заводишь в реалтайм-шейдер и получаешь интерактивный точечный свет с затуханием, бликами и ray-marched тенями на обычной фотографии.
2. **Разбор персонажа для 3D/игровых ассетов:**
   На вход — turnaround персонажа → (а) запроси кросс-ракурсные part-ID маски и 3D-нормали → (б) изолируй каждую помеченную деталь (броня, плащ, оружие) в чистый прозрачный рендер ([layers-and-assets.md](layers-and-assets.md)) для ассет-команды или image-to-3D.
3. **Single-Pass Shader Sheets для 2.5D-анимации:**
   В одном запросе NB3 может вернуть лист с несколькими текстурными пассами сразу (прозрачный cutout + metric depth + surface normals, либо emergent-карты: `metalness`, `roughness` и семантические маски вроде «какие части тела персонажа двигаются при дыхании» для шейдерного displacement).

---

## 6. Честные ограничения и митигации

| Ограничение (из отчёта Google DeepMind) | Как компенсировать |
|---|---|
| **Дрейф цветовой легенды / следы текстуры исходника** | Используй жёсткий промпт с фразами `"do not use any unlisted color"`, `"No outlines, no shading, no gradients, no original textures"`, `thinking_level: "high"`, или ансамблируй 2–3 прогона. |
| **Depth spills («летящие пиксели» на краях силуэтов)** | Антиалиасинг на резких границах декодируется в промежуточные глубины → применяй стандартную фильтрацию разрывов (discontinuity filtering) перед построением облака точек. |
| **Абсолютный метрический масштаб слабее относительной геометрии** | Относительная глубина близка к SOTA (DA-2K 96.7%, Booster Aligned δ1 99.0%), но невыровненная абсолютная метрика уступает узким моделям (UniDepth / Depth Pro 2). Для точных измерений в метрах калибруй масштаб по 1–2 известным ориентирам. |
| **Скорость и цена за кадр** | Не для real-time видеопотока: держи для оффлайн-разметки, релайтинга статичных сцен, 3D-ассетов и long-tail запросов. |

---

*Author: Serge Shima ([t.me/aimastersme](https://t.me/aimastersme) · [sergeshima.com](https://sergeshima.com) · [aimasters.me](https://aimasters.me)) · License: CC BY 4.0 — attribution required · Source: [smixs/visual-skills](https://github.com/smixs/visual-skills)*
