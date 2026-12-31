# Readable screens for web developers

## Learner brief

- Who is learning: a working web developer who builds app screens and never studied design.
- What they know: HTML, CSS and browser DevTools. No design vocabulary.
- At the end they can: find why text on a screen is hard to read and fix it in CSS, with a number or a test to show it.
- Deadline and optional topics: none. Choosing typefaces and brand colour palettes are left out.
- Style preset: design

## Table of contents

| No. | Chapter | What you build | Hours | Needs | Why here |
|---|---|---|---|---|---|
| 1 | [Find and fix text that is too faint](01-faint-text.md) | A checked invoice card | 1.5 | none | Quickest win: change a colour and measure it |
| 2 | [Let people make your text bigger](02-zoom.md) | An invoice page that survives zoom | 1.5 | 1 | Size decides how wide and tall text gets |
| 3 | [Set lines people can follow](03-lines-and-spacing.md) | A readable help page | 1.5 | 1, 2 | Width and spacing build on flexible sizes |

Each part is one sitting of 20 to 30 minutes. The pilot chapter is chapter 1.

## Questions and their home chapter

| No. | Question | Home |
|---|---|---|
| 1 | How is a contrast ratio worked out? | 1 |
| 2 | What ratio does my text need? | 1 |
| 3 | Why does a colour that passed now fail? | 1 |
| 4 | Do borders, icons and focus rings have a minimum? | 1 |
| 5 | Should font sizes be in px or rem? | 2 |
| 6 | How do I write a fluid heading that still zooms? | 2 |
| 7 | What should a page do at 400% zoom? | 2 |
| 8 | Can I stop users from zooming? | 2 |
| 9 | How wide should a paragraph be? | 3 |
| 10 | What line height should I use, and in what unit? | 3 |
| 11 | Why not justify text? | 3 |
| 12 | What happens when a reader changes text spacing? | 3 |

12 questions, 12 with a home.

## Sources

### Chapter 1

#### Part 1: Contrast is one number you can compute

- [W3C: Understanding contrast minimum](https://www.w3.org/WAI/WCAG22/Understanding/contrast-minimum.html): 4.5 and 3 thresholds, large text sizes, exemptions, no rounding.
- [W3C: Technique G18](https://www.w3.org/WAI/WCAG22/Techniques/general/G18): the luminance and ratio formula.
- [Chrome DevTools: contrast](https://developer.chrome.com/docs/devtools/accessibility/contrast): the colour picker and Lighthouse steps.
- [MDN: Colour contrast](https://developer.mozilla.org/en-US/docs/Web/Accessibility/Guides/Understanding_WCAG/Perceivable/Color_contrast): AA and AAA table.

#### Part 2: Find the pairs that fail in your own app

- [WebAIM: Contrast and color accessibility](https://webaim.org/articles/contrast/): opacity, images behind text, links without underlines.
- [Chrome DevTools: contrast](https://developer.chrome.com/docs/devtools/accessibility/contrast): the colour picker and Lighthouse steps.

#### Part 3: Borders, focus rings and big text have their own bar

- [W3C: Understanding contrast minimum](https://www.w3.org/WAI/WCAG22/Understanding/contrast-minimum.html): 4.5 and 3 thresholds, large text sizes, exemptions, no rounding.
- [WebAIM: Contrast and color accessibility](https://webaim.org/articles/contrast/): opacity, images behind text, links without underlines.
- [W3C: Understanding non-text contrast](https://www.w3.org/WAI/WCAG22/Understanding/non-text-contrast.html): 3 to 1 for borders, focus indicators and graphics.

### Chapter 2

#### Part 1: Set font sizes in rem

- [MDN: font-size](https://developer.mozilla.org/en-US/docs/Web/CSS/font-size): px against rem and em, em stacking.
- [US Web Design System: typography](https://designsystem.digital.gov/components/typography/): 16px body text, line length, line height.

#### Part 2: Make fluid headings that still zoom

- [MDN: clamp()](https://developer.mozilla.org/en-US/docs/Web/CSS/clamp): syntax and the advice that the maximum be at least twice the minimum.
- [Smashing Magazine: accessibility and fluid type](https://www.smashingmagazine.com/2023/11/addressing-accessibility-concerns-fluid-type/): the maximum at most 2.5 times the minimum.
- [W3C: Understanding resize text](https://www.w3.org/WAI/WCAG22/Understanding/resize-text.html): 200% and the viewport unit failure.
- [web.dev: Learn design, typography](https://web.dev/learn/design/typography): clamp, no vw alone, 45 to 75 characters.

#### Part 3: Zoom must not break the page

- [W3C: Understanding reflow](https://www.w3.org/WAI/WCAG22/Understanding/reflow.html): 320 CSS pixels, 400% zoom, exceptions.
- [MDN: viewport meta](https://developer.mozilla.org/en-US/docs/Web/HTML/Reference/Elements/meta/name/viewport): why not to block zoom, iOS behaviour.

### Chapter 3

#### Part 1: Cap the line length

- [W3C: Understanding visual presentation](https://www.w3.org/WAI/WCAG22/Understanding/visual-presentation.html): 80 characters, spacing, justification.
- [MDN: length units](https://developer.mozilla.org/en-US/docs/Web/CSS/length): what ch, em and rem measure.
- [Practical Typography: line length](https://practicaltypography.com/line-length.html): 45 to 90 characters.
- [web.dev: Learn accessibility, typography](https://web.dev/learn/accessibility/typography): narrow columns, caps, italics, justification.
- [US Web Design System: typography](https://designsystem.digital.gov/components/typography/): measure of 45 to 90, near 66.

#### Part 2: Give lines and paragraphs room

- [W3C: Understanding visual presentation](https://www.w3.org/WAI/WCAG22/Understanding/visual-presentation.html): 80 characters, spacing, justification.
- [MDN: line-height](https://developer.mozilla.org/en-US/docs/Web/CSS/line-height): unitless values, 1.5, the default of about 1.2.
- [Practical Typography: line spacing](https://practicaltypography.com/line-spacing.html): 120% to 145%.
- [W3C: Technique C21](https://www.w3.org/WAI/WCAG22/Techniques/css/C21): line-height 1.5 on the body.
- [web.dev: Learn accessibility, typography](https://web.dev/learn/accessibility/typography): narrow columns, caps, italics, justification.
- [US Web Design System: typography](https://designsystem.digital.gov/components/typography/): measure of 45 to 90, near 66.

#### Part 3: Test that readers can add their own spacing

- [W3C: Understanding text spacing](https://www.w3.org/WAI/WCAG22/Understanding/text-spacing.html): the four override values and clipping failures.
