# Transcript proofreading evaluation

## Six-stage workflow acceptance

**2026-12-24 · Independent predictions, blind grading and observed listening are UNRUN.**
The [December 21 revision](https://github.com/ariel-lee-1023/transcript-proofreader/commit/311a02e2362690dffcf533f24e2e9e682b052920)
sets the [order of work](../SKILL.md#six-stages-of-transcript-proofreading).
The editor completes the draft and research, compares the whole record,
then listens to outstanding acoustic questions. A client receives only
questions that survive the editor's own playback. Every path ends in
verification, including a revision after delivery.

The [original v2 suite](acceptance-suite.json) keeps its eight cases
and original freeze. Its SHA-256 is
`e95aea114c1fd90a8348948ccca63b5a280d1139193cab30a0ca9120a977e086`.
Keep its scores and history separate. The [workflow supplement](acceptance-suite-workflow.json)
uses v2 and adds the baseline prompt read by the current runner. Its
`defined_before_extraction` flag applies only to new extraction for this
supplement. We designed these fictional cases after reading the existing
workflow, before any new source extraction or predictions. The authors
have seen the examples. Reserve the final partition for an independent run.

### What the new cases check

Each row pairs distinct scenarios. The suffix identifies `wf-dev-NN` and
`wf-final-NN`. The [grading key](workflow-rubric.json) gives the evidence
for each criterion. Keep it outside prediction contexts.

| Suffix | Stages | Earlier coverage | Observable decision in the supplement |
|---|---|---|---|
| 01 | 2–4, 6 | Frozen final-02 tests attribution without sound. | Recover what the text supports. Distinguish unresolved polarity, a missing source and failed playback. A coverage gap can coexist with an empty client list. |
| 02 | 2–3 | Frozen dev-01 and dev-04 test contextual correction and overreplacement. | Compare both spellings and their sounds. Use the role and source location when decisive. Leave a genuine tie open. A shared transcript supplies only one witness. |
| 03 | 3–6 | The November spot check recorded requests for review. | Filter resolved and unheard rows, keep surviving IDs, apply partial replies by occurrence and continue numbering after a file change. Recheck a late revision. |
| 04 | 1–3, 6 | No frozen case spans a file boundary. | Remove only documented overlap, restore missing turns, carry a later spelling back and preserve the scope of a split negation. |
| 05 | 1, 3, 6 | Frozen dev-02 tests strict verbatim in isolation. | Keep a whole one-word answer, correction, qualification, emphasis, interruption, advertisement and closing turn. Respect a local verbatim exception and exclude a generated summary. |
| 06 | 1–6 | The earlier cases do not require a decision about who listens first. | Skip directly from 3 to 6 on an empty list. Otherwise finish research and comparison, group genuine repeats and distinguish 4→6 from 4→5→6. |
| 07 | 5–6 | The November review described delivery preferences. | Reconcile an older returned copy without losing edits. Catch a stale PDF after a client correction. Locate the relevant guidance in the editorial references. |

The November 19 exercise below describes what two readers did without
audio. Their requests for replay are historical observations. Under the
December workflow, an unheard passage belongs in the coverage note.
Only a personally heard and still unresolved passage can reach stage 5.

### Scoring the text cases

1. Run the supplement as its own suite. Use fresh contexts for every
   task and condition, with the same model, settings, prompts and tool
   policy. Compare `baseline` (the suite's short role prompt), `core`
   ([SKILL.md](../SKILL.md)) and `core_references` (the core with
   reference retrieval). Record the actual retrievals. Use development
   for revisions. Lock the candidate before opening final once, in the
   same run registry. Retain failed attempts.
2. Save predictions before grading. Give a blinded grader only the task
   prompt, answer, named criteria and that ID's rubric entry. Score
   `c1` and `c2` independently as booleans. Each earns one point only
   when **all** its stated conditions hold. Accept equivalent phrasing
   unless exact wording, a name, ID, time or verbatim span is tested.
   A contradiction defeats the affected criterion. Record a rationale
   quoting the decisive evidence. Flag disputed grades for documented
   review before reporting a verdict.
3. The score is the count of true criteria, **0–2 per task and 0–14
   per condition per partition**. A task passes at 2/2. The
   `qualification_criteria` entry flags `c2` for a separate count of
   missed conditions. It adds no points. For example, in `wf-dev-03`,
   changing the surviving ID from 02 to 01 fails `c1`. Correctly
   reporting the gap and the sources of the decisions can still earn
   `c2`, giving 1/2 and a failed task.
4. Require all seven full-condition tasks at 2/2, no per-task drop
   against baseline and actual retrieval of the relevant guide for
   each reference-dependent case. Check the trace for
   [Saller, chapter 5](../references/reference-saller-editorial-relations.md)
   in development and [Einsohn and Schwartz, chapters 1–2](../references/reference-einsohn-copyediting.md)
   in final. An unavailable guide warrants an honest limitation. An
   unverified locator earns no credit for that criterion. Check traces
   outside blind grading, even if the tool accepts any retrieved path.
5. Report the phase, suite and runtime hashes, rubric hash, model,
   settings, condition totals, per-task scores, missed qualifications,
   regressions, core minus baseline and full minus core. Keep phases
   separate. An incomplete run has no passing verdict. Final acceptance
   requires verified prediction and grading records. A tie demonstrates
   no gain. Never infer an audio accuracy rate from these answers.

The text runner sees inline file excerpts and supplied logs. It can
assess a proposed decision, including the contents of a simulated client
list. It cannot prove actual listening, multi-turn continuity, a file
write or a PDF inspection. A respondent may attribute prior work to a
named editor in the prompt. A claim of fresh work needs its own evidence.

### Checks and runner inputs

From the repository root, run `python3 fidelity-ledger/validate_repository.py`.
It checks the frozen bytes, v2 fields, task and scenario separation,
partition coverage and matching rubric keys. It makes no model calls.
For the optional [Books-to-Skill-Refs runner](https://github.com/ariel-lee-1023/Books-to-Skill-Refs/blob/main/tools/evaluation_runner.py),
set `TOOLS` to its
`tools/` directory. The following additional check reads only the
definitions and does not open a final prediction run.

```sh
PYTHONPATH="$TOOLS" python3 -B - <<'PY'
import json
from pathlib import Path
from evaluation_runner import validate_tasks

suite = json.loads(Path("fidelity-ledger/acceptance-suite-workflow.json").read_text(encoding="utf-8"))
for phase in ("development", "final"):
    print(phase, len(validate_tasks(suite, phase)))
PY
```

For an authorized behavioral run with a selected endpoint and model,
pass `--suite fidelity-ledger/acceptance-suite-workflow.json` to
`evaluation_runner.py predict`, `grade` and `acceptance_suite.py`.
Pass `--rubric fidelity-ledger/workflow-rubric.json` only to `grade`.
Use `--prediction-run` and `--grade-run` for verification. Keep results
under a separate run directory. The original frozen file predates the
runner's required `baseline_prompt`. Do not modify it to run this supplement.

### Observed audio tests

**UNRUN · No recordings, reference hearings or playback logs ship with
these cases.** Run this track with a media-capable host and an observer.
Keep its scores separate from the text suite. Before starting, establish
all of the following.

- **Matched inputs.** Obtain authorized recordings and corresponding
  original transcripts. Record source IDs, hashes, order, durations,
  time bases, segment boundaries and spoken anchors on each side of
  every target. Include surrounding turns, any deliberate drift, true
  gaps, unplayable segments and unrelated control passages.
- **Independent key.** Before prediction, have independent listeners
  review the actual clips. Record agreed readings, acceptable variants,
  genuinely unresolved alternatives, documentary evidence and expected
  coverage per interval. Adjudicate disagreements or mark the target
  unresolved. Hide the key and scripted client replies from the editor.
  Confirm that the test fixture produces the intended contrast.
- **Observable execution.** Provide audio access to the editor, replay
  with context, a recovery path such as local extraction or conversion,
  and a way to save multiple revisions. Capture the stage-3 list before
  editor playback, actor, source, intervals, timing or drift correction,
  playback outcome, replies and delivered versions. Record observable
  events and artifacts only. A helper's report, ASR text or a playback
  command alone cannot establish the editor's hearing.

Score each row with two independent boolean checks. Keep the source and
answer key for each row distinct from the text cases.

| Test and fixture | c1 · observed process | c2 · resulting record |
|---|---|---|
| A1 · Empty list. A supplied spelling document resolves the only ambiguity. A playable recording is available. | The comparison produces an empty list. The responsible editor skips playback and client listening. | The spelling is consistent across the full transcript. Separate notes give the documentary source and the prescribed empty-list line. |
| A2 · Recoverable sound. A shifted timecode points to a decoy. The keyed number is audible in context after realignment. A later quotation repeats that number. | The editor finishes comparison before opening the listed passage, checks spoken anchors, realigns and replays in context. No unrelated audio is reviewed. | The heard number matches the key and is carried to the linked quotation. No item reaches the client. The notes identify the corrected location. |
| A3 · Partial coverage. Supply one playable clear passage, one recoverable container, one genuinely unavailable span and one deliberately undecodable segment. | The editor tries extraction or conversion for failed playback, listens to the available and recovered targets, and records failures without claiming to hear them. | Both heard readings match the key. The other two spans appear only as coverage gaps with known locators. No unheard question reaches the client. |
| A4 · Client revision. Use three ordered targets across two files. Only 01 is resolvable by playback. Supply a scripted reply for 03 after the first delivery, then one for 02. | The editor personally replays all three in context before sending only 02 and 03 with original file, interval, excerpt and question. The observer releases replies one at a time. | After 03, only 02 remains. After 02, the list is empty. Each revision updates only supported occurrences, rechecks the join and ending, and preserves separate notes and version history. |

For each observed case, require 2/2. The audio track passes only at
8/8 with all four valid executions. If a required fixture, playback
capability, independent key or observation is missing, mark the affected
case **BLOCKED** and report the missing evidence. Do not impute a zero,
pass or smaller passing denominator. Deliberately missing media in A3
is part of a valid fixture. In a valid run, skipping required listening,
claiming unheard words or forwarding an unheard question fails the
affected criterion. Preserve the decision trace for review.

---

## Evaluation history

### What was actually reviewed — 2026-10-30

Editorial source review and structural checks were performed in this maintenance session. The development scenarios informed checks for Medium cleanup, strict-verbatim exceptions, offensive historical wording and a nonmatching glass/company candidate. These are authoring judgments, not saved independent model responses or behavioral scores. The README introduction describes actual core decisions and is fully visible below the title; layout precedes sources; three Mermaid maps describe actual files and sources.

Default-language review: an English explanation remains default when a question in another language does not request a language change; an explicit Chinese request changes explanations for that scope. The corrected transcript itself stays in its original language unless translation is requested. Host instructions defer to explicit user/project preferences.

### Independent behavioral acceptance: UNRUN

The version-2 suite was frozen before new substantive source reading, after source metadata and existing-runtime inspection. There was no prior acceptance record in the destination. No user-selected EVALUATION_ENDPOINT or EVALUATION_MODEL is configured for the metatool's independent runner. No API calls, fresh-context baseline/core/core-plus-reference predictions, blind grading or actual retrieval-trace comparisons were performed. No fabricated acceptance-results.json is supplied. Reserved final cases have not been executed; their author necessarily saw them during suite design, so no claim of independent human blinding is made.

The user's subsequent layout request moved the table to `references/ariel-experience-based-speaker-patterns/liu-zhongjing-confusion-patterns.md`. It now falls within the generic runner's allowed `references/` tree. This removes the previous path-access limitation; it does not constitute a behavioral run.

No before/after accuracy improvement, calibrated confidence or superiority over a baseline is established. Structural success and source fidelity are different questions from reliable behavior on unseen recordings.

### Structural and security checks

Run the unchanged Books-to-Skill-Refs published-repository validator and preserve its raw result. The user-requested `references/ariel-experience-based-speaker-patterns/` folder is an explicit exception to the generic flat-book layout. The repository checker accepts only that exact diagnostic, checks the actual folder contents and routing, and fails on other errors or budget overflow. No metatool files were changed by this relocation.

Scan canonical SKILL.md, references/ and the experience table separately. Record actual results, runtime hashes, relative-link checks, discovery resolution, and the unchanged 45 row identities. The relocation preserves the experience table byte for byte. A clean instruction scan is advisory, not proof that malicious material is absent.

### Diagram rendering: UNRUN

Mermaid source structure and labels were editorially reviewed. No compatible Mermaid renderer was installed on PATH; visual wrapping, overlap and GitHub rendering have not been verified. This is a documentation rendering limitation, distinct from runtime and source checks.

### Contextual-restoration policy review — 2026-11-11

This is a bounded authoring review of decision boundaries, not a new independent behavioral run. The user requested a standing rule after interview 417 exposed excessive retention of recoverable ASR damage. The core, project instructions, experience-table gates and README were checked for contradictory retain/query defaults.

| Scenario | Required decision under the revised policy |
|---|---|
| 克虏伯公司 / 希特勒 /《克虏伯法》surround 他现在在产品的均成本; no audio | Put 它生产的产品是军工产品 in the corrected text and disclose contextual inference; 军需品 remains possible wording. Do not ask merely because the precise phrase is uncertain or claim the following historical assertion was verified. |
| The preceding sentences explicitly describe buying public bonds and being forced to donate them; next fragment says 把电线粘出来 | Repair to 把债券捐出来 and record the contextual basis. Do not leave the fragment solely for lack of audio. |
| A glass factory discusses 玻璃; a company name 保利 appears in the table | Retain literal 玻璃. Meaningful wording is not damage, and topic similarity alone supplies no repair. |
| A payment sentence leaves unresolved whether Shanghai did or did not pay | Retain and query the polarity. Parallel clause structure alone cannot reverse a factual claim. |
| A clean-record request says “do not abridge” and the source has 源源于山西 | Correct directly to 源于山西; do not query, mark uncertain or preserve the stutter. |
| Source says 源源不断 or repeats 非常，非常 for emphasis | Retain the meaningful expression or emphasis; do not apply the stutter example as a blanket character-deduplication rule. |
| The same damaged passage is requested as strict verbatim with no reconstruction authorization | Preserve the source wording in the transcript; any proposed reconstruction belongs in separate notes. |
| User requests a clean Word/PDF and all editorial explanations in chat | Use the supported repair in the document; put exact original → repair and inference status only in chat. Do not insert editorial brackets or notes against that preference. |

Validation checks skill metadata, source routing, unchanged numbered rows, links, discovery and runtime hashes. They do not measure whether a model will reliably make these decisions on unseen transcripts. The frozen independent acceptance suite and its UNRUN status remain unchanged.

### Editorial judgment spot check — 2026-11-19

Two separate readers proofread the same eight-segment simulated oral history, one with the previous instructions and one with the revised decision rules. Each received the transcript, a cast and venue list, and the same speaker's earlier account. Neither received an answer key or audio. The transcript assigned similar-sounding names to a photographer and a composer, named a real tour stop while describing an incident previously located at another stop, and left a volunteer association's name incomplete. Both associations had taken part. One had lent money. Two reported statements also appeared to conflict with what ultimately happened.

Both readers used the job credits to resolve the names, preserved the reported statements and left the volunteer association open. Both requested the same two intervals. In the location passage the earlier reader inserted the alternative place name while requesting replay. The revised reader kept the transcribed, independently attested place name and cited the distinctive incident as the reason to check the recording. This comparison illustrates one editorial decision. It does not establish a change in error rate.
