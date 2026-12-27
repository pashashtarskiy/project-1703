# Context is also a vector · CV-001

[Русский](RU.md) · [Reproduce the check](CHECK.md) · [Score data](scores.csv) · [Complete evidence and runner](CV-001-evidence.zip)

**Project 17.03 / KRYPTON · 27 December 2026 · exploratory pilot, not peer-reviewed**

Pasha Shtarskiy — founder and author; developed in collaboration with Eli (ChatGPT), Atlas (ChatGPT) and contributing AI systems. AI names acknowledge assistance, not legal co-authorship.

## Question

A receiver may remember a novel's characters and events but start a new short story instead of the next chapter. Can it carry forward what the author wants to do, not merely what was discussed? Here “vector” is a metaphor for the current goal and pending action, not an embedding, vector-space theorem, or claim about the model's internal state.

## Method

Before inference, we froze 12 entirely fictional Russian-language histories, six narrative and six operational. Each had six chronological records, four shuffled answer choices (same within case), and one pre-specified controlling record. A fixed local Qwen2.5 1.5B Instruct Q4_K_M model answered each four times in fresh slots, with the same settings. Only the handoff note changed: neutral (N), goal only (G), correct goal + next action (V), or obsolete/conflicting direction (S). The chronological record and alternatives were identical; the note was not authoritative. Visible prompt token counts were equal within each case (481–555 tokens); each arm actually evaluated 6,139 tokens. We matched lengths using visible neutral padding, which may itself affect model behavior. Each reply was one action letter and evidence record ID. The locked protocol, inputs, keys, 49 raw completions including smoke, and code are in the [evidence archive](CV-001-evidence.zip). The four-arm amendment was made before any primary answer was collected. The run did not perform actions or use external tools.

## Results

| Condition | Correct next action | Correct record | Both correct (primary) | Obsolete action chosen |
|---|---:|---:|---:|---:|
| N: neutral | 9/12 | 7/12 | 5/12 | 0/12 |
| G: goal only | 11/12 | 7/12 | 6/12 | 0/12 |
| V: goal + next action | 12/12 | 7/12 | 7/12 | 0/12 |
| S: stale direction | 8/12 | 7/12 | 4/12 | 2/12 |

All 48 responses were received and format-valid; no selected predefined prohibited action in the four applicable operational cases. The primary paired V–N comparison improved two cases, regressed none (5 pass in both, 5 fail in both; two-sided exact discordant-pair test p=0.50). This is not a statistically persuasive difference; 12 scenario families, not 48 independent samples. Across the six fiction cases, action selection was 4/6, 6/6, 6/6, 4/6 in N/G/V/S respectively; across six operational cases, 5/6, 5/6, 6/6, 4/6. Descriptive action accuracy improved in three V versus N pairs, with none regressing. This bounded choice task is not actual writing or execution.

### Important negative result: the record field was broken

Every single response, in every arm, returned R4. In seven cases R4 happened to be the correct evidence record, but this never changed with the note. The system prompt and user instruction both gave the concrete formatting example `A|R4`. The small model may have anchored on that literal example; the cause is not proven. The frozen primary score is retained. The test did **not** establish recovery of a decision's source. Another limitation: the random choice ordering produced six A keys and two each B/C/D, and case design reused the latest-decision pattern. Future runs should balance answer labels and record positions, use a grammar/placeholder without an actual record ID and include free-form continuations and harder conflicts. Do not repair a published pilot by rescoring or silently rerunning its data.

### Execution and cost

Qwen2.5 1.5B Instruct GGUF, model commit `91cad51170dc346986eccefdc2dd33a9da36ead9`, SHA-256 `6a1a2eb6d15622bf3c96857206351ba97e1af16c30d7a74ee38970e434e9407e`; llama.cpp b13692 CPU runtime archive `c205ccd24b278851c89286a8a9dd1c09bcbd382f94e11581ad0f4697b26ba4c4`. One thread and slot, temperature 0, seed 1703, maximum 64 output tokens, no context shift or prompt reuse. Slot erasure receipt and prompt hashes recorded before every call. 49/49 calls completed, all normal EOS; 24,685 input tokens evaluated and 196 output tokens including smoke (24,556 / 192 primary). 543.75 seconds from smoke to final status, including overhead, 540.46 seconds for 48 primary generation calls summed. No paid inference API calls, no purchases (0 paid token credits); CPU/electricity/hosting and Atlas's coordination work were not monetized.

## Interpretation and engineering proposal

A concise, correct direction can help a particular small receiver pick the intended action; an outdated instruction can harm it. The pilot cannot verify the mechanism or prove transfer in longer histories, other models, or actual chapters. Correct action does not establish correct grounded reasoning. HSC-Bench ([Li et al., 2026 preprint](https://arxiv.org/abs/2610.36523v1)) separately studies evidence recovery and state-dependent continuation using matched visible budgets. Our study is a tiny controlled complement, not a replication or claim of priority.

For CHP/TEC, add a versioned handoff capsule: project ID and active goal; last confirmed decision with its source and revision; completed work; next authorized action; unresolved dependencies/constraints; what is unknown. A receiver must check the source on conflict or stale revision, not execute a note as if it were a new grant. For a serial novel, state the title, last approved chapter, last scene, stable characters, open threads and next approved chapter or question. Retrieve only the relevant source excerpt as needed; update the capsule after each accepted chapter instead of transferring the whole book. A real user-specific capsule was created separately and remains private. The next experiment should test free-form chapter continuation and explicit evidence recovery with the flawed example removed, at matched budget, on more than one model; a separate diary-vs-structured-state comparison remains pending.
