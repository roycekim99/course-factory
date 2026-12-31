---
name: course-builder
description: Build or rebuild a course on any topic, top down, with projects, visuals and quizzes. Use when the user asks to build a course, a curriculum, a learning path, a study site or a course chapter, or to rework an existing course, or wants to see what this skill does before picking a topic.
---

# Course builder

This is the entry point. It runs the other course skills in order. Do not write a chapter before the table of
contents exists.

## Step 0: no topic yet

The paths below are inside this skill's folder.

If the request names no topic and no course to rework, do not assume they want one built yet. Follow "Step 0" in
`onboarding/questions.md`: say what this does in 3 lines and offer a) I have a topic, b) help me find one,
c) show me a sample course first. Go on once they have a topic.

## First, the learner

1. Read `~/.config/course-factory/learner.yaml`.
2. If it is not there, this is the first run: follow `onboarding/questions.md`, ask the seven questions in one message,
   leaving out what the first message already answered, show the answers back, then save the file in the shape of `onboarding/learner-profile.example.yaml`.
3. If it is there, ask only questions 1 and 2, skipping what the request already answers.
4. Pick the style: `style` in the profile, or with `auto` the file in `styles/presets/` whose `for` line fits
   the topic, or `styles/default.yaml`. Read it and write its name in the learner brief. A learner who wants
   their own look copies a preset, edits it and puts its path in `style`.

Read the profile and the style file on every run, including when you resume a course. What the learner says now
wins over the file; update the file when it changes.

Also find out where the course lives, if the request does not say.

## Steps

1. **Research the topic.** Official documentation and primary sources first. Keep a source list per chapter.
   Collect the questions the learner must be able to answer (interview list, exam, job postings).
2. **Table of contents.** Read `course-toc-design`. Every collected question gets exactly one home chapter.
3. **Pilot.** Build the first chapter of the new order only, with steps 4 to 7, and show it to the learner.
   Ask what was hard to follow, then change the profile, the skills or the order before writing the rest.
4. **Write the chapter.** Read `course-chapter-writing`.
5. **Visuals.** Read `course-visuals`.
6. **Quizzes.** Read `course-quizzes`.
7. **Wording pass.** Check every page against the wording rules in `course-chapter-writing` and fix each hit.
   Read one section aloud; if a coworker would not say it that way, rewrite it.
8. **Check the shape.** For a Markdown course, run this skill's `check-output.sh` on the course folder (`bash <skill folder>/check-output.sh <course folder>`) and fix every line it
   prints.
9. **Build the website.** For a Markdown course, run this skill's `build-site.sh`
   (`sh <skill folder>/build-site.sh <course folder> <course folder>/site`). It writes one page per chapter and
   part, and takes the colours and fonts from the `Style preset:` line in the learner brief. The profile's `theme`
   and `language` and a preset's `density` do not reach the site yet: it opens in the device's theme and keeps
   its light and dark button, so do not tell the learner otherwise. It is plain code, so do not
   write or edit the HTML yourself: change the Markdown and run it again. The learner brief is left off the site,
   and every line under `## Sources` is shown on the overview. A page shows only its own sources: a part page
   shows the links under its `#### Part M: <title>` heading (and any link in its own text), which sits below its chapter's
   `### Chapter N: <title>` heading, and the chapter's opening page shows the links directly under the chapter
   heading. So put each link under the part that uses it, and leave under the chapter heading only what backs
   the chapter as a whole.
10. **Publish.** Run the project's tests if it has any, open the pages and look at them (screenshots help), then
    publish the way the learner's project normally does.

## Done means

- A reader can get through the chapter without opening another tab.
- Every sub chapter has a picture or a stated reason it needs none, and a check with a hidden answer.
- Every collected question is in a chapter (count them and print the count).
- Every claim about a product or a number has a source.

## Where the course lives

If the project already has a page generator, style and tests, use them and do not start another. If it has
none, write Markdown files in the fixed shape in `templates/`: one file per chapter plus a `README.md`, with
those headings. Everyone who uses these skills gets the same shape, and step 9 turns it into the website. The
course is not finished until the site is built.
