# Model Selection — Nano Banana 3 vs GPT Image 2.5

Skill пишет промпты под две семьи моделей. Они мыслят по-разному — выбор модели меняет структуру промпта и доступные производственные режимы.

## TL;DR

| Задача | Модель |
|--------|--------|
| **Универсальный default** (фото, дизайн, текст, правки, консистентность) | **Nano Banana 3** (`gemini-nano-banana-3`) |
| **Слои (3–6 PNG), параллакс-задники, разбор постера/фото** | **Nano Banana 3** (только NB3) |
| **Редактируемый векторный SVG с живым текстом** | **Nano Banana 3** (`task: "svg_layering"`) |
| **Прозрачные RGBA-вырезки, стикеры, обтравка с сохранением альфы** | **Nano Banana 3** (`background: "transparent"`) |
| **Компьютерное зрение (сегментация, depth-карты, 3D-нормали)** | **Nano Banana 3** (lossless PNG, см. [visual-perception.md](visual-perception.md)) |
| **Прямой апскейл до 2K / 4K / 8K** | **Nano Banana 3** (`task: "upscale"`) |
| **Жёсткие правки по бинарной PNG-маске или дудлам/стрелкам** | **Nano Banana 3** (или **GPT Image 2.5 Sunburst**) |
| **Реальное место / объект / живые данные (Web + Image Search grounding)** | **Nano Banana 3** (или NB2.1) |
| **Видео или PDF как вход (превью, инфографика, слайд из видео/PDF)** | **Nano Banana 3** (или NB2.1) |
| **Экстремальные пропорции (1:8, 8:1, 1:4, 4:1)** | **Nano Banana 3** (у GPT Image 2.5 лимит 3:1) |
| **Длинные серии правок (5–8 ходов) и консистентность персонажа/товара** | **Nano Banana 3** (держит лучше по бенчмаркам Dec 2026) |
| **Строгий цветовой бренд-контроль и точный подбор гарнитур** | **GPT Image 2.5 Sunburst** (в бенчмарках сильнее по Color/Font Control) |
| **Плотный UI-макет / продуктовый скриншот с жёсткой 5-слотовой сеткой** | **GPT Image 2.5** (`quality: high` / `xhigh`) |
| **Сильная стилизация / иллюстративный арт (бюджетнее)** | **Nano Banana 2.1** (в бенчмарках выше по Stylization) |
| **Дешёвые массовые батчи / черновики** | **GPT Image 2.5 Flare** (`quality: low`, ~$0.01) или **Nano Banana 2 Lite** / **NB3 Batch 1K** (~$0.017) |
| **15–16 референсов в одном кадре** | **GPT Image 2.5** (до 16; у NB3 лимит 14) |
| **Interleaved текст + картинки (истории/гайды) или 3 явных style-рефа** | **Nano Banana Pro** (`gemini-3-pro-image`) |

> **Nano Banana:** **NB3** (`gemini-nano-banana-3`, декабрь 2026) — основной default; **NB2.1** (`gemini-nano-banana-2.1`) — более дешёвый рабочий тир до 4K (силён в стилизации); **NB2 Lite** (`gemini-3.1-flash-lite-image`) — быстрый 1K-драфт; **NBP** (`gemini-3-pro-image`) — interleaved-вывод и 3 style-рефа. Legacy NB (`2.5-flash-image`) и старый NB2 (`3.1-flash-image`) — только для миграции (у NB2 осталась уникальная опция `0.5K`).
>
> **GPT Image 2.5:** **Flare** (`gpt-image-2.5-flare`) — быстрый default (~50% ниже латентность); **Sunburst** (`gpt-image-2.5-sunburst`) — кампейн-качество, строгий Color/Font Control и precision-edits. Промпт-правила одинаковые.

## Когда что выигрывает (по фактам и бенчмаркам Dec 2026)

### Nano Banana 3 выигрывает в
- **Производственные ассеты и слои.** Разбор на 3–6 PNG-слоёв (Elo 1109 vs 997 у Sunburst), редактируемый Layered SVG (1093 vs 994), нативная альфа с редактированием без потери канала, прямой апскейл до 8K (~67 МП).
- **Консистентность и многоходовые правки.** Character Consistency (1053 vs 1016), Product Consistency (1053 vs 1003), Precise Edit (0.824 vs 0.794), Mask/Ink Editing (1072 vs 1065).
- **Promptable Dense Visual Perception.** Zero-shot 2D-сегментация (бьёт SAM 3 / HQ-SAM на 6 бенчмарках), управляемая метрическая глубина и 3D-нормали в одном API-вызове.
- **Text Rendering & World Knowledge.** По Model Card Dec 2026: Text Rendering 0.716 vs 0.652, World Knowledge 0.776 vs 0.738, Agentic Thinking 0.601 vs 0.450 — плюс Web Search и Image Search grounding, плюс видео/PDF на вход.
- **Экстремальные пропорции и кастомные размеры.** От `1:8` до `8:1` + точные `WIDTHxHEIGHT` (шаг 32px, до 2048×2048).

### GPT Image 2.5 выигрывает в
- **Строгий Color Control и Font Control.** По официальной Model Card DeepMind (Dec 2026), Sunburst обходит NB3 в Color Control (1146 vs 1033) и слегка в Font Control (1045 vs 1034).
- **Структурированный 5-slot контракт и UI-макеты.** Предсказуемая иерархия для плотных продуктовых скриншотов и бренд-полиграфии с «EXACT TEXT … exactly once».
- **Гранулярный рычаг `quality`.** Пять ступеней (`low` / `medium` / `high` / `xhigh` / `max`) — на `low` стоит ~$0.01/img, дешевле любого NB на одиночном запросе.
- **До 16 референсов** (против 14 у Nano Banana) без разделения лимита на 10 объектов + 4 персонажа.

### Где обе модели одинаково сильны
- Фотореалистичные портреты и editorial-съёмка (у обеих важен [de-slop.md](de-slop.md)).
- Продуктовые кадры на нейтральном или прозрачном фоне.
- Минималистичные постеры и рекламные макеты.

## Различия в синтаксисе промпта

| Аспект | Nano Banana 3 | GPT Image 2.5 |
|--------|---------------|---------------|
| Стиль промпта | Связная проза (1–2 параграфа) + Keep Clause | 5-slot с явными лейблами секций |
| Камера / линза / плёнка | **NB3 понимает Photographer's Brief** (6x7, 24mm/50mm/85mm/105mm, film stock) и меняет фокусное между ходами. *(NB2 игнорил числа — для NB2 описывай словами.)* | «50mm feel» как high-level look |
| «Stunning/epic/masterpiece» | Лишний шум, заменяй на физические детали | **Anti-slop**: активно ухудшает результат |
| Text in image | `"..."` в кавычках + имя шрифта/образец + `2K` + `thinking_level: high` (или `svg_layering`) | `"..."` или ALL CAPS + «exactly once / no extra text» + `quality: high` |
| Negative framing | Позитив; негативы допустимы для исключений («no logos, no watermarks») и удалений | Позитив + жёсткий слот `Constraints` |
| Сложные сцены | Пошаговая проза, JSON для 5+ элементов или разбиение на слои | 5-slot template со секциями |
| Edit | 3 уровня: Keep Clause («Keep X identical. Change nothing else.») → дудлы/стрелки → бинарная PNG-маска | «Change / Preserve / Constraints» — повторять preserve каждый ход |
| Множественные референсы | До 14 (до 10 объектов + до 4 персонажей), нумеровать роли | До 16, индексировать с ролью («Image 1: base», «Image 2: jacket») |
| Режимы качества / глубины | `thinking_level`: `minimal` / `medium` (default) / `high` | `quality`: `low` / `medium` (default) / `high` / `xhigh` / `max` |

## Стоимость (ориентир, API)

| Модель | Цена (Standard) | Batch (−50%) | Заметки |
|--------|-----------------|--------------|---------|
| **Nano Banana 3 (1K)** | **$0.0336/img** (1 120 tok) | $0.0168/img | Default. Черновики, итерации |
| **Nano Banana 3 (2K)** | **$0.0504/img** (1 680 tok) | $0.0252/img | Рекомендуется для плотного текста, слоёв, SVG и perception |
| **Nano Banana 3 (4K)** | **$0.113/img** (3 780 tok) | $0.0567/img | Печать, hero-ассеты |
| **Nano Banana 3 (8K)** | **$0.3402/img** (11 340 tok) | $0.1701/img | ~67 МП. Делать через `task: "upscale"` от ≥2K |
| Nano Banana 2 Lite | ~$0.034/img | — | Только 1K, ~4 сек, без grounding и мульти-рефов |
| Nano Banana Pro | ~$0.15/img | — | Interleaved текст+картинки, до 3 style-рефов |
| GPT Image 2.5 (`low`) | ~$0.01/img (1K) | — | Самые дешёвые превью и массовые батчи |
| GPT Image 2.5 (`medium`) | ~$0.024/img (1K) | — | Default для GPT Image |
| GPT Image 2.5 (`high`) | ~$0.09/img (1K) | — | Тонкий текст, brand-sensitive, photorealism |
| GPT Image 2.5 (`xhigh`) | ~$0.16/img (1K) | — | Тонкие текстуры, print-ready |
| GPT Image 2.5 (`max`) | ~$0.36/img (1K) | — | Максимальная fidelity, только по конкретной нужде |

*Thinking-токены NB3 тарифицируются отдельно по ставке текстового вывода ($7.50 / 1M Standard); у `task: "upscale"` thinking-токенов 0.*

> Скилл сам не запускает генерацию — выдаёт промпт. Модель, thinking/quality, background/task и размер указываем в шапке рядом с промптом.

---

*Author: Serge Shima ([t.me/aimastersme](https://t.me/aimastersme) · [sergeshima.com](https://sergeshima.com) · [aimasters.me](https://aimasters.me)) · License: CC BY 4.0 — attribution required · Source: [smixs/visual-skills](https://github.com/smixs/visual-skills)*
