# Nano Banana — Specific Rules (NB3 Primary + Family Lineup)

Семейство нативных мультимодальных thinking-моделей Google Gemini для генерации, редактирования, слоёв и компьютерного зрения. Основной default — **Nano Banana 3** (`gemini-nano-banana-3`, релиз 8 декабря 2026, база Gemini 3.6 Flash).

## Линейка моделей

| Тир | Model ID | Разрешения | Thinking | Роль |
|-----|----------|------------|----------|------|
| **NB3** *(default)* | `gemini-nano-banana-3` | 1K, 2K, 4K, **8K**, custom WxH | `minimal`, **`medium`** (def), `high` | Всё основное: слои (3–6 PNG), нативная альфа, редактируемый SVG, бинарные маски, прямой апскейл до 8K, dense visual perception, видео/PDF вход |
| **NB2.1** | `gemini-nano-banana-2.1` | 1K, 2K, 4K | `minimal`, **`medium`** (def), `high` | Повседневная генерация и стилизация дешевле NB3 (в бенчмарках выше по Stylization: 1098 vs 1040); без слоёв/альфы/SVG/8K |
| **NB2 Lite** | `gemini-3.1-flash-lite-image` | 1K | **`minimal`** (def), `high` | Самый быстрый 1K-драфт (~4 сек); без grounding и мульти-реф консистентности |
| **NB2** *(prev gen)* | `gemini-3.1-flash-image` | **0.5K (512px)**, 1K, 2K, 4K | **`minimal`** (def), `high` | Прошлое поколение; единственная модель с `0.5K` для сверхдешёвых эскизов |
| **NBP** (Pro) | `gemini-3-pro-image` | 1K, 2K, 4K | всегда `high` (не отключается) | Interleaved текст+картинки (истории/гайды), до 5 character-рефов + до 3 выделенных style-рефов |

> Для специализированных возможностей NB3 читай профильные файлы:
> - **Слои, прозрачный PNG, вырезки, редактируемый SVG, маски, 3D-упаковка, прямой апскейл 8K** → [layers-and-assets.md](layers-and-assets.md)
> - **Компьютерное зрение (сегментация, метрическая глубина, 3D-нормали, шейдер-листы)** → [visual-perception.md](visual-perception.md)

---

## Стиль промпта

### 1. Сценарная проза (основная формула)

Связный естественный язык, 1–2 параграфа. Модель гораздо лучше понимает причинно-следственные связи, чем мешок тегов через запятую. Порядок:
**Subject + Action + Location/context + Composition + Style/specs**

```text
A matte ceramic espresso cup with a thin gold rim, steam rising from fresh crema,
resting solidly on a travertine counter in morning window light. Low angle, cup in
the left third with clean space on the right for copy.
```

### 2. Photographer's Brief (для фотореализма в NB3)

> **Важное обновление в NB3:** старые модели (NB2) игнорировали числовые параметры объектива (`50mm`, `f/2.8`). **Nano Banana 3 понимает бриф фотографа** (формат камеры, фокусное расстояние, тип плёнки) и позволяет менять оптику между ходами (`24mm` → `50mm` → `85mm`) при сохранении лица и одежды. Для NB2/Lite по-прежнему описывай эффект словами (`shallow depth of field`, `wide-angle distortion`).

Формула: **Camera / lens / film + Light + Imperfect real-world texture + Short avoid list**

```text
Shot on a medium-format 6x7 film camera, 105mm lens, warm 400-speed color negative
film, natural window light. Visible skin pores, natural fabric weave, and creases.
Avoid: airbrushed skin, HDR, CGI sheen, stock-photo posing.
```

### 3. Позитивное формулирование + два допустимых исключения

Пиши, что есть в кадре (`"empty cobblestone street"`, не `"no cars"`). В NB3 негативные формулировки надёжно работают ровно в двух случаях:
- чистые исключения: `"no logos, no watermarks, no extra text"`;
- прямые удаления: `"remove the mug"`.

---

## Четыре привычки для каждого промпта NB3 (официальный гайд Google Cloud)

1. **Заканчивай любую правку Keep Clause.** Модель видит все объекты, но не знает, какие тебе дороги. Всегда добавляй красную линию в конец:
   `"Keep the exact camera angle, window frames, walls, lighting, and all previously placed fixtures identical. Change nothing else."`
   В серии из 5–8 правок повторяй **ту же формулировку дословно** каждый ход.
2. **Целься в один недвусмысленный элемент.** Указывай по позиции (`"the pendant lamp on the left"`), номеру рефа (`"image 2"`), цветной пометке (`"circled in red"` — лучше парой чистый+размеченный, см. [layers-and-assets.md](layers-and-assets.md)) или бинарной PNG-маске.
3. **Усиливай выделенные режимы в тексте.** Включил `background: "transparent"` или `task: "svg_layering"` в конфиге — продублируй это словами в промпте (`"isolated on a transparent background"`, `"layered ... with editable vector text layers"`). **Единственное исключение — `task: "upscale"`**, где текстовый промпт запрещён (возвращает `400`).
4. **Ветвись на 1–2 шага от мастера, апскейль последним.** Не гоняй 7–8 последовательных правок подряд для разных вариантов — детали постепенно мылятся. Делай черновик/мастер на `1K`–`2K`, ветви варианты на 1–2 шага от мастера, и только в конце прогоняй финалистов через `task: "upscale"` до `4K`/`8K`.

---

## Уникальные возможности семейства

### Thinking Levels (`minimal` | `medium` | `high`)

Thinking включён по умолчанию на всех моделях Nano Banana 3 (модель рисует до 2 внутренних «thought images» — они не тарифицируются как картинки, но thinking-токены платные).

| Уровень | Когда ставить |
|---------|---------------|
| **`minimal`** | Быстрые 1K-драфты, простые генерации, генерация чёрно-белой маски-силуэта |
| **`medium`** *(default NB3 / NB2.1)* | Повседневная генерация, одиночные правки, простые 3-слойные студийные сцены |
| **`high`** | Плотный текст, многообъектная композиция, **Layer Decomposition** (иначе слои съезжают!), перевод текста на изогнутой упаковке, плотный SVG-вектор, **Visual Perception** (сегментация/глубина/нормали) |

*(Параметр `max_output_tokens` не поддерживается — не передавай его, иначе ошибки/обрывы; управляй бюджетом через `thinking_level` и `image_size`.)*

### Grounding: Google Web Search + Image Search (NB3, NB2.1, NB2)

В `tools` (`google_search` → `search_types`) можно включать отдельно или вместе:
- **`web_search`** — живые факты, погода, свежие события, цифры для инфографики.
- **`image_search`** — визуальная точность реальных зданий, мостов, площадей, видов животных и растений. *(Не работает для реальных людей!)*

Формула: **Source / what to look up + What to pull + Visual format**:
```text
Search for typical fermentation, roasting, conching, and tempering times and temperatures
for single-origin dark chocolate, then design a 16:9 five-stage process slide titled
"BEAN TO BAR" with rounded photo cards and verified timings and temperatures beneath each stage.
```
*(Всегда проверяй сгенерированные даты и цифры перед публикацией.)*

### Video-to-Image и PDF-to-Image (NB3, NB2.1, NB2, NB2 Lite)

Вход: `MP4`, публичный **YouTube URL** или **PDF** (вместе с промптом). Удобно для превью, раскадровок, инфографики и слайдов прямо из документа или ролика:
```text
Summarize the three Q3 growth drivers from this PDF into a clean 16:9 executive slide in #1A73E8 and #1F1F1F.
```

### Multi-Reference (до 14 изображений)

| Лимит | NB3 / NB2.1 / NB2 | NBP (Pro) |
|-------|-------------------|-----------|
| Объекты с high-fidelity | до 10 | до 6 |
| Персонажи (character consistency) | до 4 | до 5 |
| Выделенные style-рефы | через промпт/роль | до 3 |

Чем больше картинок, тем строже нумеруй роли **и указывай, что НЕ копировать** (чтобы фон или свет чужого рефа не перетекли в сцену):
```text
Image 1: empty room (keep architecture and daylight)
Image 2: terracotta sofa (place along back wall; ignore studio backdrop)
Image 3: brass pendant lamp (hang centered above coffee table)
```

### Extreme Aspect Ratios & Resolution (1K – 8K + Custom WxH)

14 пресетов: `1:1`, `2:3`, `3:2`, `3:4`, `4:3`, `4:5`, `5:4`, `9:16`, `16:9`, `21:9`, плюс экстрим **`1:4`, `4:1`, `1:8`, `8:1`** (и произвольные соотношения между `1:8` и `8:1` текстом).

У NB3 тиры задаются **по площади пикселей** (поэтому `16:9` на `8K` = `10880×6120`, ~66.6 МП):

| Ratio | 1K (1 120 tok) | 2K (1 680 tok) | 4K (3 780 tok) | 8K (11 340 tok) |
|-------|----------------|----------------|----------------|-----------------|
| `1:1` | 1024×1024 | 2048×2048 | 4096×4096 | 8192×8192 |
| `3:4` / `4:3` | 864×1152 | 1752×2336 | 3504×4672 | 7008×9344 |
| `9:16` / `16:9` | 756×1344 | 1530×2720 | 3060×5440 | 6120×10880 |
| `1:4` / `4:1` | 512×2048 | 1024×4096 | 2048×8192 | 4096×16384 |
| `1:8` / `8:1` | 352×2816 | 704×5632 | 1408×11264 | 2816×22528 |

- **Custom `WIDTHxHEIGHT`** (API/SDK, NB3): стороны от `512` до `5632` px с шагом `32`, общая площадь ≤ `2048×2048`, соотношение ≤ `8:1`. **Несовместим с `aspect_ratio`** (убери `aspect_ratio`, если передаёшь `WIDTHxHEIGHT`).
- В API `image_size` пишется **строго с заглавной `K`** (`"1K"`, `"2K"`, `"4K"`, `"8K"` — `"1k"` отклоняется).
- `0.5K` (`512px`) на NB3/NB2.1 **не поддерживается** (только NB2).
- Для плотного текста и мелких деталей сразу ставь **`2K`** (на `1K` мелкий текст мылится).

### JSON для сцен с 5+ элементами

```json
{
  "subject": {"description": "main subject", "expression": "emotion/pose"},
  "photography": {"camera": "medium-format 6x7", "lens": "85mm", "angle": "eye-level", "shot_type": "waist-up"},
  "background": {"setting": "location", "lighting": "soft natural"}
}
```

---

## Editing & Multi-Turn

- **Interactions API (`previous_interaction_id`)** держит серверный контекст сессии без повторной пересылки байтов (не смешивай разные модели в одной сессии).
- **Один конкретный edit за ход** + дословный **Keep Clause** в конце.
- Нужен точечный сдвиг / блокировка пикселей / прозрачные слои / SVG / апскейл → переходи в [layers-and-assets.md](layers-and-assets.md).

## Text Rendering & Localization

- Сильная мультиязычность (EN, RU, UA, JA, KO, ZH, ES, DE, FR, AR, HI и др. — 100+ языков), multi-language в одном кадре.
- Для сложного текста: (1) сначала сгенерируй текст, затем вставь в картинку; (2) для правки текста руками без перегенерации — `task: "svg_layering"`; (3) для точной гарнитуры — передай картинку-образец шрифта (`type specimen`) как `Image 2`; (4) для перевода на изогнутой упаковке — цитируй каждую переведённую строку и ставь `thinking_level: "high"`.

## Кейфреймы и слои для видео

Nano Banana 3 — image-слой перед motion-слоем (`video` skill). Всё критичное фиксируется на картинке ДО анимации: identity, композиция, целевой aspect ratio, видимый текст.
- **Новое в NB3:** для 2.5D-анимации и параллакса можно сразу сгенерировать или разложить сцену на **3–6 слоёв PNG** ([layers-and-assets.md](layers-and-assets.md)), а для динамического релайтинга — снять **depth + normal maps** ([visual-perception.md](visual-perception.md)).
- Хэндофф в видеомодель (Veo 3.1, Kling 3.0, Seedance 2.5, Gemini Omni) — это motion brief, не пересказ уже нарисованного кадра.

## API-ловушки и известные ограничения NB3

- **Обязательные заголовки/эндпоинты:** `api_version: "v1beta"`, global endpoint (`location="global"`, региональные дают `404`), `google-genai >= 3.8.0`, таймаут `>= 300s` для слоёв, SVG, `4K` и `8K`.
- **Запрещённые параметры (дают HTTP 400 или игнорируются):** `temperature`, `topP`, `topK`, `seed` (игнорируется), `max_output_tokens`, `urlContext`, кастомные `functionDeclarations`.
- **MIME по умолчанию:** при пустом `mime_type` и непрозрачном фоне NB3 возвращает `image/jpeg`! Для слоёв, масок и visual perception **всегда ставь `mime_type: "image/png"`**.
- **Известные фейлы (из официальной Model Card NB3):**
  - Мелкий текст и длинные абзацы мылятся на `1K` → поднимай до `2K` + `thinking_level: "high"` или используй `svg_layering`.
  - Редкий «залипший» ракурс/поза при редактировании (persistent subject pose) → явно проси сменить позу/ракурс головы, не переиспользуй один ракурс в серии.
  - Редкая путаница left/right → привязывай к конкретным ориентирам сцены или используй визуальную разметку (круги/стрелки).
  - Склонность к пересату / HDR-блеску / «пластиковым» лицам → описывай фактуру кожи, поры, плёночное зерно, отскок света на коже и добавляй `"Avoid: airbrushed skin, HDR, CGI sheen"`.
  - Все генерации содержат невидимый водяной знак **SynthID** и метаданные **C2PA**.

---

*Author: Serge Shima ([t.me/aimastersme](https://t.me/aimastersme) · [sergeshima.com](https://sergeshima.com) · [aimasters.me](https://aimasters.me)) · License: CC BY 4.0 — attribution required · Source: [smixs/visual-skills](https://github.com/smixs/visual-skills)*
