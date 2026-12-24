# Transcript Proofreader

*Ariel’s Publishing House · A letter from the Responsible Editor*

Imagine an interview with a woman whose family used to run a little shop. On the first page, the interviewer asks, “How long was the shop open?”

“Yeah, we were open for fifty years.”

Our copy editor draws a line through “Yeah” and the comma.

On the last page, the interviewer asks, “Do you still have the key?”

“Yeah.”

**Take that one out and we’ve lost her answer.**

I’m the Responsible Editor in our Transcript Department. We prepare Chinese and English interviews, lectures, meetings and podcasts for readers. I’d like to show you what happens to that one little word between the day a transcript arrives and the day we send it back.

[Our house](#our-publishing-house) · [Our staff](#our-staff) · [Workflow](#how-it-works) · [Listening](#when-do-we-ask-the-client-to-listen) · [Use cases](#use-cases) · [Installation](#installation-and-use) · [Examples](#example-requests) · [Files](#repository-layout) · [Sources](#sources-and-editions) · [Validation](#coverage-and-validation)

## Our publishing house

**Ariel Lee, Publisher**, sets the editorial standards for the house. One of them matters a great deal in this department. A client who asks for an unabridged transcript should be able to find every question, digression, reservation and change of mind in its proper place.

**The Responsible Editor.** I take the commission, agree on the kind of record the client needs and read the complete copy before it leaves us. When a passage still needs an ear after the desk has finished its checks, I listen to it myself. I decide which questions, if any, warrant asking the client to put on headphones.

**The Chief Proofreader** is my deputy. I give the Chief the whole interview, even when it comes in several files. Someone who remembers the little shop on page one is in a good position to notice a missing answer on the last page.

```mermaid
flowchart TD
    accTitle: The Transcript Department at Ariel’s Publishing House
    accDescr: The Publisher sets house standards. The Responsible Editor receives the commission and directs proofreading, research and production. The Chief Proofreader oversees copy editing and oral history.
    publisher["Ariel Lee<br/>Publisher"] --> editor["Responsible Editor<br/>Transcript Department"]
    editor --> chief["Chief Proofreader"]
    editor --> support["Research librarian<br/>Independent listener"]
    editor --> final["Queries and production<br/>Saller and the proof desk"]
    chief --> copy["Copy editing<br/>Einsohn and Schwartz"]
    chief --> record["Oral history<br/>Hill and King"]

    classDef lead fill:#f9e7cb,stroke:#a5622a,color:#512b11
    classDef desk fill:#e3efeb,stroke:#42766c,color:#153e37
    classDef team fill:#edf0f7,stroke:#64779b,color:#263959
    class publisher,editor lead
    class chief,copy,record desk
    class support,final team
```

## Our staff

The publishing house describes how this AI proofreading skill divides the work. Our named editorial roles draw on the published work of the authors in [Sources and editions](#sources-and-editions). One editor can carry out the whole commission. We identify independent reviews in the notes only when they took place.

### Copy editing and oral history

- **Amy Einsohn and Marilyn Schwartz, copy editors**, look twice at an apparently simple correction. If a speaker says a rate went from four percent to five percent and calls it a one percent increase, they flag the arithmetic in the notes. The speaker keeps the words on the page.
- **Ruth Edmonds Hill and Patricia Miller King, oral history editors**, keep track of who was in the room, who spoke and what the archive says about the interview. A catalogue may tell us the woman discussed her father. We need the interview itself to know where he enters the story.
- **Carol Fisher Saller, queries editor**, reads the questions we’re about to send out. If the spelling of the family name is on the letterhead tucked into the interview folder, she’d like us to look there first.

### Proofreaders and senior readers

| Commission | Chief Proofreader · Stage 1 | Responsible Editor · Stages 3 and 6 |
|---|---|---|
| Readable interview | Cuts a hesitant start and keeps the short reply that follows the interviewer’s question. | Reads both sides of the exchange. Did we leave the interviewer talking to an empty chair? |
| Strict verbatim record | Keeps false starts, repetitions, hesitations and unfinished sentences. | Checks the smallest sounds represented in the source, especially where somebody interrupts. |
| Lecture in several files | Carries a list of names, terms and open questions from one file to the next. | Reads across the joins. Checks the first mention of a name the lecturer spells out near the end. |

### Research and production

- **Our research librarian** follows an anecdote into earlier talks and brings back the passage and its location. For Liu Zhongjing interviews, Ariel Lee’s collection of recurring recognition errors suggests words worth testing.
- **Our independent listener** can take a difficult clip with the sentences on either side. We leave our preferred answer off the slip so the listener can give us a fresh reading.
- **Our proof desk** keeps the transcript and the editing notes in separate files. When the client orders a Word copy, the desk exports the PDF from that same version and checks the text and page breaks.

## How it works

For a short exchange I may take the Chief Proofreader’s chair myself. The order of work stays the same. We finish the textual checks before I listen, and the client may never need to play a single clip.

```mermaid
flowchart TD
    accTitle: From the client’s commission to the finished transcript
    accDescr: The Chief Proofreader prepares the draft. Research and optional independent review precede the Responsible Editor’s comparison. The editor listens to available listed clips and asks the client only about questions that survive playback. All paths lead to final checks.
    brief["Client’s brief<br/>Responsible Editor"] --> draft["1 · Chief Proofreader<br/>Prepare the complete draft"]
    draft --> research["2 · Investigate readings<br/>Check earlier sources"]
    draft --> second["2 · Independent review<br/>Selected clips if useful"]
    research --> compare["3 · Responsible Editor<br/>Compare the full draft"]
    second --> compare
    compare --> ready{"Listed clips<br/>available?"}
    ready -->|Yes| listen["4 · Responsible Editor<br/>Listen to those clips"]
    listen --> open{"Still unclear<br/>after playback?"}
    open -->|Yes| ask["5 · Client listens<br/>Only the open items"]
    ready -->|No| proof["6 · Responsible Editor<br/>Check the finished copy"]
    open -->|No| proof
    ask --> proof
    proof --> deliver["Return the transcript<br/>and editing notes"]

    classDef lead fill:#f9e7cb,stroke:#a5622a,color:#512b11
    classDef desk fill:#e3efeb,stroke:#42766c,color:#153e37
    classDef revise fill:#f8e6e5,stroke:#a5514d,color:#682d2a
    classDef final fill:#edf0f7,stroke:#64779b,color:#263959
    class brief,deliver lead
    class draft,research,second,compare desk
    class ready,open,ask revise
    class listen,proof final
```

**At the copy desk · Stage 1.** We read the commission first. For a family history, the client might like a readable account. A researcher studying how people begin their answers might want that first “yeah” left in. The Chief marks the brief on the working copy and reads to the end.

**In the library · Stage 2.** Suppose one transcript reads “fifty years” and another reads “fifteen years.” The librarian finds an anniversary photograph. Was that the fiftieth year of the family business or the fifteenth year at this address? We go back to the interviewer’s exact question. If an independent listener is available, the listener can check the disputed phrase here.

**At my desk · Stage 3.** I compare every turn with the supplied text, including the pages that came back without a pencil mark. If the two figures refer to different things, both can stay. If the same sentence still admits two readings, I put the clip on our working list with its location and the words on either side.

**With the recording · Stages 4 and 5.** This is where I put on my headphones. I start a sentence early so I can hear what the interviewer asked. If I can make out the number, I correct the copy and strike the item off the list. I ask the client to listen only when I’ve played the passage and still can’t settle the question.

**At the proof desk · Stage 6.** I read the last page of the interview again. The question about the key is there. The woman still has her line to herself. In the separate notes I check that every surviving question has a location and that every answer the client has supplied has found its way into the copy.

### A word about house style

Our usual edit is **Medium**. We repair clear speech recognition errors, punctuate by sense and remove empty starts. **Light** limits corrections to clear errors and essential punctuation. **Heavy** allows agreed tightening and descriptive headings. **Strict verbatim** preserves disfluencies and suspends contextual reconstruction. We need the client’s permission to abridge substantive speech.

A clock time spoken aloud belongs in the transcript. A timecode that helps someone find the passage belongs in the notes unless the commission calls for timed text. We mark inferred wording as *Contextual inference* and unresolved readings as *Uncertain*.

See [the assignments for each stage](SKILL.md#loading-depth-by-stage-and-scenario) for the editorial references we consult.

## When do we ask the client to listen?

A place on our working list earns a passage a hearing at my desk. A place on the client’s **Human Listening Checklist** means I’ve heard the passage myself and still have a specific question.

```mermaid
flowchart TD
    accTitle: Which clips does the client need to hear?
    accDescr: Documentary questions stay with the desk. Unavailable sound is reported separately. The Responsible Editor hears each available listed clip and sends the client only questions that remain unresolved after listening.
    item["One open question"] --> sound{"Can sound<br/>settle it?"}
    sound -->|No| source["Check written sources<br/>Record the finding"]
    sound -->|Yes| play{"Clip playable?"}
    play -->|No| gap["Report the gap<br/>in the notes"]
    play -->|Yes| editor["I listen in context"]
    editor --> clear{"Can I settle it?"}
    clear -->|Yes| close["Update the copy<br/>Close the item"]
    clear -->|No| client["Ask the client to listen<br/>Keep the original ID"]

    classDef lead fill:#f9e7cb,stroke:#a5622a,color:#512b11
    classDef desk fill:#e3efeb,stroke:#42766c,color:#153e37
    classDef revise fill:#f8e6e5,stroke:#a5514d,color:#682d2a
    classDef final fill:#edf0f7,stroke:#64779b,color:#263959
    class item,client lead
    class sound,play,editor,clear desk
    class gap revise
    class source,close final
```

Here’s what I might send the client in our shop interview. The times are illustrative.

> **03 · 00:04:12–00:04:19**
>
> “We were open for … years.”
>
> Does she say “fifteen” or “fifty”?

The client can reply “03 — fifteen years.” I check every occurrence that depends on that answer. If item 04 is still open, it keeps its number. When the last question is settled, the notes say “No items require listening review.”

A missing recording gets a separate note about what we couldn’t check. A question about two identically pronounced surnames goes back to the librarian. Neither belongs on the client’s listening list.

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

**The language of the transcript and the language of the notes can differ.** We keep the speaker’s Chinese or English unless asked to translate. Explanations default to English. Ask for Chinese notes to receive the Chinese headings and editorial labels.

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

Our staff draw on these works when they edit. The links lead to the principles and examples behind their decisions.

| Source and edition | Editorial responsibility |
|---|---|
| Ariel Lee, observations from proofreading Liu Zhongjing interviews | Generate candidate readings, test them against the passage and identify the entries actually used. [Experience table](references/ariel-experience-based-speaker-patterns/liu-zhongjing-confusion-patterns.md) |
| Amy Einsohn and Marilyn Schwartz, *The Copyeditor’s Handbook: A Guide for Book Publishing and Corporate Communications*, 4th ed., University of California Press, 2019 | Choose the level of intervention, distinguish speech from printed quotations and check names, numbers and returned copy. [Guide](references/reference-einsohn-copyediting.md) |
| Carol Fisher Saller, *The Subversive Copy Editor: Advice from Chicago (or, How to Negotiate Good Relationships with Your Writers, Your Colleagues, and Yourself)*, University of Chicago Press, 2009 | Resolve avoidable queries, protect working versions and handle disagreements and handoffs. [Guide](references/reference-saller-editorial-relations.md) |
| Ruth Edmonds Hill and Patricia Miller King, eds., *Guide to the Transcripts of the Black Women Oral History Project*, Meckler, 1991, copyright Radcliffe College | Preserve interview context and distinguish the recorded exchange from catalogue descriptions, review procedures and access notes. [Guide](references/reference-hill-king-oral-history.md) |

## Coverage and validation

Our editorial guides draw on selected passages from three supplied OCR Markdown texts. The paired PDFs were inventoried. The records distinguish source coverage from estimates of length. [Source manifest](fidelity-ledger/source-manifest.json) · [Source and coverage ledger](fidelity-ledger/source-and-coverage-ledger.md) · [Coverage audit](fidelity-ledger/coverage-audit.md) · [Reading report](fidelity-ledger/reading-report.json)

The interview records distinguish confirmed readings from contextual repairs. [Interview 417 examples](fidelity-ledger/interview-417-additions.md) · [Review states](fidelity-ledger/interview-417-user-review.md)

The repository checker verifies discovery, reference paths, Markdown links, attribution and consecutive entry numbers. It allows a dedicated folder for Ariel Lee’s experience table. [Checker](fidelity-ledger/validate_repository.py) · [Validation records](fidelity-ledger/validation.json) · [Repository checks](fidelity-ledger/repository-validation.json)

### Acceptance tests

The [eight frozen cases](fidelity-ledger/acceptance-suite.json) retain their original prompts and scoring criteria. The [six-stage supplement](fidelity-ledger/acceptance-suite-workflow.json) adds seven development cases and seven reserved final cases. They cover missing recordings, identical pronunciations, stable client query numbers, joins between files and preservation of substantive speech.

The [grading key](fidelity-ledger/workflow-rubric.json) gives evidence for each decision. The [evaluation record](fidelity-ledger/evaluation.md#six-stage-workflow-acceptance) explains scoring and the [separate requirements for recorded audio](fidelity-ledger/evaluation.md#observed-audio-tests). Run `python3 fidelity-ledger/validate_repository.py` to check the frozen file and the supplement's structure. Independent model evaluation and observed listening tests remain **UNRUN**.

## Limits

A transcript alone can support a contextual repair. It cannot establish exactly what the speaker sounded like. Ariel Lee compiled the experience table independently. Liu Zhongjing did not author or endorse it. An entry can suggest a word without establishing what was said on another occasion.

Hill and King document the procedures of one oral history project. Historical catalogue entries cannot establish present permission to publish a recording. The six stages and listening order reflect our editorial practice. The books and package checks provide no measured accuracy rate for speech recognition.

## License

The MIT license covers the project’s original instructions and synthesis. The source books and other third-party material retain their respective rights. Copyright (c) 2026 Ariel Lee. [MIT License](LICENSE) · [Attribution notice](NOTICE.md)
