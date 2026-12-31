---
name: course-builder
description: Build or rebuild a course on any topic, top down, with projects, visuals and quizzes. Use when the user asks to build a course, a curriculum, a learning path, a study site or a course chapter, or to rework an existing course.
---

# Course builder

This is the entry point. It runs the other course skills in order. Do not write a chapter before the table of
contents exists.

## Ask first (once, in one message)

Who is learning, what they already know, what they must be able to do at the end, any deadline, which topics
are optional, and where the course lives. Skip what the request or the learner's notes already answer.

## Steps

1. **Research the topic.** Official documentation and primary sources first. Keep a source list per chapter.
   Collect the questions the learner must be able to answer (interview list, exam, job postings).
2. **Table of contents.** Read `course-toc-design`. Every collected question gets exactly one home chapter.
3. **Pilot.** Build the first chapter of the new order only, with steps 4 to 7, and show it to the learner.
   Change the skills or the order from their answer before writing the rest.
4. **Write the chapter.** Read `course-chapter-writing`.
5. **Visuals.** Read `course-visuals`.
6. **Quizzes.** Read `course-quizzes`.
7. **Wording pass.** Check every page against the wording rules in `course-chapter-writing` and fix each hit.
   Read one section aloud; if a coworker would not say it that way, rewrite it.
8. **Publish.** Run the project's tests if it has any, open the pages and look at them (screenshots help), then
   publish the way the learner's project normally does.

## Done means

- A reader can get through the chapter without opening another tab.
- Every sub chapter has a picture or a stated reason it needs none, and a check with a hidden answer.
- Every collected question is in a chapter (count them and print the count).
- Every claim about a product or a number has a source.

## Where the course lives

If the project already has a page generator, style and tests, use them and do not start another. If it has
none, write one Markdown file per chapter plus a `README.md` with the table of contents. That is enough to
read, share and turn into a site later.
