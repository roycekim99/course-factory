# Chapter 1: Plan your interview and get the right person in the room

After this chapter you can turn a fuzzy "let's talk to users" into a one page plan: the decision it feeds, what you need to learn, who to invite, how to invite them, and what you say about consent. Give it one sitting of 45 to 60 minutes, and send your invitation the same day.

## The whole picture

```mermaid
flowchart LR
  A["1. Decision"] --> B["2. Research questions"]
  B --> C["3. Screener and invite"]
  C --> D["4. Guide, consent, pilot"]
  D --> E["5. Interview (chapter 2)"]
  E --> F["6. Notes and findings (chapter 3)"]
```

*Each step depends on the one before, so a vague decision gives you a vague interview.*

In words: decision, then questions, then the right people, then a tested script, the interview and the findings.

## The project

This course follows one made-up scenario. You are a product manager on Rotaboard, an invented app that small cafés use to publish the rota, which is the weekly staff schedule. Your team wants to decide whether to build automatic approval of shift swaps next quarter. Your first interview is next week with Dana, an invented café manager.

You will build a one page interview plan for your own product. It is done when a teammate can read it and tell you, without asking you anything, what decision it serves, who counts as a good participant, and what you will say before you start.

## Guess first

1. Your boss says, "Ask them if they would use auto-approval." What is wrong with planning the interview around that sentence?

<details><summary>Answer</summary>

It asks people to predict their own future, which they do badly. Interviews collect what people report, and reports about what they might do are the weakest kind. You will get a polite "sure" and learn nothing about how swaps go wrong today. Part 1 turns that sentence into something you can learn.

</details>

## Part 1: Start from the decision, then write what you need to learn

Without a decision, you cannot tell which answers are worth following up, and the hour drifts. Start by writing one sentence: "We will decide ___ by ___." For Rotaboard that is "We will decide whether to build automatic swap approval by the end of the month."

Then write two or three research questions. A research question is what you want to know. An interview question is what you say out loud to find it out. They are different sentences, and mixing them up is the usual beginner mistake. The team at 18F, a US government digital group whose guides are now archived, advised goals with exact verbs such as describe, identify or evaluate, and advised against "understand" and "explore", because you can never say when those are finished.

Here is the Rotaboard plan marked up.

| Draft | Mark | Why |
|---|---|---|
| "Understand how managers feel about swaps." | Bad | No way to tell when you are done. |
| "Will managers use auto-approval?" | Bad | Asks for a prediction and assumes your solution. |
| "Describe what a manager does from the moment a swap is requested until the shift is covered." | Good | You can fill it in from one real story. |
| "Identify the cases where a manager refuses a swap, and why." | Good | Tells you which rules an automatic approval would have to follow. |

Here is the bridge to chapter 2. The research question "identify when a manager refuses a swap" becomes, out loud, "Tell me about the last swap you turned down."

Interviews are good at how people think about a problem and what happened in particular incidents. They are poor at telling you what people will do or buy, and they cannot settle which button or menu is better. For behaviour, look at usage data or watch someone use the product.

```text
PLAN, PART A
Decision: We will decide ______ by ______.
Research questions (2 or 3, start with describe or identify):
  1.
  2.
What an interview cannot tell us, and where we get it instead:
```

**Check:** Rewrite this research question so it passes: "Would managers like a swap calendar?"

<details><summary>Answer</summary>

One good rewrite: "Identify how managers currently keep track of who swapped with whom, and where that record goes wrong." A good answer covers what people do now, names no feature, and can be answered with things that already happened. The tempting fix, "Understand whether managers need a calendar", still has your solution inside it.

</details>

## Part 2: Invite someone who has lived it

A perfect guide with the wrong person gives you confident nonsense. 18F put it this way: the right people with imperfect methods beat the wrong people.

The right person is defined by what they have done. Write the behaviour, then a screener: a few questions you send before booking, to check that someone fits. Ask about the past, avoid yes or no questions because people can guess the answer you want, and do not reveal what you are building.

| Screener question | Mark | Why |
|---|---|---|
| "Do you manage shift swaps? Yes or no." | Bad | "Yes" is obviously the ticket in. |
| "Would you use an app for swaps?" | Bad | A guess about the future. |
| "Which of these did you do in the last two weeks? Wrote a rota, ordered stock, approved a swap, trained someone, none." | Good | Past behaviour, and the wanted answer is hidden. |
| "Tell me in a sentence or two how your last schedule change happened." | Good | Shows that they have a story and are willing to tell it. |

How many people? GOV.UK's service manual says a round usually has 4 to 8. Nielsen Norman Group (NN/g), a user experience research firm, suggests starting with 5 or 6 and analysing as you go, and warns that 5 is often too few for exploratory work. A 2020 study of three interview datasets found that about 6 interviews plus 2 more to confirm could be enough on two of them, while the more varied one needed more. So your one interview next week is a start. Do not let anyone put "users want X" on a slide from it.

Now invite. Rob Fitzpatrick's book The Mom Test (read here through a reader's summary) says a request for "a quick chat" sounds like a waste of time, and suggests five parts: the problem you care about, where you are, what you do not know, why this person, and a clear ask.

```text
Subject: How do shift swaps work at your café?

Hi Dana,
We are trying to make last minute shift changes less painful for small cafés.   (problem)
We are early and have not decided what to build.                                (where we are)
I do not know what really happens between "can you cover me?" and a covered shift. (what I don't know)
You have run a rota for a team, so you have seen it go both ways.               (why you)
Could I ask you about it for 45 minutes next week? Tuesday or Thursday?         (ask)
We can offer a [voucher amount] voucher, given at the start.
```

Delete the notes in brackets on the right before sending. Incentives are normal, and GOV.UK recommends handing them over at the start of the session, so the person does not feel they have to earn it by pleasing you. Start recruiting at least a week ahead, which for you means today. Participants who use assistive technology can take up to a month to find.

This fails when you only invite happy customers because they are easy to reach. Ask for one who complained or stopped using the product.

**Check:** A colleague offers their cousin, who worked in a café eight years ago. Explain to your colleague why you say no, or when you would say yes.

<details><summary>Answer</summary>

Say no for your main sample: the stories are old, memory of distant events is unreliable, and the cousin may never have approved a swap. They could be fine for a pilot, where you are testing your wording and nothing they say goes into findings. A good answer names recall and fit, and keeps the pilot option open.

</details>

## Part 3: Prepare what you will say, ask consent, rehearse

The guide is your script and question list. It keeps you on track and it keeps session 1 comparable with session 5. For a 45 minute interview, this split works, adapted from 18F's checklist:

| Minutes | Block |
|---|---|
| 0 to 5 | Introduction and consent |
| 5 to 12 | Warm-up: their job and their week |
| 12 to 40 | Stories about your research questions |
| 40 to 45 | Anything missed, thanks, next steps |

Consent means the person understands what they are agreeing to, and you keep a record of it. GOV.UK lists what they need to know: who you are and why, what you collect, whether anyone watches or records, how it is used and shared, how long you keep it, and that they can stop at any time. Send it in writing before the day, then say it again out loud.

```text
CONSENT, READ ALOUD
I'm [name] from [company]. We're learning how shift changes work, to help us decide what to build.
This takes about 45 minutes. [Colleague] is here to take notes.
May I record the audio? Only [who] will hear it. We delete it by [date].
In anything we share, we remove your name and your café's name.
You can skip a question or stop at any time, and you can ask us to delete your data later.
You can complain to [person or team] about how we handle it.
Are you happy to go ahead?
```

Ask your legal or data protection person to check this wording, because rules differ by place. GOV.UK treats all research data as personal data and suggests keeping it no longer than 2 to 3 years, less if you can.

Then pilot: run the whole guide on a colleague at least a day before. You will find questions that confuse, an order that jumps around, and a section that runs long.

**Check:** Halfway through, Dana says, "Actually, can you not use any of this?" What do you say next?

<details><summary>Answer</summary>

"Of course. I'll stop the recording now and we'll delete what we have." Then do it, notes included, and thank Dana. A good answer stops at once, asks for no reason, and does not try to keep "just the anonymous parts".

</details>

## The whole again

Trace the diagram with Rotaboard. The decision (1) is auto-approval by month end. The questions (2) are how a swap goes today and when managers refuse. The screener (3) finds Dana, who approved a swap last week. Dana gets the consent note after a colleague has played her part in a pilot (4). The interview and findings (5 and 6) are the next two chapters.

## Project finish

Without looking up, write your one page plan: decision, two research questions, behaviour you recruit for, two screener questions, the invitation, the consent script and the 45 minute split. Then hand it to a teammate and ask them the three things from "done": what decision, who fits, what you say first. Rewrite whatever they get wrong. Send the invitation today.

## Chapter quiz

1. Your team asks for "an interview to see if people want dark mode". What do you tell them, in three sentences?
2. How is a research question different from an interview question? Give one of each for your own product.
3. Rewrite this screener question: "Are you frustrated by shift swaps?"
4. Your manager asks, "How many interviews until we know?" What do you say?
5. What must a participant be told before you start? Explain it as if to a new teammate.
6. Role play: a candidate replies to your invitation, "What's the product? I want to prepare." What do you write back?

<details><summary>Answers</summary>

1. An interview cannot reliably tell us what people will use, and asking about a colour choice tends to make people invent an opinion. We could test a working version or look at how people already set their devices. Interviews could help if the real question is when and where people struggle to read the screen.
2. A research question is what you want to know ("Identify when managers refuse a swap"). An interview question is what you say ("Tell me about the last swap you turned down"). The wrong turn is reading the research question aloud.
3. "Tell me how the last change to your schedule happened." The original is yes or no, and it tells people that frustration gets them in.
4. Give a range: start with 5 or 6 in one group of similar people, review after each, and stop when new sessions add little. A varied group needs more. Promising one exact number is the trap.
5. Who and why, what is collected, recording and observers, use and sharing, how long it is kept, that it is voluntary and can be withdrawn, and how to complain.
6. Something like: "No need to prepare. I want to hear how things really go for you, including the messy parts." Do not describe the feature, or the whole hour turns into feedback on it.

</details>
