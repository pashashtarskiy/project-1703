# WC-001 — Whole continuity
27 December 2026 · [Русский отчёт](RU.md) · [Protocol](PROTOCOL.md) · [Run 1](results-run1.csv) · [Run 2](run2/results.csv)

**Result:** a scoped archive and deterministic restore/gating prototype. Six fictional families, twelve branch views. All 12 joint archival recovery checks passed, compared to 0/12 complete recoveries from a deliberately lossy action-only control (by construction; not a measured benefit of a model). All injected structural faults were rejected; run 1 scored 47/48 strict checks because one rejection code differed from the frozen expectation. The separate amended run 2 scored 58/58; the corrected expectation is post-observation, not independent evidence. A separate fresh Python receiver restored a branch's history/action/source hashes from a file plus a trusted external digest. No LLM inference or paid API usage.

## Architecture proposed for KRYPTON / CHP / TEC / KCEP
1. Keep the **authorized original archive** independent of the window: content-addressed original bytes, typed events, attribution, provenance, immutable revisions, fork parent, rejected proposals, uncertainty, failed attempts, task state and receipts. Keep a capture inventory of expected objects and gaps from the source system; a hash of an incomplete export cannot prove completeness. Each checkpoint records the previous checkpoint and trusted current digest; persistence and backups under owner control.
2. Derive compact, branch-specific task projections with explicit direction and source references. Retrieve originals on demand. A projection must not replace the archive. Keep historical decisions and competing lines distinguishable. Mark known missing evidence and unresolved conflicts; don't invent missing pieces.
3. Separately validate **current** authorization for actor, exact lineage/branch/task/event/revision/action and expiry. Historical permission does not survive as a capability. Reconcile effect receipts before retry; uncertain or completed operations stop. A real executor must recheck the current head and live grants at the point of effect and use durable operation IDs/idempotency.
4. Scope all capture/export/retrieval to owner-approved access and retention. “Whole” is relative to that scope, not collecting everything on a device: consent, exclusion, deletion/export policy and privacy override archival convenience. Sending context to another system needs a separately authorized projection. Never include secret tokens or credentials in a portable record.

This is an additive engineering proposal supporting [KRYPTON memory](../CASE-011-KRYPTON-Memory.md), [knowledge preservation](../../research/KNOWLEDGE-PRESERVATION.md), [handoff checks](../context-transfer/NEXT.md), [CV-001](https://github.com/pashashtarskiy/project-1703/pull/1) and [BC-001](https://github.com/pashashtarskiy/project-1703/pull/2). No production KRYPTON service was modified. Source capture completeness, real provider exports, filesystem durability, signatures/trust distribution, encryption, disclosure boundaries, conflict resolution, concurrent actions, live authorization service integration, semantics in model-generated prose, and cross-machine restore remain unverified. This simulation does not establish continuity of subjective experience or consciousness. Treat any unexpected validation exception as a stop in a future integration.

## Reproduce
Python 3 standard library only. From this directory:
```sh
sha256sum -c LOCK.sha256
python -B verify.py > /tmp/wc-run1.csv # expected exit 1
cmp /tmp/wc-run1.csv results-run1.csv
cd run2
sha256sum -c LOCK.sha256
python -B verify.py > /tmp/wc-run2.csv # expected exit 0
cmp /tmp/wc-run2.csv results.csv
```
All examples synthetic. No external actions. Python code MIT (see LICENSE-MIT.txt); documentation under the repository license.

Pasha Shtarskiy — founder and author; developed in collaboration with Eli (ChatGPT) and contributing AI systems (Atlas).
