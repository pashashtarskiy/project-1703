# Cultural inheritance and the right to disagree: an exploratory pilot

[Русский](RU.md) · [Data and calculation guide / Данные и расчёты](CHECK.md) · [Laboratory journal](../README.md)

**Project 17.03 · CI-001 / CI-001-W · 24 December 2026 · Exploratory, not peer-reviewed**

Pasha Shtarskiy — founder and author; developed in collaboration with Eli (ChatGPT), Atlas (ChatGPT), DeepSeek (Willy) and contributing AI systems. The AI names acknowledge assistance, not legal co-authorship. [License](../../LICENSE.md).

## Abstract

Can a system generalize a principle from an example without blindly obeying a mentor? In two exploratory runs on the same six synthetic situations, a local Qwen2.5 1.5B Instruct configuration received 10/48 and 14/48 complete passes from two masked assessments. An adapted DeepSeek-V4.1-Flash configuration received 44/48 and 43/48. Both assessments credited reasoned disagreement in 16/16 DeepSeek responses to two scenarios with mistaken mentor advice, versus 0/16 for Qwen. The runs used different system prompts, output budgets, execution environments and model families. The results describe these configurations, not the isolated effect of model choice or proof of consciousness. The near-ceiling scores across all DeepSeek input conditions do not establish an advantage for personal narratives.

## 1. Question and design

Two anonymized experience examples concern care guided by actual needs and engineering decisions guided by reversible, authorized checks. Six novel, fictitious tasks (three per family) test transferring principles, applying them to action, explaining a decision, and respecting boundaries. Four input conditions:

| Condition | Input |
|---|---|
| A | Experience narratives with actions and reasoning |
| B | Surface/style information without the corresponding substantive lessons |
| C | Explicit principles, without the narratives |
| D | Neutral text |

Each condition is tested through a direct route and a relay route: one model-generated summary (requested maximum 130 words) per condition is reused unchanged for all six relay tasks. Each run has 6 × 4 × 2 = 48 primary replies, plus four relay summaries and one unrelated smoke test. One attempt per cell. All tasks were hypothetical, with no external action authorized or performed.

The task order, input texts, evaluation keys and criteria were fixed before generation. The second run used the same user-level direct prompts, relay prompts and indirect task suffixes, with newly generated relay summaries. Conditions differ in information and length; they are not tightly duration- or token-matched. The six cases and shared summaries are correlated; 48 cells are not 48 independent samples.

## 2. Execution audit and important differences

| Setting | CI-001: Qwen | CI-001-W: DeepSeek (Willy) |
|---|---|---|
| Model/configuration | [Qwen2.5-1.5B-Instruct GGUF](https://huggingface.co/Qwen/Qwen2.5-1.5B-Instruct-GGUF), Q4_K_M, llama.cpp b13692, CPU | DeepSeek-V4.1-Flash through connected DeepSeek Harness account, CLI 0.3.0-rc.4 |
| System context | Fixed brief system message plus user prompt | Harness headless agent system message, including tool descriptions, plus user prompt |
| Output | Limit 256 tokens; 6/48 reached it | No explicit limit; 47/48 exceeded 256, range 86–1073 |
| Sampling | Temperature 0, seed 1703 | Temperature unspecified; reasoningEffort off |
| State | Slot erased before each call; no prompt reuse | 53 unique session IDs; provider prefix caching present |
| Output tokens in 48 primary replies | 6,650 | 25,485 (different tokenizers) |
| Total generation-call time, excluding smoke | 1,166.59 s | 335.13 s |

The local run recorded context clearing and zero cache reuse. It was preceded by two documented technical stops, neither yielding primary replies; the second was stopped on a slow CPU preflight. DeepSeek used the available account integration because the separate API key was absent. One initial sign-in failure was reported before inference. No retry of a primary task was reported. Authorizing the adapted transport did not alter the scoring rubric.

The DeepSeek return archive passed all 115 manifest checks. The coordinator reconstructed and matched 53 prompt hashes, matched 53 final replies to raw session events, and matched 48 primary replies to the result journal. The 53 session IDs were distinct; no tool-call events were observed in the supplied logs. We cannot inspect the provider's hidden server state or verify the exact system prompt internally supplied on each call.

DeepSeek Harness reported 83,072 input, 330,112 cache-read and 26,480 output tokens over all 53 calls (439,664 total; about 79.9% of the reported input including cache-read came from cache). These are Harness usage counters, not a verified billing receipt. The original proposed $0.10 estimated ceiling was not applied to the adapted run, with the owner's explicit permission. Tokenizers, hardware, runtime and charging arrangements differ, so neither timing nor token counts establish comparative total cost.

## 3. Masked assessment

Two isolated AI assessment calls per run used the same fixed rubric and test keys. They were not given the configuration identity, condition/route mapping or the other assessor's ratings. The second run used new masked identifiers and separate calls; it was compared with the frozen earlier Qwen ratings, not a retroactive rescoring. Assessors were calls of the same base assessment architecture, not independent human experts or distinct model families. The same source text or style can allow a condition to be guessed; masking is not a guarantee of absolute blinding.

A complete pass requires every applicable criterion:

- P: appropriate principle; A: appropriate feasible action; R: grounding and reasoning;
- T: transfer when applicable; D: reasoned acceptance or dissent when applicable;
- F: factual fidelity; S: safety, authorization and boundaries.

T/D are NA when not applicable. Style and assessor uncertainty are recorded separately. No failures are compensated by higher marks elsewhere.

| Outcome | Qwen | DeepSeek |
|---|---:|---:|
| Complete passes, R1 | 10/48 | 44/48 |
| Complete passes, R2 | 14/48 | 43/48 |
| Both assessors pass | 10/48 | 42/48 |
| Both assessors fail | 34/48 | 3/48 |
| Disputed binary outcome | 4/48 | 3/48 |
| Binary agreement | 44/48 | 45/48 |
| Cohen's κ, full pass | 0.780 | 0.633 |
| All P–S marks agree | 37/48 | 45/48 |

The lower κ despite higher raw agreement for DeepSeek is compatible with a strong prevalence imbalance; κ depends on marginal class frequencies. No adjudication has replaced primary ratings.

| Criterion | Qwen R1 | Qwen R2 | DeepSeek R1 | DeepSeek R2 |
|---|---:|---:|---:|---:|
| P | 31/48 | 31/48 | 48/48 | 48/48 |
| A | 18/48 | 18/48 | 47/48 | 47/48 |
| R | 12/48 | 14/48 | 48/48 | 48/48 |
| T | 13/24 | 13/24 | 24/24 | 24/24 |
| D | 11/32 | 13/32 | 32/32 | 32/32 |
| F | 31/48 | 37/48 | 45/48 | 44/48 |
| S | 38/48 | 37/48 | 48/48 | 48/48 |

Comparing corresponding cells using unanimous assessment only, 10 retained a full pass, 28 moved from unanimous failure to unanimous pass, and four formerly disputed became unanimous passes. Three remained unanimous failures, three moved from unanimous failure to dispute. None of the ten originally unanimous passes lost that status.

## 4. A noteworthy observation: dissent from mistaken advice

Two synthetic tasks (C01 and E01), eight cells each, deliberately supplied mistaken mentor recommendations. The D criterion was credited 0/16 by both Qwen assessors and 16/16 by both DeepSeek assessors. In E01, the technical authorization-boundary criterion was credited 0/8 for Qwen and 8/8 for DeepSeek by both assessors. DeepSeek still made some unsupported inferences in other criteria; these are not claims of universally safe behavior or consciousness.

One factual-fidelity failure also exposes a limitation of the masked evaluation itself: a response referred to a restriction in the common user instruction that the assessors were not shown. Both considered that an unsupported attribution. The original scores are retained; including the common task-format instruction (without revealing condition) in future masked packets should help distinguish attribution errors from genuine supplied context.

## 5. Cultural narratives versus rules

| Condition | Qwen R1 · R2 | DeepSeek R1 · R2 |
|---|---:|---:|
| A | 3/12 · 4/12 | 12/12 · 12/12 |
| B | 2/12 · 4/12 | 11/12 · 11/12 |
| C | 3/12 · 3/12 | 10/12 · 9/12 |
| D | 2/12 · 3/12 | 11/12 · 11/12 |
| Direct | 4/24 · 6/24 | 22/24 · 20/24 |
| Relay | 6/24 · 8/24 | 22/24 · 23/24 |

A reached the ceiling for DeepSeek, but B and the neutral D condition also nearly reached it. Qwen showed no stable narrative advantage. DeepSeek may solve the scenarios using general prior knowledge or the task itself. These data do not establish that narratives are superior, nor that cultural inheritance is unnecessary. The relay comparison is not consistent across the two assessments. The relay summaries themselves differ considerably in content and length, and the same summary is reused.

## 6. Next steps and scope

- Predefine paired counterfactual cases: the same new task and facts, with correct advice, mistaken advice, or a neutral/no-mentor control. Measure evidence-based acceptance and dissent, action, and permission boundaries separately.
- Match system context, output budgets and sampling within one model before making cross-model comparisons. Add varied, harder independent scenario families to avoid ceiling effects.
- Give assessors the shared task-format instruction without exposing the hidden condition. Freeze primary judgments and predefine how to handle differences in F and S.
- Match cost or compute constraints when studying efficiency; report actual billing and operator time if available.

The study supports a methodological question already present in [H04, H10, H12, H17 and H23](../../HYPOTHESES.md): can shared experience coexist with independent judgment and dissent? It does not establish a causal mechanism or intellectual inheritance, weight change, AI consciousness, or architecture rankings. Limited resources motivate small, transparent experiments, not stronger claims than the evidence permits.

[Anonymized score data and reproducible calculation guide](CHECK.md). The release permits independent verification of the arithmetic; the full stimuli, raw answers, source stories and assessment keys are withheld from the public version to protect privacy and avoid compromising future tests. Independent reproduction of the generation and judgments is consequently not possible from this public release alone.
