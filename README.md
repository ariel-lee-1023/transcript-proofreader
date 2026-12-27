# Transcript Proofreader

I proofread Chinese and English interviews, lectures, meetings and podcasts. I follow a speaker’s answer across interruptions and check doubtful words against the rest of the conversation. You get a readable transcript and separate editing notes. Ask for strict verbatim when the hesitations and false starts themselves matter.

[Workflow](#how-it-works) · [Listening](#when-does-a-passage-need-listening-review) · [Use cases](#use-cases) · [Installation](#installation-and-use) · [Examples](#example-requests) · [Files](#repository-layout) · [Sources](#sources-and-editions) · [Validation](#coverage-and-validation)

## How it works

Imagine an interview with a woman whose family used to run a little shop. On the first page, the interviewer asks, “How long was the shop open?”

“Yeah, we were open for fifty years.”

In a readable transcript, the opening “Yeah” can go if it adds nothing to the answer. On the last page, the interviewer asks, “Do you still have the key?”

“Yeah.”

**Take that one out and you’ve lost her answer.**

### Choosing an edit level

| Level | What changes |
|---|---|
| Light | Correct clear transcription errors and essential punctuation. |
| Medium (default) | Also adjust paragraph breaks and sentence boundaries, and use context to repair obvious speech recognition errors. Document inferred wording in the notes. |
| Heavy | Also tighten wording as agreed and add descriptive headings. |

All three levels remove empty starts and preserve substantive speech in order, including digressions, qualifications and changes of mind. Abridgment requires an explicit request. **Strict verbatim** preserves hesitations, repetitions and false starts and suspends contextual reconstruction. In the shop interview, both instances of “Yeah” would stay.

### Six stages of proofreading

```mermaid
flowchart TD
    accTitle: From the supplied text to the finished transcript
    accDescr: Prepare the draft, investigate disputed readings and compare each turn with the source. Listen to available clips on the checklist. Ask for help only with questions that survive playback. Verify the transcript and notes in every case.
    draft["1 · Prepare the complete draft"] --> research["2 · Investigate disputed readings"]
    research --> compare["3 · Compare every turn<br/>List passages to replay"]
    compare --> ready{"Any listed clips<br/>available?"}
    ready -->|Yes| listen["4 · Replay those passages in context"]
    listen --> open{"Still unclear<br/>after playback?"}
    open -->|Yes| ask["5 · Ask about the remaining clips"]
    ready -->|No| proof["6 · Verify the transcript and notes"]
    open -->|No| proof
    ask --> proof
    proof --> deliver["Return the transcript<br/>and editing notes"]

    classDef lead fill:#f9e7cb,stroke:#a5622a,color:#512b11
    classDef desk fill:#e3efeb,stroke:#42766c,color:#153e37
    classDef revise fill:#f8e6e5,stroke:#a5514d,color:#682d2a
    classDef final fill:#edf0f7,stroke:#64779b,color:#263959
    class deliver lead
    class draft,research,compare desk
    class ready,open,ask revise
    class listen,proof final
```

1. **Prepare the draft.** Read through the final turn. Keep track of speakers, names and open questions across files. A surname spelled out near the end can settle a doubtful reading on the first page.
2. **Investigate disputed readings.** Suppose one transcript says “fifty years” and another says “fifteen years.” An anniversary photograph might help. Was it the fiftieth year of the family business or the fifteenth year at this address? Check the interviewer’s exact question.
3. **Compare every turn.** Check the draft against the supplied text for missing answers, changed negatives and lost qualifications. If both numbers refer to different things, both can stay. If one sentence still admits two readings, record its location and the words on either side.
4. **Listen in context.** Replay the listed passages when audio and playback tools are available. Start early enough to hear the question. Correct the copy where the recording settles a reading and remove that item from the list.
5. **Ask about remaining clips.** Include only questions that remain open after playback. Skip this step if every reading is settled. Report missing or unplayable audio separately.
6. **Verify the result.** Check the full transcript, including joins between files. In the shop interview, the woman still has her last line to herself. Match corrections to the notes and make sure every outstanding question has a location. If a quotation is repeated in a heading or caption, check who said it and whether it still means the same thing.

### What goes in the notes

A clock time spoken aloud belongs in the transcript. A timecode that helps locate a passage belongs in the notes unless you request timed text. The notes distinguish *Contextual inference* from *Uncertain* readings and explain significant changes.

If a speaker says a rate rose from four percent to five percent and calls it a one percent increase, preserve the spoken words. The notes can flag the difference between a percent and a percentage point.

If you request both Word and PDF, the PDF comes from the final Word version. The checks cover the text and page breaks in the exported file. Export and inspection depend on the tools available.

See the [references by stage and scenario](SKILL.md#loading-depth-by-stage-and-scenario) for guidance on copy editing, oral history and queries.

## When does a passage need listening review?

The **Human Listening Checklist** gives you a short list of questions that remain after playback. Each entry keeps its original number so you can reply to one question at a time.

```mermaid
flowchart TD
    accTitle: Which clips need listening review?
    accDescr: Check written sources for questions that sound cannot settle. Record unavailable audio separately. Keep only passages still in doubt after playback on the final checklist.
    item["One open question"] --> sound{"Can sound<br/>settle it?"}
    sound -->|No| source["Check written sources<br/>Record the finding"]
    sound -->|Yes| play{"Clip playable?"}
    play -->|No| gap["Report the gap<br/>in the notes"]
    play -->|Yes| replay["Listen in context"]
    replay --> clear{"Is the reading clear?"}
    clear -->|Yes| close["Update the copy<br/>Close the item"]
    clear -->|No| client["Keep the original ID<br/>Ask a specific question"]

    classDef lead fill:#f9e7cb,stroke:#a5622a,color:#512b11
    classDef desk fill:#e3efeb,stroke:#42766c,color:#153e37
    classDef revise fill:#f8e6e5,stroke:#a5514d,color:#682d2a
    classDef final fill:#edf0f7,stroke:#64779b,color:#263959
    class item,client lead
    class sound,play,replay,clear desk
    class gap revise
    class source,close final
```

An entry for the shop interview might look like this. The times are illustrative.

> **03 · 00:04:12–00:04:19**
>
> “We were open for … years.”
>
> Does she say “fifteen” or “fifty”?

Replying “03 — fifteen years” prompts a check of related passages. If item 04 is still open, it keeps its number. When the last question is settled, the notes say “No items require listening review.”

Two identically pronounced surnames call for written evidence, such as a letterhead in the interview folder. Replaying the clip won’t settle the spelling.

## When two versions disagree

The interviewer’s notes say the shop opened in 1968. The speaker says 1969, then corrects herself to 1968. A later excerpt gives only the final date. A transcript keeps the change of mind. The editing notes can identify which record carries which date. If you ask for a narrator-reviewed version, I use the documented return and preserve the earlier reading separately. A catalogue entry saying that review was offered cannot tell us which words the narrator approved.

If you return changes on an earlier draft, I check your copy against the version you received. I carry the changes into the working text and recheck dependent names and numbers. That protects the later corrections already in the file. When two readings still conflict, you see the exact passage and what would settle it.

## Use cases

- Prepare a readable Chinese or English record of an interview, lecture, meeting or podcast.
- Preserve pauses, repetitions and abandoned starts in a strict verbatim transcript.
- Investigate names, historical allusions, numbers and speaker changes across a long interview.
- Compare a cleaned draft with the original for lost qualifications, changed negatives and missing turns.
- Incorporate a client’s numbered replies and recheck earlier passages.
- Prepare a complete spoken record and a separate publication adaptation when requested.

## Installation and use

```bash
git clone https://github.com/ariel-lee-1023/transcript-proofreader.git
cd transcript-proofreader
```

Open the repository in a host that supports project skill discovery. The entry at `.agents/skills/transcript-proofreader` points to the root. For manual installation, copy `SKILL.md` and the complete `references/` directory into the host’s `transcript-proofreader/` skill directory. A host without symlink support can read the root skill directly. [Skill](SKILL.md) · [References](references/) · [Project instructions](AGENTS.md)

Proofreading requires a host that can read Markdown. Listening, research and document export depend on the available tools and source files. The maintenance checks use Python 3.

**The language of the transcript and the language of the notes can differ.** The transcript stays in the original Chinese or English unless you request a translation. Explanations default to English. Ask for Chinese notes to receive the Chinese headings and editorial labels.

## Example requests

- “Proofread this interview in Chinese. Keep all the substantive content and save the editing notes in a separate file.”
- “Check this excerpt from a Liu Zhongjing interview. List the entries you used from the confusion table and explain the evidence for each decision.”
- “Keep this interview strictly verbatim. Preserve the hesitations and false starts.”
- “Compare this draft with the original. Check who said what and whether any qualifications disappeared.”
- “Here’s the recording. Please listen to the remaining doubtful passages before asking me to check any clips.”
- “For item 03 she says fifteen years. Leave item 04 open.”
- “Prepare a Word copy and a matching PDF. Put the replay times in the notes.”

A request spoken inside an interview stays in the interview. An instruction from the client to change the edit level or revise this repository governs the work.

## Repository layout

```mermaid
flowchart LR
    accTitle: Repository layout and editorial references
    accDescr: The discovery symlink points to the root. The skill consults three editorial references and Ariel Lee’s experience table. Project instructions and maintenance records are separate.
    root["Repository<br/>root"] --> alias[".agents/skills/<br/>transcript-proofreader"]
    alias -.->|Symlink| root
    root --> core["SKILL.md<br/>Six editorial stages"]
    root --> refs["references/"]
    core -->|Loads as needed| refs
    refs --> experience["Liu Zhongjing<br/>Ariel Lee’s experience"]
    refs --> books["Copy editing, queries<br/>and oral history"]
    root --> guidance["AGENTS.md<br/>Project instructions"]
    root --> ledger["fidelity-ledger/<br/>Coverage and validation"]
    root --> license["LICENSE"]

    classDef runtime fill:#e0f2fe,stroke:#0369a1,color:#0c4a6e
    classDef maintenance fill:#f1f5f9,stroke:#64748b,color:#334155
    classDef editorial fill:#ede9fe,stroke:#7c3aed,color:#4c1d95
    class root,core,refs,alias,books runtime
    class guidance,ledger,license maintenance
    class experience editorial
```

| Path | Purpose |
|---|---|
| [SKILL.md](SKILL.md) | Six stages, editing levels, evidence rules, delivery and reference selection |
| [references/](references/) | Three editorial guides and a separate collection of speaker-specific observations |
| [Liu Zhongjing confusion patterns](references/ariel-experience-based-speaker-patterns/liu-zhongjing-confusion-patterns.md) | Candidate readings, pronunciations, source locations and review status |
| [AGENTS.md](AGENTS.md) | Project defaults and the distinction between a client’s request and recorded speech |
| [fidelity-ledger/](fidelity-ledger/) | Source records, coverage, editorial trials and validation reports |
| [CHANGELOG.md](CHANGELOG.md) | Revision history |
| [NOTICE.md](NOTICE.md) and [LICENSE](LICENSE) | Attribution and licensing |
| [Validation workflow](.github/workflows/validate-skill.yml) | Checks for discovery, links, reference routing and release packaging |

The README and the core skill are in English. The three editorial guides draw on English editions. The Chinese examples in the experience table retain the original readings and their individual evidence status.

## Sources and editions

The three editorial guides draw on published works. The speaker-specific table records observations from individual interviews.

| Source and edition | How the reference is used |
|---|---|
| Ariel Lee, observations from proofreading Liu Zhongjing interviews | Generate candidate readings, test them against the passage and identify the entries actually used. [Experience table](references/ariel-experience-based-speaker-patterns/liu-zhongjing-confusion-patterns.md) |
| Amy Einsohn and Marilyn Schwartz, *The Copyeditor’s Handbook: A Guide for Book Publishing and Corporate Communications*, 4th ed., University of California Press, 2019 | Choose the level of intervention, distinguish speech from printed quotations and check names, numbers and returned copy. [Guide](references/reference-einsohn-copyediting.md) |
| Carol Fisher Saller, *The Subversive Copy Editor: Advice from Chicago (or, How to Negotiate Good Relationships with Your Writers, Your Colleagues, and Yourself)*, University of Chicago Press, 2009 | Resolve avoidable queries, protect working versions and handle disagreements and handoffs. [Guide](references/reference-saller-editorial-relations.md) |
| Ruth Edmonds Hill and Patricia Miller King, eds., *Guide to the Transcripts of the Black Women Oral History Project*, Meckler, 1991, copyright Radcliffe College | Preserve interview context and distinguish the recorded exchange from catalogue descriptions, review procedures and access notes. [Guide](references/reference-hill-king-oral-history.md) |

## Coverage and validation

The [edition review](fidelity-ledger/edition-review-2026-12-27/README.md) covers the 15 handbook chapters, the 11 chapters and appendix of *The Subversive Copy Editor*, and all 72 interview entries in the oral history guide. Each decision links to selected passages in the complete Markdown or a check of the printed page. The [earlier manifest](fidelity-ledger/source-manifest.json) and [original coverage ledger](fidelity-ledger/source-and-coverage-ledger.md) describe the earlier extraction.

The interview records distinguish confirmed readings from contextual repairs. [Interview 417 examples](fidelity-ledger/interview-417-additions.md) · [Review states](fidelity-ledger/interview-417-user-review.md)

The [package inventory](fidelity-ledger/published-layout.json) identifies three book references and one separate collection of observations. The [repository checker](fidelity-ledger/validate_repository.py) verifies the discovery link, file paths, attribution and consecutive entry numbers. The [current repository report](fidelity-ledger/repository-validation.json) covers the 270 numbered entries and the hashes of all five working files. The [library report](fidelity-ledger/validation.json) lists the three book sizes and measures the speaker table separately. Entries 240–244 record confirmed readings from interview 419. Entries 245–270 include editorial inferences and open questions. A confirmed name need not settle the surrounding words.

### Acceptance tests

[Four written questions](fidelity-ledger/edition-review-2026-12-27/development/README.md) compare a role prompt, the core and the full library. Only the response with the library located the historical conditions for a specific interview. None of these questions measured listening accuracy.

The [eight frozen cases](fidelity-ledger/acceptance-suite.json) retain their original prompts and scoring criteria. The [six-stage supplement](fidelity-ledger/acceptance-suite-workflow.json) adds seven development cases and seven reserved final cases. They cover missing recordings, identical pronunciations, stable client query numbers, joins between files and preservation of substantive speech.

The [grading key](fidelity-ledger/workflow-rubric.json) gives evidence for each decision. The [evaluation record](fidelity-ledger/evaluation.md#six-stage-workflow-acceptance) explains scoring and the [requirements for recorded audio](fidelity-ledger/evaluation.md#observed-audio-tests). Run `python3 fidelity-ledger/validate_repository.py` to check the frozen file and the supplement’s structure. The reserved final cases and observed listening tests remain **UNRUN**.

## Limits

A transcript alone can support a contextual repair. It cannot establish exactly what the speaker sounded like. Ariel Lee compiled the experience table independently. Liu Zhongjing did not author or endorse it. An entry can suggest a word without establishing what was said on another occasion.

Hill and King document the procedures of one oral history project. Historical catalogue entries cannot establish present permission to publish a recording. The six stages and listening order are conventions of this skill. The books and package checks provide no measured accuracy rate for speech recognition.

## License

The MIT license covers the project’s original instructions and synthesis. The source books and other third-party material retain their respective rights. Copyright (c) 2026 Ariel Lee. [MIT License](LICENSE) · [Attribution notice](NOTICE.md)
