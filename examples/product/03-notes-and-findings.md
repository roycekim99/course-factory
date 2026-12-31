# Chapter 3: Turn what you heard into something your team can use

After this chapter you can take notes that someone else can trust, sort them into themes, and write findings that say how sure you are. It is one sitting of 45 to 60 minutes, and you will use the same steps after your real interview.

## The whole picture

```mermaid
flowchart LR
  A["Capture: what was said and done"] --> B["Debrief: same day"]
  B --> C["Split into single observations"]
  C --> D["Group into themes"]
  D --> E["Write findings with evidence"]
  E --> F["Decide the next action"]
```

*Every finding should trace back to words someone said.*

In words: during the session you capture, straight after you talk it over, then you break notes into single observations, group them, write what each group shows, and choose what to do.

## The project

Produce a one page readout from your role play in chapter 2, or from your real interview. Your team would ask for it before deciding. It is done when each finding has at least one quote or event under it and says how many people it came from, and when it names one next action.

## Guess first

1. Your note reads "Dana hates the current process." Why might a teammate distrust it?

<details><summary>Answer</summary>

It is your conclusion. Nobody can see what Dana said, so nobody can disagree with your reading. "Dana: 'I was ringing round from the bus.'" lets them judge for themselves.

</details>

## Part 1: Write down what happened, and keep your opinions apart

Memory edits fast. By the next morning you remember the vivid moment and your own theory. NN/g warns that teams often report only the memorable bits and let their own bias shape the conclusions.

If you can, do not interview alone. One person talks, the other types. Record only with consent. GOV.UK's advice is to record observations, not interpretations: what people did, said, thought and felt. Capture exact words in quote marks. Mark your own ideas so nobody mistakes them for data.

| Note | Mark |
|---|---|
| "Manager is overwhelmed by swaps." | Bad. A verdict, with no source. |
| "She wants auto-approval." | Bad. She agreed it sounded nice, which is different. |
| 12:40 "Only Sam has keys, so I rang Sam." | Good. Exact words and a time. |
| 14:05 Scrolled back through a group chat to find who agreed to Saturday. | Good. Something she did. |
| 14:05 IDEA (mine): the chat is acting as the swap record? | Good. Useful, and labelled. |

```text
NOTES   Participant: P1   Date: ____   Interviewer: ____   Note taker: ____
Consent given: yes / no     Recording: yes / no
time  | type (QUOTE, DID, FELT, IDEA) | what, one thing per line
------+-------------------------------+---------------------------
      |                               |
```

Use P1, not the name. Keep the list that links P1 to a person somewhere separate and restricted, and name files by date, round and participant number so you can delete one person's data if asked.

If a colleague watches, give them rules: stay out of the participant's eye line, stay silent, write questions on paper for the end, and do not correct the participant. What Dana believes is the data, even when it is wrong.

Right after the session, spend 15 minutes on a debrief. Each of you says what surprised you before you compare notes. Also note one question of yours that fell flat, and fix the guide before the next person.

**Check:** Rewrite "Dana doesn't trust the app" as a note you would accept.

<details><summary>Answer</summary>

Something like: 21:10 QUOTE "I still text them to make sure they've seen it." A good note has her words or her action, and no verdict. If you only have the verdict, mark it IDEA and check the recording.

</details>

## Part 2: Split, group, name

A page of chronological notes is hard to compare. So put one observation on each sticky note, real or digital, with the participant number on it. Then move notes that belong together into clusters. This is affinity diagramming. Name each cluster with a sentence about what is in it.

Here is a made-up wall after one interview and two role plays. Treat the role plays as practice data only.

| Cluster name | Notes in it |
|---|---|
| Who is allowed to cover depends on keys and training | "Only Sam has keys" (P1). "New starters can't close" (P1). |
| The group chat is the record | Scrolled chat to find the agreement (P1). "I screenshot it" (P1). |
| Loose | "Our till is slow" (P1). |

Name the content, so "keys and training limit who can cover", and not "Problems". Move other people's notes freely if you work in a group. Park notes unrelated to your research questions, and keep them. Split a cluster when it holds two ideas.

Researchers who do this more formally call it thematic analysis. You tag pieces of text with short codes, which are labels for what each piece is about, and a theme is something that keeps coming up across people or sources. With one person you have no theme yet, only observations. Say so.

Two habits help. Read everything through once before sorting. Then look for what contradicts your favourite idea, and write it down too.

How long does it take? Sources disagree. GOV.UK suggests 1 hour of analysis for every 2 hours of research. The 18F guide says a safe estimate is about twice as long as the research. For one 45 minute interview that is about 23 minutes by the first rule and 90 minutes by the second. As a new researcher, book 90 and be glad if you finish early.

**Check:** Your team member wants a cluster called "UX issues". What do you tell them?

<details><summary>Answer</summary>

It names a department, so it would swallow anything and says nothing. Ask what the notes share and write that as a sentence. A good answer gives a test: could someone guess the notes from the name?

</details>

## Part 3: Write findings that admit their size

A finding is a short statement of what a group of notes shows. It is different from the notes, and it is different from the thing you want to build.

| Draft | Mark |
|---|---|
| "Users want auto-approval." | Bad. One person, and she was reacting to your idea. |
| "Dana mentioned keys." | Bad. Restates a note without saying what it means. |
| "In one manager's account, approving a swap depended on who had keys and training (1 of 1)." | Good. Claim, size and reason to care. |

Then tie each finding to an action. Actions can be a design idea, a new research question, a prototype change to test, or a task in the backlog.

```text
READOUT (one page)
Decision this feeds:
Who we spoke to: __ people, described without names
Finding 1: ______ (seen in __ of __)
   Evidence: "quote" (P_)
   Against it or unsure:
Finding 2: ______ (seen in __ of __)
What we still do not know:
Next action, owner, date:
```

A filled line for Rotaboard: next action, interview 5 more managers who handled a swap in the last two weeks, asking how they decide who can cover. You do not yet build auto-approval, and you do not drop it. One account says the approval has rules; you need to learn which rules repeat.

Share the page with whoever makes the decision, including the parts they will not like. Remove names, café names and anything else that points to a person. If you use an AI tool to summarise, check it against your notes, since its summaries can contain small errors, and only put participant data in a tool your consent wording and company rules allow.

**Check:** Your boss asks, "So do they want it, yes or no?" Answer in three sentences.

<details><summary>Answer</summary>

"We can't say yet: we have one real account. What we did learn is that who can cover depends on keys and training, so any automatic approval would have to know that. Five more interviews will show whether that holds, and usage data can tell us how often swaps happen." A good answer gives no false yes or no, offers what you learned, and names the next step.

</details>

## The whole again

Trace one sentence through. Dana says "Only Sam has keys, so I rang Sam" and your note taker types it with a time (capture). In the debrief you both say the keys surprised you. It goes on its own note marked P1 (split), joins "New starters can't close" (group), becomes "who can cover depends on keys and training, 1 of 1" (finding), and leads to asking five more managers about that (action).

## Project finish

From a blank page, make your readout: copy nothing from this chapter until you have tried. Then check it against the "done" line. Read one finding to a teammate and ask, "How would you know this is true?" If they cannot find the answer on the page, add the evidence or cut the finding.

## Chapter quiz

1. Explain the difference between an observation and an interpretation, with one of each from your role play.
2. A colleague takes no notes because "we are recording". What do you say?
3. Rewrite this finding: "Managers hate group chats."
4. Your wall has one note saying swaps are easy and four saying they are painful. What do you do with the one?
5. Role play: an engineer says, "One interview? That proves nothing, why bother?" Reply.
6. What do you do, step by step, if a participant asks a week later to have their data deleted?

<details><summary>Answers</summary>

1. An observation is what someone said or did ("I rang Sam"). An interpretation is your reading ("she has no backup plan"). Both are useful when the second is labelled.
2. Recordings take long to replay and can fail. Short typed notes with times let you find the moment and start analysis the same day. They also catch things audio misses, like her scrolling the chat.
3. Start with the evidence: "One manager used screenshots of the chat to prove who had agreed (1 of 1)." "Hate" is a feeling nobody reported.
4. Keep it and look at why it differs: a different café size, a different rule, or a general claim with no event behind it. Deleting it to make the story tidy is the trap.
5. "It proves no rate, you're right. It already showed a rule we had not thought of, which changes what we ask next and what a design would need. We decide nothing big on it alone."
6. Find everything under their participant number, delete recordings, files, notes and database entries, dispose of paper securely, check transcription or other tools that hold copies, and confirm to them that it is done.

</details>
