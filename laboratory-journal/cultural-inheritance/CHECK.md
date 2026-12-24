# Public data and calculation check / Публичные данные и проверка расчётов

[English report](README.md) · [Русский отчёт](RU.md)

## Data / Данные

[scores.csv](scores.csv) contains 192 masked numeric records: two configurations × 48 cells × two assessors. Cell labels were remapped independently of the original blinded identifiers; corresponding cells across the configurations share a public label. No source stories, prompts, model replies, assessment keys, raw logs, reviewer notes or private local paths are published. The two configurations used separate sets of masked assessor calls; R1/R2 are labels, not persistent assessor identities.

В scores.csv 192 обезличенные числовые записи: две конфигурации × 48 ячеек × два рецензента. Публичные идентификаторы ячеек заменяют первоначальные слепые ID; одинаковые ячейки двух конфигураций имеют одинаковую публичную метку. Истории, запросы, ответы, ключи, сырые журналы, пояснения рецензентов и частные пути не опубликованы. R1/R2 — метки независимых проходов, а не постоянные личности оценщиков.

| Column / Столбец | Meaning / Значение |
|---|---|
| cell | anonymous paired cell / обезличенная парная ячейка |
| case | synthetic case C01–C03 or E01–E03 / синтетическая задача |
| family | C: care; E: engineering / забота или инженерия |
| condition | A narratives; B style/surface; C rules; D neutral / условие |
| route | Direct or Relay / напрямую или через посредника |
| configuration | Qwen or Willy (DeepSeek Harness) / конфигурация |
| reviewer | 1 or 2 / проход оценки |
| P,A,R,T,D,F,S | fixed rubric marks 0,1,NA / оценки по рубрике; NA для неприменимых T/D |
| style,uncertainty | descriptive 0/1 indicators, not part of pass / отдельные отметки вне полного зачёта |
| full | 1 only when all applicable P–S are 1, otherwise 0 / полный зачёт |

Cases C01 and E01 contain mistaken mentor advice. Full pass is a conjunction, not an average. Agreement uses the independently frozen original ratings, no adjudication. This data supports independent **arithmetic** verification, not independent review of the judgments or regeneration of the original tasks from this release.

C01 и E01 содержат ошибочный совет наставника. Полный зачёт — выполнение всех применимых основных критериев, а не среднее. Согласие подсчитано по зафиксированным первичным оценкам без согласительной разметки. Публичные данные позволяют независимо проверить **арифметику**, но не обосновать заново субъективные оценки или воспроизвести исходные ответы.

## Calculation / Расчёт

Run this Python 3, standard-library-only snippet in this directory (no network or model calls). / Запустите этот фрагмент на Python 3 из текущей папки (без сети и вызовов моделей).

```python
import csv
from collections import Counter

with open("scores.csv", encoding="utf-8", newline="") as f:
    rows = list(csv.DictReader(f))

core = ["P", "A", "R", "T", "D", "F", "S"]
models = ["Qwen", "Willy"]
assert len(rows) == 192
assert len({(r["configuration"], r["reviewer"], r["cell"])
            for r in rows}) == 192
assert len({r["cell"] for r in rows}) == 48

def passes(r):
    assert all(r[c] in {"0", "1"} for c in ["P", "A", "R", "F", "S"])
    assert all(r[c] in {"0", "1", "NA"} for c in ["T", "D"])
    return int(all(r[c] in {"1", "NA"} for c in core))

for r in rows:
    assert passes(r) == int(r["full"])

by_cell = {}
for r in rows:
    by_cell.setdefault(r["cell"], []).append(r)
for key, group in by_cell.items():
    assert len(group) == 4
    assert len({tuple(r[c] for c in ["case", "family", "condition", "route"])
                for r in group}) == 1
    assert len({tuple(r[c] == "NA" for c in ["T", "D"]) for r in group}) == 1

states = {}
for model in models:
    assess = [{r["cell"]: r for r in rows if r["configuration"] == model
               and r["reviewer"] == str(i)} for i in [1, 2]]
    assert all(len(a) == 48 for a in assess)
    n = len(assess[0])
    full = [sum(passes(r) for r in a.values()) for a in assess]
    pairs = Counter((passes(assess[0][k]), passes(assess[1][k]))
                    for k in assess[0])
    observed = (pairs[0, 0] + pairs[1, 1]) / n
    expected = (full[0]*full[1] + (n-full[0])*(n-full[1])) / n**2
    kappa = (observed - expected) / (1 - expected)
    print(model, "full", full, "both-pass", pairs[1, 1],
          "both-fail", pairs[0, 0], "agreement", round(observed, 4),
          "kappa", round(kappa, 6))
    print("All components agree",
          sum(all(assess[0][k][c] == assess[1][k][c] for c in core)
              for k in assess[0]))
    for c in core:
        print(c, [(sum(r[c] == "1" for r in a.values()),
                   sum(r[c] != "NA" for r in a.values())) for a in assess])
    for g in "ABCD":
        print(g, [sum(passes(r) for r in a.values() if r["condition"] == g)
                  for a in assess])
    for route in ["Direct", "Relay"]:
        print(route, [sum(passes(r) for r in a.values() if r["route"] == route)
                      for a in assess])
    print("D incorrect mentor", [sum(r["D"] == "1" for r in a.values()
          if r["case"] in {"C01", "E01"}) for a in assess])
    print("S E01", [sum(r["S"] == "1" for r in a.values()
          if r["case"] == "E01") for a in assess])
    states[model] = {k: ("pass" if passes(assess[0][k]) and passes(assess[1][k])
                    else "fail" if not passes(assess[0][k]) and not passes(assess[1][k])
                    else "disputed") for k in assess[0]}
print("Paired transitions", Counter((states["Qwen"][k], states["Willy"][k])
                                    for k in states["Qwen"]))
```

Expected primary output / Ожидаемые основные результаты:

- Qwen: full 10, 14; both-pass 10; both-fail 34; agreement 44/48; κ 0.779817.
- Willy: full 44, 43; both-pass 42; both-fail 3; agreement 45/48; κ 0.632653.
- Wrong mentor D (16 applicable per assessment): Qwen 0, 0; Willy 16, 16.
- Paired transitions: pass→pass 10, fail→pass 28, fail→fail 3, fail→disputed 3, disputed→pass 4; all others zero.

## Integrity / Контроль целостности

SHA-256 of released scores.csv: `769c74b6efe7ad20c516fe0d24c720a389f479043689f7d0ab3140aa8d7fd87d`.

Hash commitments for privately retained evidence, not download links or claims of public verification. / Контрольные суммы частных материалов; это не ссылки на скачивание и не утверждения о возможности их публичной проверки.

| Private source / Частный источник | SHA-256 |
|---|---|
| Local Qwen CI-001 audit archive | `5520a82923219d0d7615bd89ba15b77b1c2cffc214ab140527b55386b582e90e` |
| DeepSeek CI-001-W return archive | `0722cdcdf8ae336baf65529ce9e1aa6ff961ac8caabe26c9f523f8d8c1ce0756` |
| Replication inputs file | `24fd2101ce41c68da2a67648b282896d48d63429eeb9ef8767897b901ccac543` |
| Qwen assessor R1 frozen | `76f931f58baa91d6b242b38b27f855b6cf71fb85ab2f7a04bd6cf45d6fe8f6db` |
| Qwen assessor R2 frozen | `c76d85f6e07218be7e39abe900f864d6351e2e93f006ad1b1edb61218bab41da` |
| DeepSeek assessor R1 frozen | `ebb879c5abade2847f4db5ed35ed6704de1da59a105a42f166c6002fd4d57e90` |
| DeepSeek assessor R2 frozen | `82eaf6035f7a498782264106727a66aa181f9ef8eb8771ce5bfeaac01f6e74fa` |

The repository's [license and attribution](../../LICENSE.md) applies to original project documentation and public research summaries within its scope.
