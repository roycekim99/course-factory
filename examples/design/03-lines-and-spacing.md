# Chapter 3: Set lines people can follow

After this chapter you can give any block of text a comfortable width, line spacing and paragraph gap with a few lines of CSS. You can also run a test that shows which of your boxes break when a reader adds spacing of their own.

## The whole picture

<svg viewBox="0 0 360 230" width="100%" role="img" aria-label="Before, a wide block of tight lines. After, a narrower column with more space between lines and between paragraphs.">
<text x="0" y="12" font-size="12" fill="currentColor">Before: full width, line-height 1.1</text>
<rect x="0" y="18" width="360" height="62" fill="#ffffff" stroke="#6b7280"/>
<text x="8" y="36" font-size="11" fill="#111827" textLength="344">Refunds are returned to the card you paid with. It can take some days to show up on your</text>
<text x="8" y="48" font-size="11" fill="#111827" textLength="344">statement, and the bank decides the timing. If you paid by transfer, send us the account</text>
<text x="8" y="60" font-size="11" fill="#111827" textLength="344">details and we will send it back there. Keep your invoice number close when you write in</text>
<text x="8" y="72" font-size="11" fill="#111827">so we can find the payment.</text>
<text x="0" y="104" font-size="12" fill="currentColor">After: narrow column, line-height 1.5</text>
<rect x="0" y="110" width="250" height="118" fill="#ffffff" stroke="#6b7280"/>
<text x="10" y="130" font-size="11" fill="#111827">Refunds are returned to the card you</text>
<text x="10" y="147" font-size="11" fill="#111827">paid with. It can take some days to</text>
<text x="10" y="164" font-size="11" fill="#111827">show up on your statement.</text>
<text x="10" y="197" font-size="11" fill="#111827">If you paid by transfer, send us the</text>
<text x="10" y="214" font-size="11" fill="#111827">account details.</text>
</svg>

Shorter lines with room between them are easier to move through.

In words: the top block is one dense slab the width of the screen. The bottom one is a column with open lines and a gap between two ideas.

## The project

You style a refund help page. A product owner would ask for this when people email questions the page already answers. It is done when lines hold roughly 45 to 80 characters on desktop, line height is at least 1.5, and no text is cut off under the spacing test in Part 3.

Save this as `help.html`:

```html
<!doctype html>
<meta name="viewport" content="width=device-width">
<style>
  body { font: 1rem/1.1 sans-serif; text-align: justify; }
  p { margin: 0; }
  .tip { height: 3rem; overflow: hidden; border: 1px solid #6b7280; }
</style>
<h1>Refunds</h1>
<p>Refunds go back to the card you paid with. It can take some days to show on your statement, and your bank decides the timing.</p>
<p>If you paid by bank transfer, send us the account details and we will return the money there.</p>
<div class="tip">Keep your invoice number close when you write to us so we can find the payment quickly.</div>
```

## Guess first

1. On a wide monitor your paragraph runs edge to edge. What goes wrong for the reader?

<details><summary>Answer</summary>

At the end of a long line the eye has to travel far back and can land on the wrong line. WCAG's notes say long lines make some people lose their place.

</details>

2. Is the browser's default line height enough for paragraphs?

<details><summary>Answer</summary>

Not by the accessibility guidance. The default, `normal`, is about 1.2 in desktop browsers, and MDN advises at least 1.5 for body paragraphs.

</details>

## Part 1: Cap the line length

<svg viewBox="0 0 360 120" width="100%" role="img" aria-label="Three bars showing line length. About 30 characters is too short, about 66 is comfortable, about 130 is too long.">
<rect x="0" y="8" width="83" height="18" fill="#9ca3af"/>
<text x="92" y="22" font-size="12" fill="currentColor">30: constant jumping</text>
<rect x="0" y="48" width="183" height="18" fill="#15803d"/>
<text x="192" y="62" font-size="12" fill="currentColor">66: comfortable</text>
<rect x="0" y="88" width="360" height="18" fill="#9ca3af"/>
<text x="8" y="101" font-size="12" fill="#111827">130: easy to lose your place</text>
</svg>

Count characters, because pixels tell you nothing once the font changes.

In words: a middle-length bar is the target, with a short one and a very long one on each side.

Line length is the number of characters on a line, spaces included. Sources agree on the range and differ a little on the edges:

| Source | Says |
|---|---|
| US Web Design System | most lines 45 to 90, aim near 66 for long text |
| Matthew Butterick, Practical Typography | 45 to 90 |
| web.dev, citing Bringhurst | 45 to 75, 66 ideal |
| WCAG 1.4.8 (AAA) | a way to get no more than 80 |

Aiming for 60 to 70 sits inside all four. CSS has a unit that helps: `ch` is the width of the `0` character in the current font.

```css
.prose { max-width: 65ch; margin-inline: auto; padding-inline: 1rem; }
```

`65ch` is not a promise of 65 characters. Letters differ in width from `0`, so count one real line in the browser: select it, copy it and run `'paste the line here'.length` in the console. Lower the number if you get more than 80.

Use `max-width`, so a phone can still make the column narrower. Put the cap on the text column and leave tables and toolbars free to be wide.

**Check:** Find the bug: `.prose { width: 700px; }`

<details><summary>Answer</summary>

A fixed width overflows any screen narrower than 700px, and the character count changes when the font does. Use `max-width: 65ch`.

</details>

## Part 2: Give lines and paragraphs room

<svg viewBox="0 0 360 150" width="100%" role="img" aria-label="The same three lines at line-height 1.1 and at 1.5. The second has clearly more space between lines.">
<text x="0" y="12" font-size="12" fill="currentColor">line-height 1.1</text>
<text x="190" y="12" font-size="12" fill="currentColor">line-height 1.5</text>
<rect x="0" y="20" width="170" height="100" fill="#ffffff"/>
<rect x="190" y="20" width="170" height="100" fill="#ffffff"/>
<text x="8" y="42" font-size="14" fill="#111827">Your bank decides</text>
<text x="8" y="57" font-size="14" fill="#111827">when the money</text>
<text x="8" y="73" font-size="14" fill="#111827">shows up again.</text>
<text x="198" y="42" font-size="14" fill="#111827">Your bank decides</text>
<text x="198" y="63" font-size="14" fill="#111827">when the money</text>
<text x="198" y="84" font-size="14" fill="#111827">shows up again.</text>
<text x="0" y="140" font-size="12" fill="currentColor">descenders crowd the next line</text>
<text x="190" y="140" font-size="12" fill="currentColor">each line stands alone</text>
</svg>

Space between lines helps you find the next one.

In words: at 1.1 the lines nearly touch, and at 1.5 there is a clear gap.

Line height is the distance from one line to the next, as a multiple of the font size. At 16px, `1.5` is 24px. Write it without a unit:

```css
body { line-height: 1.5; }
h1, h2, h3 { line-height: 1.2; }
p { margin-block: 0 1.5em; }
```

Here is why the unit matters. A child inherits `1.5` as "1.5 times my own size". It inherits `1.5em` as the finished number of pixels from the parent. MDN's example: a box at 15px with `line-height: 1.1em` passes 16.5px down to a 30px heading, and the heading's lines collide. With plain `1.1` the heading gets 33px.

Designers and accessibility guidance disagree a bit here. Butterick puts the best line spacing at 120% to 145%. MDN, the USWDS and WCAG's AAA text ask for 1.5 or more in body text. Use 1.5 for paragraphs in an app: you do not know who is reading. Large headings can be tighter.

The gap between paragraphs should be visibly larger than the gap between lines. The AAA guidance asks for 1.5 times the line spacing, which at 16px and 1.5 is 36px, or `2.25em`. The `1.5em` above is 24px and is a common app choice; use `2.25em` if you are aiming for AAA.

Leave text aligned left (`text-align: start`). Justified text stretches word spaces to fill each line, which opens uneven white gaps that run down the page and make words harder to pick out. Long runs of all caps or italics are harder for some readers too, so keep them to a few words.

**Check:** Find the bug: `body { font-size: 1rem; line-height: 24px; } h1 { font-size: 2.5rem; }`

<details><summary>Answer</summary>

The heading is 40px but inherits 24px line height, so a wrapped title overlaps itself. Use a unitless `1.5` on the body and `1.2` on headings.

</details>

## Part 3: Test that readers can add their own spacing

<svg viewBox="0 0 360 160" width="100%" role="img" aria-label="A fixed height box. Before extra spacing all three lines fit. After extra spacing the text wraps to four lines and the last is cut off.">
<text x="0" y="14" font-size="12" fill="currentColor">Your spacing</text>
<text x="190" y="14" font-size="12" fill="currentColor">The reader's spacing</text>
<rect x="0" y="24" width="170" height="66" fill="#ffffff" stroke="#6b7280"/>
<rect x="190" y="24" width="170" height="66" fill="#ffffff" stroke="#6b7280"/>
<text x="8" y="42" font-size="13" fill="#111827">Keep your invoice</text>
<text x="8" y="61" font-size="13" fill="#111827">number close when</text>
<text x="8" y="80" font-size="13" fill="#111827">you write to us.</text>
<text x="198" y="43" font-size="13" letter-spacing="1.6" fill="#111827">Keep your</text>
<text x="198" y="67" font-size="13" letter-spacing="1.6" fill="#111827">invoice number</text>
<text x="198" y="88" font-size="13" letter-spacing="1.6" fill="#111827">close when</text>
<text x="190" y="112" font-size="12" fill="#dc2626">"you write to us" is gone</text>
<text x="0" y="112" font-size="12" fill="currentColor">all visible</text>
<text x="0" y="144" font-size="12" fill="currentColor">Fix: remove the height.</text>
</svg>

A box sized to fit your text exactly will not fit anyone else's.

In words: the same words need more room with wider spacing, and the fixed box drops the end of the sentence.

Some readers override spacing with a user stylesheet, an extension or a bookmarklet, because it helps them read. WCAG 1.4.12, a level AA rule, says your page must lose no content or function when they set all four of these:

| Property | Set to at least | At 16px |
|---|---|---|
| Line height | 1.5 x font size | 24px |
| Space after paragraphs | 2 x font size | 32px |
| Letter spacing | 0.12 x font size | 1.92px |
| Word spacing | 0.16 x font size | 2.56px |

You do not have to ship these values. You have to survive them. Paste this in the console on any page:

```js
const s = document.createElement('style');
s.textContent = `
  * { line-height: 1.5 !important; letter-spacing: 0.12em !important;
      word-spacing: 0.16em !important; }
  p { margin-bottom: 2em !important; }`;
document.head.append(s);
```

Then look for cut-off words and text sitting on top of other text. Check buttons, tabs, table headers and cards first, since they tend to have fixed sizes. Reload to undo.

The usual cause is a `height` in pixels or `white-space: nowrap` with `overflow: hidden`. Use `min-height`, padding and wrapping. If a narrow nav item must be shortened with an ellipsis, the reader needs a way to get the full text, for example on focus or on the page it links to.

**Check:** A button has `height: 2rem` and the label "Download all invoices". Predict the failure and fix it.

<details><summary>Answer</summary>

With wider letters the label wraps to two lines, which cannot fit in 2rem, so it spills out or is clipped. Use `min-height: 2rem; padding-block: 0.25rem;` and no fixed height.

</details>

## The whole again

Start with the slab from the first picture. Cap the column with `max-width: 65ch` and count a real line. Set `line-height: 1.5` without a unit, tighter on headings. Put a clear gap after paragraphs and align left. Then paste the spacing test and fix every box that cannot grow. The colours still have to pass from Chapter 1, and the sizes still have to be in `rem` from Chapter 2.

## Project finish

Fix `help.html` from a fresh copy. It is done when a desktop line counts between 45 and 80 characters and nothing is clipped after the spacing test.

One answer:

```css
body { font: 1rem/1.5 sans-serif; max-width: 65ch; margin-inline: auto; padding-inline: 1rem; }
h1 { line-height: 1.2; }
p { margin-block: 0 1.5em; }
.tip { border: 1px solid #6b7280; padding: 0.5rem; }
```

Delete `text-align: justify` and the fixed height. Then copy these last lines into your own app's base stylesheet and run the test there.

## Chapter quiz

1. `.prose { max-width: 65ch; }` yet a line counts 84 characters. What do you change?
2. `p { line-height: 150%; }` and a `<small>` sits inside. Why might spacing look odd, and what is better?
3. A dashboard table is capped at `65ch` and its columns are squashed. What went wrong?
4. After the spacing test a tab label reads "Setti...". Is that acceptable?
5. From Chapter 2: does `max-width: 65ch` help or hurt at 320px wide?
6. From Chapter 1: you lighten paragraph text to `#9ca3af` on white to make the page feel airy. What is the ratio problem?

<details><summary>Answers</summary>

1. Lower the number, for example to `60ch`, and count again. `ch` measures the `0`, not your average letter.
2. A percentage is worked out once on the parent and the child inherits that length. Use `1.5` with no unit.
3. The text cap was applied to something that needs two dimensions. Cap the prose only.
4. Only if the reader can get the full word another way, such as on focus or on the next page. Otherwise let the tab grow or wrap.
5. It is fine. `max-width` is a ceiling, so a narrow screen makes the column narrower.
6. It scores 2.54, far under 4.5. Get the airy feel from spacing and keep the text dark.

</details>
