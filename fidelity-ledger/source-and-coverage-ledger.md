# Source and coverage ledger — 2026-10-30

## Scope and architecture

Continued distillation into the existing `transcript-proofreader` repository, based on local baseline commit `d703916`. This is a targeted maintenance pass, not three new books or a complete reread. Preserve the destination's canonical root skill, three `references/reference-*.md` files, root experience table, CI, NOTICE and changelog. Keep maintainer records here. New runtime content was built and checked in the designated staging area before integration into the existing final checkout; no second clone or history replacement.

The final checkout already had uncommitted AGENTS.md changes. Preserve these bytes and their local status; new authorship/source guidance is separable. Do not publish unrelated metatool changes.

## Corpus identity and extraction

Three supplied Markdown books were extracted through the metatool's standard-library text pipeline. Their paired PDFs were inventoried and hashed, not read independently. No usable PDF backend was available in the default interpreter; the existing Markdown was sufficient for this bounded expansion. The three original Markdown files total approximately 544,837 tokens by the extractor's script-density estimate. This is a corpus-size estimate, not actual tokens consumed. Extractor page estimates were rejected as printed pagination. The source manifest records file hashes, original line counts and scan labels; no raw books or full extractions are published.

Titles/editions: Einsohn and Schwartz, fourth edition (2019); Saller, supplied first edition (2009); Hill and King, Meckler publication (1991). The 1987/1989 dates near Hill's advisory committee are distinct from the publication copyright page. The printed-pages/scan-label distinction is explicit in each reference.

## Existing framework spine and disposition

| Source | Retained framework or principle | Expansion, qualification or deliberate exclusion |
|---|---|---|
| Einsohn ch.1 | 4 Cs/Cardinal C, four commandments, six tasks, editorial judgment, ILF/ISF, illusory knowledge | Existing synthesis retained; human accuracy figures removed as a misleading capability implication; no claim every inherited detail was re-audited |
| Einsohn ch.1 | Light/Medium/Heavy, FIQ, review stages, triage | Distinguish general publishing levels from narrower transcript levels; preserve complete-pass priority |
| Einsohn ch.2 | Queries, style sheets, author review | Expand actual returned-copy reconciliation, new-text checks, unanswered queries and numbering checks |
| Einsohn ch.3 | Reference tools, language corpora | Add register/genre/period/collocation comparison and sense/composition cautions; omit obsolete database size claims |
| Einsohn chs.4–6 | Punctuation, spelling, capitalization | Existing meaning-changing punctuation example and mechanical consistency retained; full inventories and exercises excluded from this transcript-focused pass |
| Einsohn ch.7 | Numbers and numerals | Add percent/percentage-point/basis-point distinction, bases and ambiguous comparisons; query content rather than repair a claim silently |
| Einsohn ch.8 | Spoken versus written quotations, brackets, minor cleanup | Verify conditional publisher practice and unchanged-meaning limit; paraphrase must be labeled separately |
| Einsohn chs.9–13 | Abbreviations, visual material, documentation, apparatus, markup | Existing acronym/style guidance retained; full production taxonomy, legal guidance and technical tables outside this expansion; no claim of exhaustive coverage |
| Einsohn chs.14–15 | Grammar/usage/diction, audience, EFL/ESL, bias-free language | Preserve scope overview; add deliberate-view versus inadvertent-bias distinction; no automatic sanitization of testimony |
| Saller chs.1–3 | Reader loyalty, Six Habits, carefulness/transparency/flexibility, stet | Preserve existing core; qualify style-versus-grammar shorthand by reader effect and actual record type |
| Saller ch.4 | Difficult-author restraint | Add firmness about consequential errors; source does not demand unconditional surrender |
| Saller ch.5 | Dear Writers | Add untracked replacement-file danger and visible review amendments |
| Saller ch.6 | Automate, delegate, reevaluate | Correct reevaluate to necessity/reader benefit; retain accept-your-fate fallback; describe delegation without authorizing external action |
| Saller ch.7 | Five collision-insurance practices | Labels and folders, trial runs, version control, transparency, backup; omit obsolete interface directions |
| Saller ch.8 | Lists, schedules, logs | Preserve their distinct temporal roles and handoff implications |
| Saller chs.9–10 | Play nicely/work through channels, reliability and overruns | Add bounded coordination and scope judgment; detailed pricing, tax, fee collection and career advice excluded |
| Saller ch.11 | Working to rule, sufficient quality, over-editing costs | Retain stopping judgment and one worked example; no promise of measured performance |
| Saller appendix | Entering the profession | Excluded: not needed to proofread supplied transcripts |
| Hill preface | Retrospective personal accounting, sampling limits, narrator review, signed agreements | Verify 72 interviewees, avoid equating that with number of entries audited; opportunity for review is not universal final authority |
| Hill guide note/abbreviations | Finding-aid limits, estimates in brackets, historical name expansion | Broader bracket policy explicitly identified as adaptation; source bracket provenance retained |
| Hill sampled entries | Identity variants, distinct objects, session fields, access actions | Sampled Margaret Walker Alexander, Kathleen Adams and Sadie Alexander access block; remove unverified claim of 70 identical entries and original chronological order |
| Hill index | Index-to-guide limit | No claim of full transcript index coverage or current permission |

## Attribution and synthesis boundaries

**Ariel Lee** confirmed on 2026-10-30 that the Liu Zhongjing confusion patterns come from Ariel Lee's experience. The table is neither Liu's authored instructions nor his endorsement and is not a fourth book. Retain all 45 numbered pairs for continuity; qualify inherited frequency and review labels because source recordings and per-case evidence are absent. In particular, rows 37, 38, 41 and 43 include semantic expansions or deletion risks and cannot be treated as homophones. Context does not automatically identify 保利 or 河南. Rows mapping a form to itself are spelling reminders.

Modern Mandarin candidate reasoning, chunk registers, strict-verbatim exceptions, speaker-label safeguards, source-bracket provenance and Word/PDF delivery are project adaptations. Some of these were already local user preferences and are now aligned with the core. They are not validated ASR methods taken from the English books.

The English books determine the default explanation language under the construction profile. Original transcript language remains unchanged; explicit user or project language preferences prevail. This revision's conversation with the user remains Chinese.

## Reading, budget and limits

Read bounded source-local slices, clean copies without changing source files, and retain actual ranges and estimated cleaned tokens in reading-ledger.json. Short metadata probes preceded the frozen acceptance suite; substantive source expansion followed it. Some tool outputs were truncated; emitted spans are reported conservatively as upper-bound coverage. No expenditure threshold was approached. Repeated lines and unique line coverage are separate in reading-report.json. PDF image fidelity and inherited claims outside inspected spans remain unverified.

All references stay below their computed planning budgets and hard caps; low length is not a defect to fill with padding. The Hill reference's table may trigger the validator's technical-text heuristic; manually this is a text-heavy finding aid. Its content is also below the stricter text cap. The core is trimmed against its own scaling budget. One worked example per book is retained.

## Subsequent user-requested relocation — 2026-10-30

The user requested a dedicated folder inside `references/`. The experience table moved byte-for-byte from the root to `references/experience-based/liu-zhongjing-confusion-patterns.md`; its Ariel Lee attribution and 45 entries are unchanged. Core/agent links, README maps, release packaging and repository checks now use this canonical path. Earlier root-layout descriptions above record the preceding distillation pass. The generic validator's exact nested-folder diagnostic is accepted only as this explicit user-requested layout exception.

## User-selected collection name — 2026-10-30

The user selected Ariel's `experience-based-speaker-patterns` name. The canonical directory is now `references/ariel-experience-based-speaker-patterns/`, identifying Ariel Lee's experience-based collection for specific speakers. The Liu Zhongjing file is unchanged. Earlier paths above describe the repository's historical layout; active loading links and validation use the new path.

## Interview 417 additions — 2026-11-11

At the user's request, 35 provisional text-only correction observations were appended as entries 46–80. The inherited entries 1–45 remain unchanged. Source identity, segment locators, spelling references, retained readings and pending listening review are recorded in [interview-417-additions.md](interview-417-additions.md). These observations are assistant-proposed additions to Ariel Lee's experience collection, not new material from the editorial books or audio-verified quotations. The user also requested the unresolved passages' contexts for replay; no listening confirmation has yet been supplied.

## Interview 417 user feedback and contextual repairs — 2026-11-11

The user subsequently supplied individual corrections and resolved four targeted wording/location questions. Entries 81–125 record those confirmations; selected earlier entries receive case-specific status updates. A later request authorized contextual repairs of clearly nonsensical sentences; those assistant-proposed readings remain provisional in entries 126–132. [The follow-up ledger](interview-417-user-review.md) separates confirmation, inference, grammar cleanup and outstanding uncertainty. No recording was inspected by the assistant, and no historical claim is treated as independently validated by these edits.

## User-directed contextual-restoration default — 2026-11-11

After the repaired interview was delivered, the user explicitly requested that proactive contextual inference become a standing skill requirement. The core now requires Medium/Heavy proofreading to repair obvious ASR damage when local evidence supports recoverable meaning, rather than mechanically retaining nonsense because audio or exact wording is unavailable. It distinguishes uncertain wording from competing interpretations that change facts, referents, negation or causal relationships. Strict verbatim remains an exception unless reconstruction is authorized.

This is the user's project policy, not a newly discovered rule attributed to the three books. The existing Einsohn FIQ/level guidance and Saller reader-service/query-burden guidance were consulted for compatible boundaries; their source summaries remain unchanged. The core, AGENTS.md, experience-table usage guidance and README were reconciled so a general retain/query clause does not cancel the new default. Entries 1–132 keep their existing rows and evidence states; using a provisional restoration does not make its words audio-verified.

During this update, the user reinforced mandatory removal of unmistakable stutters, specifically 源源于 → 源于, and requested that the skill remain in English. The instructions now distinguish syllable-level stutter cleanup from removal of entire duplicated passages, preserve normal expressions such as 源源不断, and retain the strict-verbatim exception. Instructional prose and headings remain English; Chinese is used for transcript examples and Chinese-output labels.

The pre-existing local AGENTS.md addition about paired Word/PDF delivery is preserved separately from this maintenance change. No interview document is revised in this policy-only update. Structural validation and bounded editorial scenario review are recorded below and in [evaluation.md](evaluation.md); no independent model or audio evaluation is claimed.

## Interview 418 user feedback — 2026-11-19

The user returned 格兰特, 坦慕尼社, 新英格兰 and 王谢门第 for replay items 01–04, plus the full reading 反而跟共产党结成联盟 for 01:05:28–01:05:35. Rows 133–137 of the [experience table](../references/ariel-experience-based-speaker-patterns/liu-zhongjing-confusion-patterns.md) pair these readings with the observed wording under 原文 in the supplied 得到大脑 export. The confirmations establish the user's chosen text for five passages. The assistant checked the written transcript only. Row 137 preserves the turn of phrase and leaves the separate interview 417 decision in row 100 intact.

The follow-up review covered all 677 source segments. Entries 138–239 collect 102 further context-supported corrections. Each row pairs the written ASR with the edited reading and a speaker/time locator. Repeated source forms for the same term can share a row. The January 29, 2024 interview supplies a parallel for 印第安纳波利斯 and urban construction. Interview 159 supplies the 杨洁篪 comparison, and interview 404 supplies the Dukakis nomination example. The two occurrences of 哈吉斯 in different election contexts illustrate why the referent must be resolved locally. The assistant did not independently check the episode audio.

## Interview 419 evidence — 2026-11-30

The first source was the timed transcript of interview 419 exported on November 30. The user later supplied an optimized text and individual corrections. Both written versions derive from the same interview. Agreement between them can help locate a passage, and the optimized text sometimes introduces a different error. The assistant did not hear the recording. The evidence for each entry in the [experience table](../references/ariel-experience-based-speaker-patterns/liu-zhongjing-confusion-patterns.md) refers to the specific passage.

| Entry | Written source | User decision and scope |
|---|---|---|
| 240 | 国民党按照他的选举逻辑 | The user supplied 民进党按照它的选举逻辑. The political party is the subject of the sentence. |
| 241 | 对解放军做审查，不是对白局长做 | The user supplied the entire clause 对解放军做审查，不可能不对白区党做. The double negative carries the comparison with the preceding 镜像. |
| 242 | 大范围新就业啊，干脆分裂 | The user identified the event as 大罢免. Their correction establishes the event name only. The surrounding condition still depends on the transcript and editorial judgment. |
| 243 | 特拉比松达 and, in a later segment, 四大指数 | The user supplied 特拉比松 for the damaged second mention. The first mention keeps its intelligible transcribed form 特拉比松达. The words adjoining the second mention have their own evidence. |
| 244 | 马昊计划 | The optimized text gives 马歇尔计划, which the user explicitly accepted and cited as a reading that the editor could settle directly. |

Rows 245–259 record 15 editorial decisions from the first replay list, including readings retained, inferred or still open. Rows 260–270 add eleven cases from the same episode. For example, an earlier use of 廉颇思赵卒 supports the speaker’s wording in row 249. Row 252 retains the two negations in the description of a 泥足巨人. Row 269 distinguishes the speaker’s attribution to 周处’s family from the corresponding passage in the biography of 丘灵鞠 in the *Book of Southern Qi*. These cases carry their individual evidence and review status.

For row 245, the Central Election Commission records Lien Chan and James Soong as joint nominees for the March 20, 2004 election. Both supplied transcripts give 2024 for the comparison. The editor retained the transcribed year and documented the discrepancy. See the Central Election Commission’s [election chronology](https://web.cec.gov.tw/central/article/19170) and [official record of the eleventh election](https://web.cec.gov.tw/old_upload/0/1000/attach/24/pta_10560_6184587_80856.pdf#page=122).
