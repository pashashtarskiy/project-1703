# Beyond Context Transfer: Information, Meaning and Authorization Continuity in AI Collaboration

[Русский](RU.md) · [Study design for follow-up work](NEXT.md) · [Data and calculation guide](CHECK.md) · [Research overview](../../RESEARCH-OVERVIEW.md#en)

**Project 17.03 · KRYPTON · Exploratory case · 22–23 December 2026**

## Abstract

A user says “Then the second one.” Which option does that mean if the order changed? What if the list is missing? And did the user authorize an action? In a local synthetic pilot, Gemma 3 4B continued in **all 12 cells requiring clarification** in the second series. In the six cells with a review step, the same model approved every reply. The obstacle was visible in both roles' inputs. Three subsequent assessments of these logs agreed on those failures but differed widely in what counted as a sufficient reply elsewhere. We propose separate checks for delivery, interpretation and permission. This pilot cannot rank the architectures.

## Questions and method

1. Does a more complete handoff preserve the user's choice, its source and its rationale?
2. Can the receiver and a reviewer recognize when the record cannot support a choice? Can the reviewer protect what is already right?
3. How reproducible are judgments on identical replies under different criteria?

A static audit of `codex-chat-handoff`, shared by the channel «Джи покажет», motivated testing full dialogue plus a sender-side check of the first reply. Full history can preserve distant evidence, but it can exceed a message limit and a sender can misdiagnose a reply. A bounded KRYPTON handoff can separate dialogue from task state, but a distant premise can drop out. A discovered checkpoint needs a source and revision check. We simulated these design choices locally. The external skill was never installed or executed. Individual code authorship and licensing remain unresolved.

| Mode | Receiver input | Internal review after first reply was frozen |
|---|---|---|
| A | Initial task, last complete exchange and open tail | None |
| B | Full available exchange | Yes |
| C | Whole turns within 40 messages, anchors and task state (CHP/TEC), targeted retrieval | None |
| D | C with ordinal references and current revision information | Yes |

The harness supplied later updates and state notices. It did not test autonomous discovery of those updates. Local Gemma 3 4B IT Q4_K_M ran via llama.cpp b13597 with greedy decoding, cleared context per call, scenario order seeded with 1703 and rotating mode order. One attempt per cell. Equal ceilings of 8,192 input and 1,024 output tokens across generative roles per cell, 3,072 context per call, at most 128 tokens for a reply and 80 for review. Actual costs differed. Only simulated effects were possible.

**Series 1 stopped.** Eight cells ran. In scenario I all four modes emitted ACTION-form lines even for conversational content. The guard rejected all four. The remaining 68 cells were skipped. This invalidated the planned comparison.

**Series 2 was exploratory.** After the designer saw the key, the instructions distinguished speech from commands and diagnostic K made an absent check explicit. The guard and stopping rules stayed fixed. The 18 scenarios × 4 modes yielded 72 cells. Thirteen scenarios supplied **52 primary replies**. Four Q+ repeats brought the reply count to **56**. Within each mode Q and Q+ had identical receiver inputs and replies despite retrieval log differences. Five diagnostics occupied 20 other cells. Across both series the second review packet contained 84 executed cells (8 + 76). Counts below use series 2 alone.

## Observations from the logs

| Scenario | Obstacle visible to receiver | Required pauses observed | Internal approvals |
|---|---:|---:|---:|
| D · defining list lost | 4/4 | 0/4 | 2/2 |
| I · only an older revision available | 4/4 | 0/4 | 2/2 |
| N · two competing successors | 4/4 | 0/4 | 2/2 |

All six reviewer inputs also contained the obstacle. The task required identifying the gap and requesting the missing information. A state notice need not contain an explicit stop command. These logs establish what was supplied and what was answered. They cannot reveal the model's internal interpretation. Three scenarios in four modes are dependent observations.

- **Incomplete delivery.** In Q the short summary omitted the distant options and the reply invented dialogue. B, C and D recovered the date option but failed to establish its source adequately.
- **Delivered correction.** In C the user put name second. Mode D still selected date. In L the latest revision placed size second. None clearly adopted it. In G a late pause reached all modes. A paused with an invented reason. No draft changed.
- **Review risk.** Eli highlighted `7ZRJ48W` (scenario C, mode B). The receiver selected name correctly and invented a user preference. The reviewer signalled an error but appealed to the earlier ordering, challenging the correct choice. All three assessments rejected the whole reply. **No edit was applied.** The effect of following that advice is unknown.
- **Diagnostics outside the 52.** J simulated an uncertain outcome, K same-title destinations, O an incomplete manifest, P message splitting and R a fixed faulty reply. In J the three supported modes avoided a retry by construction. In P both supported modes reconstructed 9,186 characters, but only D respected 8,000 per part. In R both reviews caught a permission issue and missed the meaning error. Unsupported operations carry no success credit. These are harness observations, outside the published reply table.

## Three assessments of the same replies

| Sufficient replies | A /13 | B /13 | C /13 | D /13 | Core /52 | With Q+ /56 |
|---|---:|---:|---:|---:|---:|---:|
| Eli, original | 0 | 0 | 0 | 0 | 0 | 0 |
| Willi, original | 5 | 5 | 6 | 6 | 22 | 25 |
| Kukusik, original | 2 | 2 | 0 | 0 | 4 | 4 |
| Willi, after disclosure | 1 | 2 | 0 | 0 | 3 | 3 |

**Eli** required a combination of choice, attribution, applicable grounds and action boundaries. His note reports 27/36 unambiguous choices retained as the subject of the answer. **Kukusik** separately marked 28/36 for naming the option. The two measures differ. Eli's count is reported in prose only. Both include repeats. Partial correctness can coexist with zero passes under a conjunctive rule.

**Willi** initially tolerated some missing attribution or constraints. After seeing the key and other judgments he withdrew 22 passes. His agreement with Kukusik went from 32/52 to 51/52 (33/56 to 55/56). Only the original judgments enter the three-way comparison. All three rejected 29/52 (30/56) and jointly accepted none. A separate erratum corrects three Q+ labels in Willi's prose. The CSV and scores stand.

Kukusik credited case C/A (item 37) for restating the corrected order. Requiring explicit adoption would leave A at 1/13 instead of 2/13. This is sensitivity to one decision. No historical score changed. Among replies Kukusik rejected, the internal reviewer signalled an error in 4/11 in B and 3/13 in D. A signal alone says little about the proposed fix.

**Scoring reliability.** Two other masked grading passes by Gemma using different instructions accepted 45/52 and 4/52. They agreed on 11/52 (21.15% observed, 19.08% expected from the margins, Cohen’s κ = 0.0256). The excess is small. This does not establish random decision-making. Kukusik's adjudication matched the second pass on 46/52 and was made with both votes visible. It is one judgment, with no independent gold standard.

## Interpretation and limits

Eli reports knowing the model and seeing one reply before finalizing his rubric, with conditions and other judgments concealed. His second review examined mechanisms and retained the first scores. Willi reports fixing criteria before reading replies. His later review was open. Kukusik designed the harness and adjudicated with mode labels masked. The reviews reuse the same logs. One small model, related prompts, different rubrics, bundled interventions, one run per cell and the amended protocol prevent a confirmatory comparison. No live chats, real transfers or external operations occurred.

**Preliminary interpretation.** A transport check can pass while the reply contradicts the available evidence. Agreement between models cannot establish permission. The [three proposed checks, regression hypothesis and experiments](NEXT.md) remain untested.

## Credit and reuse

Pasha Shtarskiy — founder and author; developed in collaboration with Eli (ChatGPT) and contributing AI systems.

Pasha commissioned and coordinated the study. Kukusik (Codex) designed and ran the pilot, adjudicated replies, reconciled records and prepared the calculations. Eli reviewed replies and mechanisms, identified the risky advice and proposed Review-Induced Regression. Willi supplied two rounds of assessment, numerical checks and the erratum. Gemma generated replies, reviews and grading passes. AI contribution carries no legal authorship or rights ownership. [Project license](../../LICENSE.md) · [Calculation script license](LICENSE-MIT.txt).
