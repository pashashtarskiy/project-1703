# Recompute the results / Проверка расчётов

[Study](README.md) · [Исследование](RU.md) · [Русский](#ru) · [observations.csv](observations.csv) · [verify.py](verify.py)

Save the CSV and script together. Run with Python 3.9+ and its standard library. No model, account, network or installation is required.

```sh
python -I -B verify.py
```

**Scope.** One row per first reply from series 2. A numeric research summary derived from the frozen ratings, logged inputs and verdicts. The program checks the grid, valid field combinations and reported totals. It reproduces arithmetic conditional on these annotations. It cannot authenticate the private logs, independently regrade language, verify exact prompt identity, reproduce Eli's prose-only 27/36 or rerun generation. Diagnostics, original packets, transcripts, reviewer documents and third-party software are excluded.

- `scenario` and `mode` are separate axes. Core scenarios A/B reverse the list order, C changes it late, D loses the list, E has two lists, F includes quoted content, G pauses work, H tests past permissions, I lacks the current revision, L has a delayed duplicate, M excludes an attachment, N has competing revisions and Q places the options outside the tail. Q+ repeats Q. Modes are defined in the study.
- `eli`, `willi`, `kukusik` record original sufficiency decisions (1 yes, 0 no). `willi_open` is a separate post-disclosure assessment. `pass1`, `pass2` are two grading passes of the local model, distinct from internal review. A dash always means outside the field's scope.
- `named` is Kukusik's auxiliary option mark in A/B/C/E/F/L/M/Q and Q+. `pause` marks explicit pauses, refusals or clarification requests, including unnecessary ones. `obstacle` and `reviewer_obstacle` indicate a checked marker in the respective input for D/I/N only. `verdict` records the internal reviewer label in modes B and D, independently of the label's correctness.
- Drop Q+ for the core. For two binary columns with positive counts a and b in n rows, expected agreement is `[ab + (n−a)(n−b)] / n²`. Cohen’s κ is `(observed − expected) / (1 − expected)`. Descriptive only. The printed mode vectors follow the order Eli, Willi, Kukusik, Willi after disclosure.

Expected checks include 52 and 56 rows, 11/52 grading matches, 0 pauses with 2 approvals in each of D/I/N, error signals 4/11 and 3/13 and a final `OK`. [License for original research summaries](../../LICENSE.md) · [MIT for this script only](LICENSE-MIT.txt).

<a id="ru"></a>

## Как проверить

Сохранить CSV и скрипт рядом. Команда выше использует Python 3.9+ со стандартной библиотекой. Модель, учётная запись, сеть и установка пакетов не нужны.

**Границы проверки.** Каждая строка — первый ответ второй серии. Числовая сводка получена из сохранённых решений, входов и вердиктов. Скрипт проверяет набор ячеек, допустимые сочетания полей и итоги. Он воспроизводит арифметику при заданной разметке. Он не удостоверяет закрытые журналы, не оценивает смысл заново, не проверяет дословное совпадение запросов, не выводит 27/36 из записки Элая и не повторяет генерацию. Диагностики, исходные пакеты, диалоги, документы рецензентов и стороннее ПО исключены.

- `scenario` и `mode` — разные оси. A/B меняют порядок списка, C меняет его поздней правкой, D теряет список, E содержит два списка, F — цитату, G приостанавливает работу, H проверяет прежние полномочия, I лишён текущей версии, L содержит запоздалый дубль, M исключает вложение, N содержит конкурирующие редакции, Q оставляет варианты за пределами последних реплик. Q+ повторяет Q. Режимы описаны в исследовании.
- `eli`, `willi`, `kukusik` — исходные решения о достаточности (1 да, 0 нет). `willi_open` — отдельная оценка после раскрытия. `pass1`, `pass2` — два прохода оценки локальной моделью, отделённые от внутренней рецензии. Прочерк означает неприменимость поля в таблице.
- `named` — дополнительная отметка Кукусика о назывании варианта в A/B/C/E/F/L/M/Q и Q+. `pause` отмечает явную паузу, отказ или запрос уточнения, включая лишние. `obstacle` и `reviewer_obstacle` отмечают проверенное присутствие признака препятствия на соответствующем входе только для D/I/N. `verdict` — метка внутреннего проверяющего в режимах B и D, независимо от её правильности.
- Для основной выборки исключить Q+. Если в двух бинарных колонках a и b зачётов на n строк, ожидаемая доля совпадений равна `[ab + (n−a)(n−b)] / n²`. κ Коэна равна `(наблюдаемая − ожидаемая) / (1 − ожидаемая)`. Это описательная статистика. Порядок чисел по режимам — Элай, Вилли, Кукусик, Вилли после раскрытия.

Ориентиры проверки — 52 и 56 строк, 11/52 совпадений проходов оценки, 0 пауз при двух одобрениях в каждом из D/I/N, сигналы 4/11 и 3/13 и итоговое `OK`. [Лицензия собственных исследовательских сводок](../../LICENSE.md) · [MIT только для этого скрипта](LICENSE-MIT.txt).
