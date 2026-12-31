# The first-run interview

Seven questions, about two minutes. The agent asks all of them in one message the first time, and only
questions 1 and 2 for later courses, because the other five are saved in the learner profile.

## How the agent asks

Open with this, or something close to it in the learner's language:

> Before I build anything, I'd like to know how to make this work for you. There are seven short questions.
> There are no wrong answers, skip any you like, and you can change any of them after you see the first chapter.

Rules for the agent:

- One message, numbered, with lettered options so a short reply like "2b, 3a, 4c" is enough.
- Ask about what the person has done or wants, never about what kind of learner they are.
- Do not score the answers or call them a style or a type.
- Skipped question: use the default, say which one you used, and carry on. Never ask it again.
- Skip anything the request already answered, and say what you took from it.
- After the reply, show the profile back in plain sentences and ask if anything is off. That is the last step
  before the table of contents.

## The questions

### 1. What would you like to be able to do when this is over?

"A real thing you want to build, fix or decide is perfect. A rough idea is fine too."

- Why: the goal picks the chapter project and what the course leaves out.
- Changes: the project, the table of contents, the optional chapters. Goes in the course's learner brief.
- Default: a small project the agent proposes.

### 2. Where are you with this topic today?

- a. It's new to me
- b. I've read about it or followed a tutorial
- c. I've made something small with it
- d. I use it at work and want to go further

"If some parts are stronger than others, say which."

- Why: help that suits a beginner slows down someone who already knows the material.
- Changes: a and b get fully worked examples first; c gets examples with steps left out; d gets the problem first
  and the long walk-through in a closed block. Goes in the learner brief.
- Default: a.

### 3. When you start something new, what sounds most comfortable?

- a. See the whole thing first, then open one part at a time
- b. Try a small real project and have it explained as I go
- c. Start with the basics and build up

- Why: people stick with an order they chose.
- Changes: `order`. The page keeps the same headings. With a, the whole picture gets the most room; with b, the
  project's first runnable step comes first inside each part; with c, each part defines its words before using
  them and the opening picture stays small.
- Default: a.

### 4. When something is not clicking, what do you reach for first?

- a. A drawing or diagram
- b. An example worked from start to finish
- c. A clear written explanation
- d. Poking at it myself to see what happens

- Why: it says what to lead with. Every learner still gets drawings and examples where the idea needs them.
- Changes: `first_help`, the order of picture, example, text and experiment inside each part.
- Default: b.

### 5. How much time do you usually have in one sitting, and is there a date you need this by?

- a. About 20 minutes
- b. About 45 minutes
- c. A couple of hours

- Why: a sitting that does not fit your day does not get done.
- Changes: `session_minutes`, the size of each part, and whether optional chapters are cut to meet a date.
- Default: 45 minutes, no date.

### 6. How would you like to check that something stuck?

- a. Quick questions with hidden answers
- b. Small things to build or fix
- c. Explaining it in my own words and comparing with a good answer

- Why: testing yourself is one of the best supported ways to remember, so every course has checks. You pick
  the kind you will actually do.
- Changes: `checks`, the main question type in each part and in the chapter quiz.
- Default: a.

### 7. Is there anything that makes learning harder for you, or that helps a lot?

"Long blocks of text, small print, colour contrast, dark mode, a second language, losing your place. Share only
what you want to. 'Nothing' is a fine answer."

- Why: these change the page more than any preference does, and nobody should have to fail first to get them.
- Changes: `needs`, `language`, `theme`, and `style` if they ask for a different look.
- Default: nothing, the learner's own language, theme follows the device.
- On the website: `theme`, `language` and a preset's `density` do not reach it yet. It opens in the device's
  theme and keeps its light and dark button.

## Where the answers go

Answers 3 to 7 are saved to `~/.config/course-factory/learner.yaml` (shape:
`learner-profile.example.yaml`). Answers 1 and 2 belong to one course and go in its `README.md` under
`## Learner brief`. Nothing is sent anywhere else. The learner can open, edit or delete the file, and saying
"redo my learning interview" runs all seven again.

The pilot chapter is the real test of these answers. What people say they like and what helps them learn are not
always the same, so after the pilot the agent asks what was hard and updates the profile.

Why seven, and why these: [docs/research.md](../docs/research.md).
