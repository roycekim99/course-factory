---
name: course-chapter-writing
description: Write a course chapter or sub chapter top down (big picture, the point, detailed breakdown, project, quiz) in plain human wording. Use when writing or rewriting lesson pages for any course.
---

# Writing a chapter

Read the neighbouring pages and the table of contents first. Use only what earlier chapters taught.

## Chapter page order

1. **What you can do after**, in 2 or 3 sentences. No history, no preamble.
2. **One picture of the whole system**, parts named (`course-visuals`).
3. **The project**: what you build, who would ask for it, and what "done" looks like as a check you can run.
4. **Guess first**: one or two questions the reader tries before reading (`course-quizzes`).
5. **The parts**, one section or sub chapter each.
6. **The whole again**: the same picture, traced once from start to end with the detail filled in.
7. **Quiz** and, in later chapters, a few questions from earlier ones.

In Markdown, use the headings in the course-builder skill's `templates/chapter.md` exactly. The learner profile
(`~/.config/course-factory/learner.yaml`) changes what goes inside: `order` and `first_help` set what leads,
`session_minutes` sets the size of a part, and `needs` and `language` apply to every page.

## Inside each part

1. The point, in the first sentence.
2. Why the reader needs it: what breaks without it.
3. How it works, step by step. Name a new term once, explain it in the next sentence, keep that name.
4. One example from the learner's own world: their work, their tools, their daily life. Mark made-up numbers
   as made up.
5. The code or the artifact, with notes on the lines they explain. Name each group of steps by its purpose.
6. Where it fails and how you would notice.
7. A check with a hidden answer.

Where the learner already does this at work, put the long walk-through in a
closed block they can open, and keep the point, the example and the check in the page. Help that lifts a beginner
slows someone who already knows it (Tetzlaff meta-analysis).

## Project inside the chapter

Each part adds one working piece to the chapter project. First piece fully worked, later pieces with steps left
out, last piece from a blank file with a test that says when it works. The first runnable result comes within
about 20 minutes of starting.

## Wording

- Explain the way the [Pro Git book](https://git-scm.com/book/en/v2) does: start from what the reader knows,
  say how the new idea differs, and follow each claim with a situation from ordinary life.
- Use plain words a person would say to a coworker. Write "is" and "has", not "serves as" or "boasts".
- Cut filler that signals machine writing: "crucial", "delve", "leverage", "robust", "seamless", "it's not X,
  it's Y", groups of three for rhythm, trailing "-ing" clauses, closing summaries and em dashes.
- Call a thing by the same name every time.
- Talk to "you". Full sentences that lead into each other. Lists only for real lists.
- Straight to the point does not mean short: put the point first, then give the whole breakdown.
- Sources: official pages for product facts, listed at the end of the page. In a Markdown
  course, put them in the `README.md` under `## Sources`, below that chapter's `### Chapter N` heading and
  under a `#### Part M` heading for the part that uses them. Each page shows only its own sources.

## Fitting your build

If the course has its own page format, copy the shape of a recent page. In plain Markdown, one file per
chapter, headings for the seven items above, and hidden answers as `<details>` blocks.

Evidence: research on top-down teaching and on course effectiveness, including the Tetzlaff meta-analysis on
help that works for beginners and not for experts.
