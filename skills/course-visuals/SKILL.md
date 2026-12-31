---
name: course-visuals
description: Decide when a lesson needs a visual, pick the right kind and build it so it teaches. Use when adding diagrams, charts, comparison tables, worked examples or annotated code to a course, lesson or explainer.
---

# Course visuals

## Add one only when

The idea has parts that relate in space, order, direction or size, and the reader is new to it. A definition,
a single fact, an opinion or something the reader already knows gets no figure. No decoration.

A learner whose profile says `first_help: diagram` gets the drawing before the text. The rule above for when to
add one stays the same for everyone.

## Pick by what the idea is about

| Idea | Visual |
|---|---|
| Parts and what talks to what | System diagram |
| Who does what, in what order | Sequence diagram |
| Decisions and failure branches | Flow chart |
| States and transitions | State diagram |
| Numbers compared or changing | Chart |
| Options on the same criteria | Comparison table |
| How to do a task | Worked example with named sub-steps |
| What code does | Annotated code |

## Build it

1. One idea per figure. At most 9 boxes and 12 arrows; more means two figures.
2. Labels on the part, 1 to 4 words. No legend the eye has to travel to.
3. Number the steps. One accent colour for the part being discussed. A colour means one thing everywhere.
4. The caption states the point as a sentence: "A retry without a key charges the customer twice".
5. Do not copy body text into the figure.
6. Big system: show the named parts first, then the same figure with the flow added.
7. Animate only when change over time is the lesson, and let the reader step it. A still figure with numbers
   comes first.
8. Every drawing has a text description; works in light and dark, readable at phone width.

## Check

Cover the body text: can you say the point from figure and caption? Cover the figure: is anything lost? If
nothing is lost, delete it. Then render it and look.

## Where the drawing lives

Use the project's own drawing tools if it has them. In plain Markdown, a Mermaid block works for system,
sequence, flow and state diagrams; add the caption and a one-line text description under it.

Evidence: research on when visuals help learning and how to design them.
