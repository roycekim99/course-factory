## Setup answers

This learner is made up for this example.

- Goal: fix the screens in their own web app that people say are hard to read.
- Where they are: c, has built many screens and never studied design.
- How to start: b, a small real project explained along the way.
- When stuck: a, a drawing first.
- Time: a, sittings of 20 to 30 minutes, no date.
- Checking: b, finding and fixing the bug in a bad example.
- Anything that makes it harder: nothing.
- What this changed in the course: every part opens with a drawing, most of them before and after, fits one short sitting and ends by asking you to find a bug, and design words are explained while CSS is assumed.

## Research notes

- Line height advice differs: Butterick suggests 120% to 145%, while MDN and the USWDS ask for at least 1.5 in body text. The course uses 1.5 for app paragraphs and says why.
- Line length ranges differ at the edges (45 to 75, 45 to 90, at most 80), so the course aims at 60 to 70.
- For clamp(), MDN asks for a maximum at least twice the minimum and Smashing Magazine for at most 2.5 times. Both are given, and the pure viewport-unit bug is shown separately because a good ratio does not fix it.
- A grey that passes on white fails on a common light card colour, which made a better lesson than obviously pale text.
- Newer contrast methods that are not part of WCAG 2.2 were left out, as were typeface choice and palette design.
- The colour ratios and the zoom sizes were calculated from the formulas, not read off a tool.

## Pilot review

No real learner read chapter 1. These changes came from rereading it as the made-up beginner.

- Explained relative luminance in one plain sentence before the code, because the formula alone meant nothing without design background.
- Added the table of which things need which ratio, since "4.5 everywhere" was the likely wrong takeaway.
- Added the painted colour for the opacity example so the bug can be checked with the same function.
