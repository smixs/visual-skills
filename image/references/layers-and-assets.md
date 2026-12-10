# Nano Banana 3 — Layers, Alpha Transparency, Editable SVG & Precision Masks

Производственный референс по новым возможностям **Nano Banana 3** (`gemini-nano-banana-3`, релиз 8 декабря 2026). Источники: официальная документация Google AI Studio & Google Cloud, *The Ultimate Nano Banana 3 Prompting Guide* (Google Cloud, 09.12.2026) и `Get_Started_Nano_Banana.ipynb` из `google-gemini/cookbook`.

Базовый синтаксис и выбор тира — в [nano-banana.md](nano-banana.md). Все функции этого файла работают **только на `gemini-nano-banana-3`** (API `v1beta`, global endpoint `locations/global`); на 2-м поколении (NB2 / NB2.1 / NBP) недоступны.

## Содержание

1. Native Alpha Transparency (RGBA PNG)
2. Layer Decomposition & Multi-Layer Generation (3–6 слоёв)
3. Object Segmentation & Cutouts (включая трюк с красной рамкой)
4. Editable Layered SVG (`task: "svg_layering"`)
5. Трёхступенчатая лестница правок (Prompt → Visual Markup → Hard Binary Mask)
6. Brand Control: обёртка на 3D-упаковку и подмена шрифта по образцу
7. Direct Upsampling до 2K / 4K / 8K (`task: "upscale"`)
8. Диагностика поломок и фиксы

---

## 1. Native Alpha Transparency (RGBA PNG)

Настоящий RGBA PNG с полноценным альфа-каналом (включая полупрозрачность для стекла, дыма и мягких контактных теней) — без ручной обтравки.

### Конфигурация API

| `response_format.background` (`imageConfig.background`) | Поведение | MIME по умолчанию | Допустимый `mime_type` |
|---|---|---|---|
| `"auto"` (default) | Модель решает по промпту и альфе входа | `image/png` (прозрачный) или `image/jpeg` (непрозрачный) | `image/png`, `image/jpeg` или omit |
| `"transparent"` | Жёстко гарантирует прозрачный RGBA PNG | `image/png` | `image/png` или omit (`image/jpeg` → **400 INVALID_ARGUMENT**) |
| `"opaque"` | Жёстко залитый фон, даже при редактировании RGBA-входа | `image/jpeg` | `image/png`, `image/jpeg` или omit |

### Формула промпта

```text
[Subject / sticker / extraction target], isolated on a transparent background.
[Border, margin, and edge rule]. [Shadow rule: zero drop shadow OR soft semi-transparent contact shadow].
[Interior cutouts / hidden-part reconstruction if applicable].
```

### Примеры

**Иконка / ассет без гало (чистый силуэт):**
```text
A brass steampunk compass game icon with crisp silhouette edges, isolated on a transparent background. Zero white outline, zero outer glow, and zero drop shadow.
```

**Виниловый стикер с вырубным контуром:**
```text
Die-cut matte vinyl sticker for a cloud platform: circular Swiss-grid badge in electric cobalt (#1626C7) and white with a vermilion (#FF4D00) dot, reading "99.99% UPTIME" and "GLOBAL CLOUD", surrounded by a thick even white die-cut contour. Crisp edges, generous margin on all sides, isolated on a transparent background. No cast shadow.
```

**Полупрозрачные материалы (стекло, дым, заземлённая тень):**
```text
A cut-crystal whiskey goblet, semi-transparent in the alpha channel, isolated on a transparent background with a soft, semi-transparent contact shadow directly beneath the base.
```

**Извлечение одежды с человека (ghost mannequin):**
```text
Extract each apparel item from this candid street-style shot onto a transparent background, reconstructing hidden sections ghost-mannequin style with crisp edges and no cast shadow.
```

### Жёсткие правила альфа-канала

- **Усиливай режим в промпте:** ставь `background: "transparent"` в конфиге И пиши `"isolated on a transparent background"` в тексте.
- **Запрещённые слова для фона:** никогда не пиши `"checkerboard"` (модель буквально нарисует серые квадратики в RGB!), `"white background"`, `"black background"`, `"solid background"`, `"floor"`, `"plinth"` — они конфликтуют с прозрачностью и дают светлую/тёмную кайму по контуру.
- **Дырки внутри объекта:** явно называй внутренние просветы (`"keep space inside the mug handle transparent"`).
- **Редактирование RGBA без потери альфы:** передай существующий RGBA PNG с `background: "transparent"` — модель сменит материал, цвет или свет, сохранив силуэт и альфу. Чтобы посадить прозрачный ассет в сцену, переключи на `background: "opaque"`.
- **Пост-обработка спрайтов:** пустые области могут содержать следовые пиксели с `alpha` 1–5. При расчёте tight bbox или нарезке спрайт-шитов считай `alpha < 16` пустым. Проверяй `min`/`max` альфа-канала, а не просто режим `RGBA` (непрозрачный PNG бывает в режиме RGBA со всеми 255).

---

## 2. Layer Decomposition & Multi-Layer Generation (3–6 слоёв)

Один запрос возвращает **от 3 до 6 полноразмерных слоёв PNG** на одной координатной сетке (registered full-canvas layers):
- **`Layer 0`** — чистый инпейнченный непрозрачный фон с удалёнными объектами и восстановленными скрытыми участками.
- **`Layers 1..N`** — каждый передний объект, проп, персонаж или типографика на своём полноразмерном прозрачном RGBA PNG в исходной позиции и масштабе.

Работает в **обе стороны**: разбор готовой картинки на слои И генерация новой многослойной сцены напрямую из текста (например, параллакс-задник для 2.5D-игры).

### Критичная конфигурация API

- **`response_format.background`:** **НЕ СТАВЬ `"transparent"`!** Оставь пустым или `"auto"` — иначе `Layer 0` (фон) тоже станет прозрачным.
- **`response_format.mime_type`:** `"image/png"` (чтобы `Layer 0` тоже пришёл PNG, а не JPEG).
- **`response_format.aspect_ratio`:** точно как у исходной картинки — несовпадение даёт сдвиг координат.
- **`thinking_level`:** **`"high"`** — обязательно для точной посадки слоёв! На `minimal`/`medium` модель часто центрирует и увеличивает вырезанные объекты вместо сохранения координат. (На простых 3-слойных студийных сценах допустим `"medium"` на 2K.)
- **Таймаут клиента:** `>= 300s`. Слои приходят отдельными блоками `type == "image"` внутри `interaction.steps` (`model_output`) в z-порядке.

### Формула A — Разбор готового постера / фото / сцены

```text
Decompose this [ASPECT RATIO] [TYPE: poster / photo / game key art] into [3-6] separate full-canvas registered layers, keeping every element at its EXACT original pixel coordinates and scale (do not re-center, enlarge, or crop any layer):
Layer 1: clean, fully inpainted [BACKGROUND DESCRIPTION] with all foreground subjects and text removed;
Layer 2: transparent PNG of ONLY [MIDGROUND ELEMENT] with [HIDDEN PART BEHIND FOREGROUND] fully restored;
Layer 3: transparent PNG of ONLY [FOREGROUND SUBJECT] at its exact original position and size;
Layer 4: transparent PNG of ONLY [TYPOGRAPHY / CORNER METADATA] at its exact original position and size.
```

**Рабочий пример (постер → ресайз в 9:16, 1:1 и баннеры без перегенерации):**
```text
Decompose this 16:9 poster into 4 aligned layers on the original canvas, keeping every element at its EXACT original pixel coordinates and scale (do not re-center, enlarge, or crop any layer): Layer 1 clean inpainted warm plaster wall with the diagonal window shadow; Layer 2 transparent PNG of ONLY the giant bold "MOTION" headline with the hidden middle letters "O", "T", and "I" fully restored behind the shoe; Layer 3 transparent PNG of ONLY the floating sculptural running shoe; Layer 4 transparent PNG of the corner metadata text. Keep every layer at its exact original position and size.
```

**Рабочий пример (2.5D параллакс по глубине):**
```text
Decompose this 16:9 adventure-game key art into 4 aligned depth layers for 2.5D parallax: Layer 1 clean inpainted golden sky, mountains, and valley with the bridge, traveler, and pine trees removed; Layer 2 transparent PNG of ONLY the ancient sandstone viaduct with the hidden stone arch behind the traveler reconstructed; Layer 3 transparent PNG of ONLY the traveler in the orange cloak and mossy cliff ledge; Layer 4 transparent PNG of ONLY the right-edge foreground pine tree and ferns. Keep exact original positions and scale.
```

### Формула B — Генерация многослойной сцены напрямую из текста

```text
Generate a [STYLE] [ASPECT RATIO] [SCENE] directly as [3-6] separate full-canvas registered layers aligned to the exact same horizon and scale:
(1) [DISTANT BACKGROUND] as an opaque background,
(2) [MIDGROUND ELEMENTS] isolated on a transparent background, and
(3) [FOREGROUND ELEMENTS] on a transparent background.
```

### Правила чистого композитинга слоёв

1. **Назови каждый слой явно.** Всё, что ты не назвал отдельным слоем, останется впаянным в `Layer 0`. Мелкие связанные элементы объединяй (`"traveler and mossy cliff ledge as one layer"`).
2. **Требуй достроить скрытое.** Без явной фразы (`"with the hidden middle letters 'O', 'T', 'I' fully restored behind the shoe"` / `"reconstruct the stone arch behind the traveler"`) в слое могут остаться дыры от перекрытия.
3. **Byte-exact фон при рекомпозитинге.** Модель перерисовывает `Layer 0` целиком, поэтому нетронутые пиксели фона могут слегка сдвинуться. Если фон вне вырезанных объектов обязан остаться побитово идентичным оригиналу — держи исходник и подмешивай `Layer 0` только внутри расширенной (dilated) маски передних слоёв.
4. **Редактируемый текст — не через растровые слои.** Layer decomposition отдаёт растровый PNG. Если текст должен правиться руками без перегенерации — используй `task: "svg_layering"` (раздел 4) или проси исключить текст из слоёв и верстай поверх в HTML/Figma.

---

## 3. Object Segmentation & Cutouts

Извлечение одного или нескольких предметов из фото в чистые RGBA PNG с сохранением тонких краёв (волосы, мех, листва, стекло). Требует `background: "transparent"` и `mime_type: "image/png"`.

### Три режима извлечения

1. **Один объект в позиции оригинала (для рекомпозитинга):**
```text
Segment and extract only [TARGET OBJECT] onto a transparent background. Keep it at its original canvas position, scale, lighting, and edge detail. Remove the background and ground shadows.
```

2. **Один объект по центру (каталог, карточка товара, иконка):**
```text
Segment and extract only [TARGET OBJECT] onto a transparent background. Center the isolated object on the canvas with even transparent margins and preserve all fine details. No cast shadow.
```

3. **Несколько объектов одним запросом** (`background: "transparent"` + `thinking_level: "high"` + `timeout >= 300s`):
```text
Extract these 3 objects into 3 separate centered transparent RGBA cutouts:
(1) [OBJECT 1],
(2) [OBJECT 2], and
(3) [OBJECT 3].
Remove the [BACKGROUND SURFACE] and any loose debris.
```

### Трюк с красной рамкой для плотных сцен (ноль следов разметки!)

Когда на полке пять похожих бутылок или в зале ряд одинаковых стульев, текст часто выбирает не тот предмет, а рисование поверх единственной картинки иногда оставляет красную кайму («ink persistence»).

**Правильный двухкартиночный паттерн:**
1. На копии фото обведи нужный объект жирной красной рамкой/кругом.
2. Передай **два входа**: `Image 1` = чистый оригинал, `Image 2` = копия с красной рамкой.
3. Промпт:
```text
Image 1 is the clean original photo. Image 2 draws a red box around the target object. Extract only the object marked inside the red box from Image 1 onto a clean transparent background with zero red outline.
```
Поскольку целевые пиксели берутся из чистого `Image 1`, красная разметка никогда не протекает на края вырезки.

---

## 4. Editable Layered SVG (`task: "svg_layering"`)

Генерация самодостаточного редактируемого `image/svg+xml` (живые теги `<text>`, именованные группы `<g>`, векторные пути для плоской графики + встроенные растровые фото-слои в base64) **плюс** плоский PNG-превью в одном ответе. Подходит для рекламных макетов, постеров, слайдов и баннеров, где потом нужно менять заголовки, цифры или переводы в Figma/Illustrator без новой генерации.

### Конфигурация и жёсткие ограничения API

- **Параметр:** `generation_config.image_config.task: "svg_layering"` (Interactions API) или `imageConfig.task: "SVG_LAYERING"` (`generateContent`).
- **Только single-turn:** `previous_interaction_id` не поддерживается.
- **Без tools:** Google Search / Image Search отключать.
- **Разрешение:** по умолчанию `2K`; встроенные растровые слои ограничены `2K`.
- **Thinking:** `"medium"` по умолчанию; **`"high"`** — если нужна плотная векторная детализация (иначе сложный арт упрощается).
- **Таймаут:** `>= 300s` (SVG-генерация идёт несколько минут и расходует текстовые + картиночные токены по стандартным тарифам NB3).

### Формула A — Новый макет с живой типографикой

```text
[Layered design + format + aspect ratio] with editable vector text layers.
[Position] in [HEX color] [Web/Standard Font Name]: "[EXACT HEADLINE]";
smaller subline beneath: "[EXACT SUBLINE]";
[badge/button/stat]: "[EXACT COPY]".
[Subject / imagery description or keep clause for attached photo].
No other text.
```

**Рабочий пример (поверх фото):**
```text
Turn this editorial portrait wearing over-ear headphones into a layered 16:9 campaign ad with editable vector text layers. Left side in warm white (#FAF5EE) Google Sans Display: "In your own world."; smaller subline beneath: "Noise-canceling headphones". Keep the subject, burgundy knit polo, armchair, lamp, vinyl shelves, and warm wood lighting untouched. No other text.
```

### Формула B — Пересборка готового растрового слайда / постера в SVG

```text
Rebuild this slide as a layered SVG with live editable text layers for the headline, stat, and labels, keeping the [PHOTO ELEMENT] on its own layer.
```

### Правила для чистого SVG

- Всегда пиши в промпте `"layered"` и `"editable vector text layers"` — усиливай режим `svg_layering` текстом.
- **Каждый текстовый блок в кавычках с ролью** (headline / subline / stat / button) + `"No other text"`.
- **Называй стандартные или веб-шрифты** (`Google Sans Display`, `Inter`, `Helvetica`, `Playfair Display`) — на проприетарные гарнитуры модель подставит ближайший аналог.
- Воспринимай image-to-SVG как **структурную пересборку**, а не попиксельную трассировку: фотографии остаются встроенными растровыми слоями, а плоская графика и текст уходят в чистый вектор.

---

## 5. Трёхступенчатая лестница правок (Precision Editing Ladder)

Выбирай самый лёгкий уровень контроля, которого хватает под задачу:

| Уровень | Когда брать | Что подаётся на вход |
|---|---|---|
| **1. Prompt + Keep Clause** | Смена цвета, материала, света, локализация, реквизит | Исходное фото + текст с Keep Clause |
| **2. Soft-Mask (Doodles / Arrows)** | Переставить предмет из точки A в точку B, мягкое вписывание света и теней | Фото с кругами/стрелками (лучше парой: `Image 1` чистый + `Image 2` с пометками) |
| **3. Hard Binary PNG Mask** | Жёсткая блокировка пикселей вне зоны правки (лицо, продукт, верстка не имеют права сдвинуться) | `base_image` + бинарная PNG `mask` (+ опциональные рефы до 14 всего) |

### Уровень 1 — Prompt + Keep Clause (обязательная концовка любой правки)

```text
[Concrete change] on [unambiguous target] using [exact material / HEX color / reference].
Keep [list every invariant: architecture, lighting, rug, camera angle, prior fixtures] identical. Change nothing else.
```
> В длинной серии правок (5–8 ходов) повторяй **дословно одну и ту же формулировку** Keep Clause каждый ход — это удерживает стены, балки и камеру на месте.

### Уровень 2 — Soft-Mask (разметка кругами и стрелками)

```text
Move the [OBJECT] inside the dashed blue circle across to [TARGET LOCATION] where the blue arrow points, angled toward [REFERENCE]. Replace the [OBJECT] circled in red with [REPLACEMENT]. Remove all drawn marks and match the room's daylight and shadows. Keep [INVARIANTS] unchanged. Change nothing else.
```
Если в результате проступают следы маркера — переходи на двухкартиночный паттерн (как в разделе 3: `Image 1` чистый, `Image 2` размеченный).

### Уровень 3 — Hard Binary PNG Mask

**Технические требования API (`v1beta`):**
- `base_image` помечен `reference_type: "base_image"` (или `"BASE_IMAGE"` в `generateContent`): **только непрозрачный** (прозрачный base не поддерживается), размер от `512x512` до бюджета **`2K`**, соотношение сторон ≤ `8:1`. Нужен 4K/8K — отредактируй на 2K и потом прогони `task: "upscale"`.
- `mask` помечен `reference_type: "mask"` (или `"MASK"`): **строго lossless `image/png`** (`image/jpeg` → `400`), пиксель-в-пиксель равный EXIF-ориентированным размерам `base_image` (для JPEG с камеры сначала сделай `exif_transpose`).
- **Полярность маски:** белый (`> 127`) = зона правки (минимум 1 белый пиксель); чёрный (`<= 127`) = жёстко заморожен.
- **Один ход = не больше одного `base_image` и одной `mask`**, причём в паре. Рядом можно приложить дополнительные неразмеченные референсы (например, `image 2` — одежда или товар).

**Правила рисования маски:**
- **Закрывай объект С ЗАПАСОМ под его тень и отражение** — иначе старая тень или край подола останутся на полу/стене.
- **Маска без ручного рисования:** сделай быстрый `1K` прогон на `thinking_level: "minimal"` с запросом чёрно-белого силуэта (или извлеки объект на прозрачность) и используй (или инвертируй) его как бинарную PNG-маску.

```text
Replace only the masked [OLD OBJECT] with [NEW OBJECT from image 2 / description].
Keep [surrounding locked elements: pose, coat, lighting, background] locked.
```

---

## 6. Brand Control: 3D-упаковка и подмена шрифта по образцу

### Обёртка плоской этикетки на 3D-упаковку

Начинай с ровно освещённого пустого продукта (`Image 1`) + плоского макета этикетки (`Image 2`). Всегда описывай физику поверхности: форму (цилиндр, складки, мятый металл), финиш краски (satin/matte/gloss), открытые металлические кромки и конденсат:

```text
Wrap the label from image 2 around the blank aluminum can in image 1 in satin #E2F13B ink with cobalt #1626C7 text, leaving the silver lid exposed and bending the wavy lettering under the water droplets.
```

### Подмена шрифта по образцу (Type Specimen)

Вместо абстрактного «жирный антиквенный шрифт» дай картинку с образцом шрифта (`Image 2`):

```text
Re-set only the headline words "NEXT" and "RISE" in image 1 to match the heavy slab-serif specimen in image 2, keeping height, color, milestones, and lighting identical.
```

### Локализация изогнутой упаковки / макета

Цитируй **каждую переведённую строку дословно** (включая мелкие подписи на кнопках/шкалах), ставь `thinking_level: "high"` для текста на изогнутых поверхностях и заканчивай Keep Clause.

---

## 7. Direct Upsampling до 2K / 4K / 8K (`task: "upscale"`)

Отдельный режим апскейла **без генеративных правок** — сохраняет точную композицию, мелкую типографику, волоски, жилки и фактуру.

### Жёсткие правила API

- **Конфиг:** `generation_config.image_config.task: "upscale"` (или `imageConfig.task: "UPSCALE"`), `response_format.image_size: "2K" | "4K" | "8K"` (default `"2K"`).
- **СТРОГО БЕЗ ТЕКСТОВОГО ПРОМПТА:** передавай только 1–14 картинок (или `previous_interaction_id`). Любой текст в `input` возвращает **`400 INVALID_ARGUMENT`**.
- **СТРОГО БЕЗ `aspect_ratio`:** апскейлер сохраняет пропорции входа; передача `aspect_ratio` возвращает **`400 INVALID_ARGUMENT`**.
- **Правило 8K (двухшаговый апскейл):** вход для `8K` обязан быть не меньше `2K`-тира (> 2048 патчей 32×32, ~4 MP, например `2048×2048`). Подача `1K` напрямую в `8K` вернёт **`400`**. Цепочка с 1K: **`1K` → `task: "upscale"` до `2K` → `task: "upscale"` до `8K`**.
- **Особенности 8K:** один файл PNG весит 70–120 МБ, рендерится ~60 сек+, за один запрос отдаёт не больше одной 8K-картинки. Ставь `timeout >= 300s` и (в Google Cloud) прямую запись в GCS (`delivery: "uri"`, `gcs_uri`).
- **Инструменты и thinking:** `google_search` не поддерживается; `thinking_level` игнорируется (0 thinking-токенов в счёте).
- **Рабочий процесс:** итерируй и ветвись на `1K`/`2K` (1–2 шага от утверждённого мастера — не строй цепочку из 7–8 правок подряд, иначе детали мылятся) → апскейль финалистов в самом конце.

---

## 8. Диагностика поломок и фиксы

| Симптом | Причина и фикс |
|---|---|
| `Layer 0` (фон) стал прозрачным при layer decomposition | В конфиге передан `background: "transparent"` — убери поле или поставь `"auto"` + `mime_type: "image/png"`. |
| Вырезанный слой уехал в центр или увеличился | Низкий `thinking_level` или не задан `aspect_ratio` исходника → ставь `thinking_level: "high"`, точный `aspect_ratio` и фразу `"keeping every element at its EXACT original pixel coordinates and scale (do not re-center, enlarge, or crop any layer)"`. |
| Светлая/тёмная кайма или нарисованная шахматка на прозрачном PNG | В промпте остались слова `"checkerboard"`, `"white/black background"`, `"floor"`, `"plinth"` → убери их, оставь только `"isolated on a transparent background. Zero white outline, zero outer glow."` |
| Осталась тень или край удалённого объекта после mask edit | Маска проведена впритык к силуэту → расширь белую область маски с запасом на падающую тень и отражение. |
| Следы красного круга/стрелки в готовой картинке | Разметка была на единственном входе → передай два входа: `Image 1` чистый оригинал + `Image 2` размеченный, и проси брать объект из `Image 1` без разметки. |
| `400 INVALID_ARGUMENT` при апскейле | Проверь три вещи: убран ли текстовый промпт, убран ли `aspect_ratio`, и не пытаешься ли апскейлить `1K` напрямую в `8K` (нужно `1K → 2K → 8K`). |
| `400 INVALID_ARGUMENT` при прозрачном фоне | Стоит `mime_type: "image/jpeg"` вместе с `background: "transparent"` → смени на `"image/png"` или убери `mime_type`. |
| SVG упростил детали или проигнорировал шрифт | Подними `thinking_level` до `"high"` для плотного вектора и используй стандартные/веб-шрифты. Не передавай `previous_interaction_id` и `tools`. |

---

*Author: Serge Shima ([t.me/aimastersme](https://t.me/aimastersme) · [sergeshima.com](https://sergeshima.com) · [aimasters.me](https://aimasters.me)) · License: CC BY 4.0 — attribution required · Source: [smixs/visual-skills](https://github.com/smixs/visual-skills)*
