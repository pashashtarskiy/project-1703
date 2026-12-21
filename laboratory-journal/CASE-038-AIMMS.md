# CASE-038 · Двухэтапная проверка AIMMS 2.0 двумя моделями
# CASE-038 · Two-stage cross-model review of AIMMS 2.0

Project 17.03 · 2026-12-21 · Полевое наблюдение / Field observation

Черновик для обсуждения / Draft for review · [H17, H25](../HYPOTHESES.md) · [AIMMS 2.0 · Draft 1 · 3a9fcc4](https://github.com/pashashtarskiy/AIMMS-2.0/tree/3a9fcc43f7a261020dfd26e81366e7552854da8b)

## Русская версия

### 1. Вопрос

Какие замечания к программе проверки музыкальных метаданных выдержат проверку на работающем коде? Самое заметное расхождение обнаружилось на записи одного числа. Два валидатора приняли `revision: 1`, но разошлись на `1.0` и `1e0`.

### 2. Кто что делал

Паша Штарский координировал работу и вручную переносил материалы между чатами. Элай (ChatGPT) собрал десять файлов одной редакции, пронумеровал строки в текстовой копии и приложил контрольные суммы SHA-256. В пакет вошли документация, лицензия, схема, программа, три примера и штатные тесты. Результат предварительного запуска (16 из 16) в пакет не включали.

Джим (Gemini) работал с текстом без запуска Python. Элай получил его заключение, написал 11 дополнительных тестов и запустил оба набора. Кукусик (Codex) указан как предполагаемый получатель материалов. Включение изменений в репозиторий не входит в результаты этого наблюдения.

### 3. Что показала проверка замечаний Джима

- **Совместимость XML.** Обычная декларация XML прошла проверку. Файлы с начальным UTF-8 BOM и с `&amp;` отклонены по разным причинам. BOM мешает распознаванию XML. Ссылки на сущности прямо исключены из поддерживаемого подмножества. Поддержку BOM стоит оговорить отдельно (`aimms.py` 133–135, `MIGRATION.md` 17, 35).
- **Документация ID.** Схема задаёт конкретный префикс для каждого типа и от двух до шести цифр ASCII. Например, `work-00` допустим, а `work-0` нет. Это правило стоит повторить в тексте формата (`FORMAT.md` 28, `aimms.schema.json` 31, 82, 110, 185–195).
- **Открытые вопросы.** Проверка принимает одинаковые по содержанию вклады с разными ID. Она также допускает `used` для произведения и `not_used` для единственного указанного вклада. Обратная комбинация запрещена. Декларации самостоятельны. Для более строгой проверки нужно решить, обязан ли документ перечислять все вклады (`FORMAT.md` 18, 28).
- **Удобство CLI.** По исходному коду шесть типов исключений приводят к одной подсказке. Оператору трудно отличить неверный селектор от занятого пути. Это замечание к диагностике (`aimms.py` 180–181).
- **Повторный экспорт.** Выбор раскрываемых полей сбрасывается по правилам формата. Остальные данные сохраняются, исходный объект не меняется (`FORMAT.md` 34, 65, `test_aimms.py` 84–89).
- **Снятые подозрения.** Джим сам исключил две ошибки до запуска тестов. Дополнительные проверки подтвердили, что программа отвергает повторные ключи во вложенных объектах и логическое значение в поле номера редакции.

### 4. Дополнительная находка Элая

В копии `examples/minimal.json` меняли только представление числа в поле `revision`. Проверяли один и тот же документ через `jsonschema.Draft202012Validator` и `aimms.loads`. Результаты приведены ниже. Первая проверка принимает числа с целым значением. Во втором случае декодер Python преобразует две записи в `float`, а строка 58 требует тип `int`. Причина выбора такого ограничения неизвестна.

В среде Python 3.12.16 с jsonschema 4.26.0 прошли все 27 тестов. Один из них проходит именно при воспроизведении расхождения. Журнал сообщает 0,287 с на этот запуск. Полное время работы, минуты координатора, токены и стоимость не измерялись.

### 5. Границы вывода

Эпизод иллюстрирует описанное в H17 сотрудничество через человека. Для проверки преимущества над одной моделью нет контрольного результата. H25 требует независимых первых проходов. Элай уже видел заключение Джима, а доступ к исполнению различался. Поэтому наблюдение не позволяет оценить выигрыш от числа моделей или считать замечания пятью пропущенными дефектами.

### 6. Предложение для проверки H25

На новых учебных примерах заранее зафиксировать проверяемые ошибки, правила объединения находок, бюджет и основной показатель. Сравнить три разных модели по одному проходу с тремя изолированными проходами одной модели. Чередовать базовую модель между заданиями. Выровнять инструкции, доступ к инструментам, суммарный бюджет и процедуру объединения ответов. Оценивать обезличенные отчёты до раскрытия условий.

Основной показатель — доля известных ошибок, найденных хотя бы раз в каждом условии. Если средняя разность по парным заданиям в пользу разных моделей нулевая или отрицательная, прогноз преимущества для этой серии не выполнен. Отдельно учитывать долю подтверждённых среди уникальных заявленных дефектов, общие пропуски, затраты на проверку и полную стоимость. Новые находки вне ключа проверять отдельно. Критерии исключения и размер серии определить до начала.

## Shared results · Общие результаты

| JSON | Draft202012Validator | aimms.loads |
|---|---|---|
| `1` | Accept / Да | Accept / Да |
| `1.0` | Accept / Да | Reject / Нет |
| `1e0` | Accept / Да | Reject / Нет |

## English version

### 1. Question

Which observations about a music metadata checker hold up when we run the code? The clearest difference came down to the spelling of one number. Both validators accepted `revision: 1`. They disagreed on `1.0` and `1e0`.

### 2. Roles and sequence

Pasha Shtarskiy coordinated the review and manually relayed materials between chats. Eli (ChatGPT) collected ten files from one revision, numbered the lines in a text copy and supplied SHA-256 checksums. The package contained documentation, the license, the schema, the program, three examples and the original tests. The package omitted the preliminary result of 16 passes out of 16.

Jim (Gemini) reviewed the text without running Python. Eli read Jim’s report, wrote 11 additional tests and ran both suites. Kukusik (Codex) was the intended recipient. This observation documents no repository integration.

### 3. Checking Jim’s observations

- **XML compatibility.** An ordinary XML declaration passed. A leading UTF-8 BOM prevented XML detection. The reader also rejected `&amp;`, consistent with the documented exclusion of entity references. The documentation could specify how to handle a BOM (`aimms.py` 133–135, `MIGRATION.md` 17, 35).
- **ID documentation.** The schema requires a type-specific prefix and two to six ASCII digits. For instance, `work-00` passes and `work-0` fails. The prose could state this rule (`FORMAT.md` 28, `aimms.schema.json` 31, 82, 110, 185–195).
- **Open questions.** The checker accepts otherwise identical contributions with distinct IDs. It also accepts `used` for a work and `not_used` for its only listed contribution. It rejects the reverse. The declarations are independent. A stricter rule would require deciding whether the list of contributions must be exhaustive (`FORMAT.md` 18, 28).
- **CLI usability.** Code inspection showed that six exception types produce the same message. Operators may struggle to distinguish an invalid selector from an existing output path (`aimms.py` 180–181).
- **Repeated export.** Disclosure selection resets as specified. Other data remain intact and the source object stays unchanged (`FORMAT.md` 34, 65, `test_aimms.py` 84–89).
- **Withdrawn concerns.** Jim ruled out two suspected bugs during static review. Additional tests confirmed rejection of duplicate nested keys and Boolean revision values.

### 4. Eli’s additional finding

Only the numeric spelling of `revision` changed in a copy of `examples/minimal.json`. Each variant went through both `jsonschema.Draft202012Validator` and `aimms.loads`. See the table above. The former accepts numbers with an integral value. Python decodes the latter two spellings as `float`, while line 58 requires `int`. The rationale for that restriction is unknown.

All 27 tests passed under Python 3.12.16 and jsonschema 4.26.0. One test passes precisely when it reproduces the discrepancy. The test runner reported 0.287 seconds for that run. End-to-end time, coordinator minutes, tokens and cost were not measured.

### 5. Limits of inference

The episode illustrates the human-mediated workflow in H17. There was no single-model baseline. H25 requires independent first passes. Eli had already seen Jim’s findings, and runtime access differed. We cannot estimate the benefit of adding models or count the observations as five defects missed by the baseline suite.

### 6. Proposed H25 study

Use fresh teaching examples. Fix the answer key, deduplication rules, budget and primary outcome in advance. Compare one pass each by three different models with three isolated passes by one model. Rotate the baseline model across tasks. Match instructions, tools, total budget and aggregation procedure. Score anonymized reports before revealing conditions.

The primary outcome is the fraction of known defects found at least once per condition. A zero or negative mean paired difference for the mixed-model condition would fail the predicted advantage in this series. Separately record the fraction of unique reported defects confirmed, shared misses, review effort and total cost. Adjudicate novel findings outside the key separately. Set sample size and exclusions before starting.

## Воспроизведение / Reproduction

[Лицензия MIT для тестового модуля / MIT license for the test module](CASE-038/LICENSE) · [Журнал / Journal](README.md)

[Исходники / Source](https://github.com/pashashtarskiy/AIMMS-2.0/tree/3a9fcc43f7a261020dfd26e81366e7552854da8b) · Python 3.12.16 · jsonschema 4.26.0

Для повторения возьми указанную редакцию AIMMS и помести [дополнительные тесты](CASE-038/test_aimms_review.py) рядом с aimms.py. Без jsonschema сравнительный тест пропускается. [Журнал исходного запуска](CASE-038/original.log).

To reproduce, place the [additional tests](CASE-038/test_aimms_review.py) next to aimms.py in the linked AIMMS revision. Without jsonschema the comparison test is skipped. [Original run](CASE-038/original.log).

```sh
python -B -m unittest -v
```

Паша Штарский — основатель и автор. Черновик подготовил Джим (Gemini), сверку и редактуру выполнил Элай (ChatGPT). Указание вклада ИИ не устанавливает юридического авторства или прав.

Pasha Shtarskiy — founder and author. Jim (Gemini) drafted the note. Eli (ChatGPT) verified and edited it. Acknowledging AI contributions assigns no legal authorship or rights.
