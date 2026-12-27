# Changelog

All notable changes to this project are documented in this file.

The format follows [Keep a Changelog](https://keepachangelog.com/en/1.1.0/),
and this project adheres to [Semantic Versioning](https://semver.org/spec/v2.0.0.html).

## [Unreleased]

### 2026-12-27 — Check the revised references and speaker examples

- Revisited three editorial books against their matching editions. The [edition review](fidelity-ledger/edition-review-2026-12-27/README.md) traces each change to the relevant chapter or catalog entry.
- Verified all 270 entries in the speaker table for numbering and checked the file digests and size estimates for the revised library. The 31 entries from interview 419 distinguish five confirmed readings from 26 editorial decisions.

### 2026-11-30 — Apply interview 419 corrections

- Recorded the confirmed party name, double negative, recall campaign, place name and Marshall Plan in Ariel Lee's speaker-pattern reference. Added guidance on following the subject across clauses, checking the scope of negation, and narrowing requests for audio review.

### 2026-11-19 — Record interview 418 corrections and their sources

- Added entries 133–137 with user-confirmed wording and original segment times. The alliance passage at 01:05:28 records the full phrase containing 反而.
- Added 102 context-supported entries (138–239) covering interview 418. Examples include 印第安纳波利斯 in the city-building comparison and 杨洁篪 in the foreign-language training example.

### 2026-11-11 — Make contextual restoration a proofreading default

- Made proactive repair of recoverable ASR damage explicit in Medium and Heavy; missing audio or uncertain exact wording alone no longer sends routine inference back to the user.
- Separated wording uncertainty from materially different meanings, preserved strict-verbatim and factual-claim boundaries, and clarified clean-text delivery with external editing notes.
- Made removal of unmistakable stuttered syllables explicit, including 源源于 → 源于, while preserving valid repeated-character expressions and deliberate emphasis. Kept skill instructions in English.
- Reconciled the core, project instructions, experience-table guidance and README; documented the user-requested policy separately from the editorial books.

### 2026-11-11 — Reconcile interview 417 user feedback

- Added 45 user-confirmed case readings (81–125), preserved existing candidate rows, and updated the review state of explicitly confirmed earlier observations.
- Recorded four wording/location clarifications, retained counterexamples and routine cleanup confirmations with source segment locators.
- Added seven separate provisional contextual-repair candidates (126–132) after the user authorized restoration of clearly damaged sentences; did not describe those inferred words as audio-verified or user-confirmed.

### 2026-11-11 — Record interview 417 correction candidates

- Appended 35 candidate entries (46–80) with observed and proposed pronunciations, context, nonmatching cases and explicit text-only review status; preserved entries 1–45 unchanged.
- Recorded source locators, spelling references, attribution and pending listening review in the maintenance ledger. Negation changes and phrase reconstructions remain conditional, and unresolved readings are not promoted to confirmed corrections.
- Updated the README and repository checker for consecutive appended entry IDs.

### 2026-10-30 — Name Ariel's speaker-pattern collection

- Renamed `references/experience-based/` to `references/ariel-experience-based-speaker-patterns/` to identify the contributor, experiential basis and speaker-specific scope.
- Updated active loading paths, documentation and validation; the confusion-pattern file is unchanged.


### 2026-10-30 — Make clean oral-record cleanup an explicit default

- Promoted the clean oral-record rule to its own section before edit levels, with Chinese and English filler examples, context-sensitive deletion, preservation of substantive information and rhetorical meaning, and an explicit strict-verbatim override.
- Clarified that “do not abridge” preserves substantive content while permitting declared removal of meaningless fillers, stutters and redundant starts.


### 2026-10-30 — Organize experience-based references

- Moved the unchanged Liu Zhongjing confusion-pattern table into `references/experience-based/` at the user's request.
- Updated core/agent links, README diagrams, validation records and release packaging; retained one canonical copy and Ariel Lee attribution.


### 2026-10-30 — Continued source distillation

- Deepened all three book references with numerical ambiguity, corpus evidence, author-return cleanup, Saller's five file-management practices and her complete dangerous-manuscript sequence.
- Corrected overclaims about narrator authority and interview topic sequence; distinguished a finding aid's explicit rules from sampled conventions and skill adaptations.
- Credited the Liu Zhongjing confusion table to Ariel Lee's experience, preserving all 45 row identities and candidate pairs while qualifying semantic reconstructions and unsupported frequency/confidence claims.
- Reworked the core around evidence, strict-verbatim exceptions, whole-job continuity and traceable delivery; preserved project-specific cleanup, Liu-table reporting and paired Word/PDF requirements.
- Expanded CI to check repository links, discovery and stable experience row IDs; include ledger/discovery in release bundles and enable the existing tag-release job on version tags.
- Added source, coverage, reading and evaluation records under `fidelity-ledger/`; behavioral acceptance remains unrun without a configured independent model runner.
- Updated README introduction, loading maps and source responsibilities; kept the existing root-level companion-file architecture.


### Changed

- **Flattened to the repository root.** `SKILL.md` and `references/` now sit at the
  top level instead of under `skills/transcript-proofreader/`, matching the layout
  used across the other skill repositories: the repository root *is* the skill root,
  so it can be cloned straight into a skills directory. The README's install, zip
  and SDK sections were rewritten to match.
- Moved the three reference files into `references/`, per the Agent Skills
  convention. The routing table in `SKILL.md` and the layout block in `README.md`
  follow the new paths; no file contents changed.

### Fixed

- `validate-skill.yml` sat at the repository root, where GitHub Actions never runs
  it, while `README.md` already documented it at `.github/workflows/`. Moved there.
- The `git clone` command in the README used a `<your-username>` placeholder and
  failed on copy-paste; it and the changelog links now point at the real repository.
- Added the `.gitignore` the layout block already listed.
- The layout block omitted `NOTICE.md`.

### Planned

- Worked before/after examples for each edit level
- Coverage for speaker-diarization errors (turns attributed to the wrong speaker)

## [1.0.0] — 2026-07-23

Initial public release.

### Added

- `SKILL.md` — the transcript-proofreading skill, bilingual (中文 / English)
  - The edited-verbatim warrant and its limit: style a spoken source, do not reword it
  - Six non-negotiables, including commission-over-omission and the guard against illusory knowledge
  - Step 1 — level-setting (Light / Medium / Heavy) with an FIQ fallback for contestable categories
  - Step 2 — three separate registers: Entity Memory, Style-Decisions Register, Silent-Changes List
  - Step 3 — chunking with explicit Entity Memory Update carry-over
  - Step 4 — the fix / query decision, with escalation when a mechanical change could alter meaning
  - Chinese Phonetic Reasoning Protocol — mandatory Pinyin-candidate enumeration before character changes
  - Verification triggers and a stopping rule: retrieval settles orthography, never factual claims
  - Bracket convention for all editor-supplied material, plus session and access metadata handling
  - Triage priority order for long, truncated, or budget-constrained jobs
  - Query craft — narrow, reversible, non-condescending, categories settled once
  - Output templates for both languages, and a closing quality checklist
- `reference-einsohn-copyediting.md` — levels of edit, FIQ, triage, querying, style sheets, quoting spoken sources
- `reference-saller-editorial-relations.md` — style vs. grammar, deference, stet, knowing when to stop
- `reference-hill-king-oral-history.md` — bracket conventions, speaker authority, session metadata, topic ordering
- `README.md`, `LICENSE` (MIT), `.gitignore`, and an optional skill-validation workflow

[Unreleased]: https://github.com/ariel-lee-1023/transcript-proofreader/compare/v1.0.0...HEAD
[1.0.0]: https://github.com/ariel-lee-1023/transcript-proofreader/releases/tag/v1.0.0
