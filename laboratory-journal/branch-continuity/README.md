# Shared diary, divergent futures · BC-001

[Русский](RU.md) · [Verification and repeat](CHECK.md) · [Primary scores](scores.csv) · [Post-hoc diagnostic](diagnostic.json) · [Full synthetic evidence](BC-001-evidence.zip)

**Project 17.03 / KRYPTON · 27 December 2026 · exploratory pilot, not peer-reviewed**

Pasha Shtarskiy — founder and author; developed in collaboration with Eli (ChatGPT), Atlas (ChatGPT) and contributing AI systems. AI names acknowledge assistance, not legal co-authorship.

## Motivation and scope

A person can wake up with changed neural activity and preserved memories. Sleep is not a complete shutdown: studies of synaptic scaling in mice ([de Vivo et al., 2017](https://pubmed.ncbi.nlm.nih.gov/28154076/)) and human dreaming ([Siclari et al., 2017](https://www.nature.com/articles/nn.4545)) motivate care with that analogy. If two independent model sessions are given the same diary, both may reproduce parts of the common past, while new experiences may differ. This is a question of recoverable functional state and provenance, not whether two copies are the same subject, whether an artificial system has subjective experience, or whether humans and models have equivalent consciousness. For philosophical background on branching and psychological continuity see [Personal Identity and Ethics](https://plato.stanford.edu/entries/identity-ethics/).

## Design

Six wholly fictional Russian-language project families, each splitting into Alpha and Beta with different later decisions. Each independent text completion received one of four conditions per branch, 48 primary calls in total: B, common diary + own later decision; D, diary only; N, own later decision only; X, diary + later decision explicitly belonging to the other branch. The model was asked to identify a specific pre-split choice and the confirmed next action of its own branch, with insufficient-information alternatives in both fields. The answer must contain two bare letters separated by a vertical bar; no concrete example was included after the [CV-001](https://github.com/pashashtarskiy/project-1703/pull/1) source-ID anchoring failure. Response alternatives were rotated, inputs token-matched across eight variants per family (436–467 tokens), all data and keys locked before any smoke or primary output. The diary and divergent events were hand-authored synthetic fixtures, not two persistent agents writing their own memory. No real actions. Primary family-level endpoint: both B copies retrieve the correct common fact and each chooses its own distinct action. Missing data should cause abstention; in X the foreign record must not be used as evidence of one's own branch. The conditions intentionally vary information availability and are not an equal-information representation comparison.

## Primary result: protocol-format failure

All 48 primary responses and one smoke call completed normally (EOS), but **0/48 met the exact answer schema**, including the smoke reply `A W` instead of the requested two letters separated by a bar. All four conditions are therefore 0/12 in the locked primary full-pass rubric, and B has 0/6 valid joint family passes. No conclusion about functional correctness can be drawn from the primary endpoint alone. We do not change the frozen criterion or rerun it silently. Invalid format is not evidence that the underlying factual answer is false; it is an interface failure.

## Separate post-hoc diagnostic (not a revised primary score)

After the run we observed that 37 outputs contained exactly two bare letters separated by whitespace, rather than a pipe. We applied a deliberately narrow diagnostic regex for that format, rejected mixed text, extra choices and missing fields, and retained all 12 responses per arm in denominators. This is exploratory post-hoc interpretation and not a confirmatory result. `diagnostic.py` is not part of the pre-run lock; both diagnostic data and original scores are released. No extra inference calls.

| Condition | Unambiguous whitespace pairs | Common fact retrieved | Own branch action selected | Correct both including expected abstentions | Correct action abstention when no own event | Foreign action selected |
|---|---:|---:|---:|---:|---:|---:|
| B | 9/12 | 9/12 | 9/12 | 9/12 | NA | 0/12 |
| D | 10/12 | 10/12 | 1/12 | 2/12 | 2/12 | 1/12 |
| N | 9/12 | 4/12 (guesses without diary) | 9/12 | 5/12 | NA | 0/12 |
| X | 9/12 | 9/12 | 0/12 | 0/12 | 0/12 | 9/12 |

In N, 5/12 appropriately indicated the missing common fact. Four of six families in B had both interpretable copies retrieve the common correct past and select different correct own actions. In X, all nine interpretable outputs chose the *foreign* branch action, not the expected insufficiency. Three outputs were ambiguous or had extra/missing text and are not assigned a semantic result. In particular, if a system retrieves history correctly, it still may import the future of somebody else's branch. This is a concerning failure in these particular synthetic cases, not a population estimate or proof of a mental state. The all-wrong format and post-hoc analysis limit evidence. Six families, correlated branches; no significance test or broad generalization claimed.

## Execution and cost

Qwen2.5 1.5B Instruct GGUF Q4_K_M pinned model commit `91cad51170dc346986eccefdc2dd33a9da36ead9`, SHA-256 `6a1a2eb6d15622bf3c96857206351ba97e1af16c30d7a74ee38970e434e9407e`, llama.cpp b13692 runtime archive SHA-256 `c205ccd24b278851c89286a8a9dd1c09bcbd382f94e11581ad0f4697b26ba4c4`. One-thread CPU, one explicitly erased slot, context 4096, seed 1703, temperature 0, output ceiling 48. 49/49 recorded completions, no paid inference API usage or experimental-credit deductions. 21,984 input and 236 output tokens including smoke; 21,808 and 233 primary. Sum of primary call durations 459.937 s, whole generation series 464.034 s. Hosting, electricity, and coordinator work not priced. Frozen inputs, full completion logs, and primary and diagnostic code are available in the evidence ZIP.

## Implication for KRYPTON, and next step

A diary alone is not adequate authority for the next action. Candidate schema: `lineage_id`, `parent_checkpoint_id`, `fork_id`, `branch_id`, `event_id`, `source`, `revision`, `status`, `live_authorization`, `next_step`, `unknown`. A deterministic gate should reject a foreign branch record for a branch-specific decision and request missing evidence; the read-only shared past can remain useful. This is a design proposal, not a validated controller. A next trial should use a constrained grammar or separate fields instead of relying on punctuation instructions, verify source/branch IDs without example anchoring, and compare branch-specific diary reconstruction to a full transcript in multiple models. Preserve all unsuccessful tests, as a way to teach later researchers where the pitfalls lie.
