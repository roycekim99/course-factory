# Chapter 2: Let people make your text bigger

After this chapter your text grows when the reader changes their browser's font size or zooms in, and the page still fits. You can read a font-size rule and tell whether it will do that.

## The whole picture

<svg viewBox="0 0 360 186" width="100%" role="img" aria-label="A reader has raised the browser font size. Text set in pixels stays small while text set in rem grows with the setting.">
<text x="0" y="14" font-size="12" fill="currentColor">Before: font-size 14px</text>
<text x="190" y="14" font-size="12" fill="currentColor">After: font-size 0.875rem</text>
<rect x="0" y="22" width="170" height="130" rx="6" fill="#ffffff" stroke="#6b7280"/>
<rect x="190" y="22" width="170" height="130" rx="6" fill="#ffffff" stroke="#6b7280"/>
<text x="12" y="52" font-size="14" fill="#111827">Invoice sent to</text>
<text x="12" y="70" font-size="14" fill="#111827">the customer.</text>
<text x="202" y="60" font-size="21" fill="#111827">Invoice sent</text>
<text x="202" y="90" font-size="21" fill="#111827">to the</text>
<text x="202" y="120" font-size="21" fill="#111827">customer.</text>
<text x="0" y="176" font-size="12" fill="currentColor">setting 24px: still 14px</text>
<text x="190" y="176" font-size="12" fill="currentColor">setting 24px: now 21px</text>
</svg>

A `rem` size listens to the reader's setting and a `px` size does not.

In words: the reader asked for bigger text. The left card ignored it and the right card grew by half.

## The project

You make a small invoice page survive large text. A support person would ask for this when a customer with low vision says the page "stays tiny" or "breaks when I zoom". It is done when the body text doubles when the default font size doubles, and at a 320px wide window you never scroll sideways.

Save this as `page.html`:

```html
<!doctype html>
<meta name="viewport" content="width=device-width, maximum-scale=1">
<style>
  body { font: 14px/20px sans-serif; }
  h1 { font-size: 4vw; }
  .box { width: 600px; height: 40px; overflow: hidden; }
</style>
<h1>Invoice 204</h1>
<div class="box">Payment is due within 14 days. Reply if anything looks wrong.</div>
```

It has four bugs on purpose. The invoice number and terms are made up.

## Guess first

1. You set `h1 { font-size: 4vw }` and press Ctrl and plus twice. Does the heading grow?

<details><summary>Answer</summary>

It barely changes or does not change on screen. `vw` is a share of the window width, and zooming makes the window narrower in CSS pixels by the same factor the pixels got bigger.

</details>

2. A user sets their browser's default font to 24px. What size is `1rem`?

<details><summary>Answer</summary>

24px, as long as your CSS does not override the root size with a pixel value.

</details>

## Part 1: Set font sizes in rem

<svg viewBox="0 0 360 150" width="100%" role="img" aria-label="With a default of 16 pixels, 1 rem is 16 pixels. With a default of 24 pixels, 1 rem is 24 pixels. A 16 pixel value stays at 16 in both.">
<rect x="0" y="0" width="360" height="110" fill="#ffffff"/>
<text x="12" y="22" font-size="12" fill="#111827">default 16px</text>
<text x="192" y="22" font-size="12" fill="#111827">default 24px</text>
<text x="12" y="56" font-size="16" fill="#111827">1rem Total</text>
<text x="192" y="60" font-size="24" fill="#111827">1rem Total</text>
<text x="12" y="92" font-size="16" fill="#111827">16px Total</text>
<text x="192" y="92" font-size="16" fill="#111827">16px Total</text>
<text x="0" y="132" font-size="12" fill="currentColor">Only the top row follows the setting.</text>
</svg>

`rem` means "times the reader's base size".

In words: when the default goes from 16 to 24, the rem text grows and the pixel text stays.

Browsers let people choose a default text size, usually 16px out of the box. MDN advises sizes relative to that default and against pixels for font size, because some browsers cannot resize pixel text from that setting. A `rem` is the font size of the root element, `<html>`. An `em` is the font size of the current element, so it stacks: nest `1.6em` inside `1.6em` on a 16px base and you get 40.96px. Use `rem` for font sizes and you avoid the stacking.

To convert, divide by 16:

| You wrote | Write |
|---|---|
| 12px | 0.75rem |
| 14px | 0.875rem |
| 16px | 1rem |
| 24px | 1.5rem |

```css
html { font-size: 100%; }        /* keep the reader's choice */
body { font-size: 1rem; }        /* 16px by default */
.small { font-size: 0.875rem; }  /* 14px by default */
h1 { font-size: 2rem; }
```

Keep body text at 1rem. The US Web Design System asks for at least 16px for body text and allows smaller sparingly, for captions and footnotes.

One place this fails quietly is a form. Browsers do not always hand your font to inputs and buttons, so add `input, button, select, textarea { font: inherit; }` and check that they grow too.

To test it, change the font size in your browser's appearance settings to the largest choice and reload. Anything that stayed the same size is still in pixels.

**Check:** Find the bug: `html { font-size: 16px; } p { font-size: 1rem; }`

<details><summary>Answer</summary>

The root is pinned to 16px, so every `rem` under it is pinned too. Delete that line or use `100%`.

</details>

## Part 2: Make fluid headings that still zoom

<svg viewBox="0 0 360 170" width="100%" role="img" aria-label="On-screen size of a heading at 100 and 200 percent zoom. With 4vw it stays at 40 pixels. With clamp and a rem part it goes from 40 to 56 pixels.">
<rect x="0" y="0" width="360" height="130" fill="#ffffff"/>
<text x="12" y="20" font-size="12" fill="#111827">font-size: 4vw</text>
<text x="192" y="20" font-size="12" fill="#111827">clamp with rem</text>
<text x="12" y="66" font-size="28" fill="#111827">Invoice</text>
<text x="12" y="112" font-size="28" fill="#111827">Invoice</text>
<text x="192" y="66" font-size="28" fill="#111827">Invoice</text>
<text x="192" y="116" font-size="39" fill="#111827">Invoice</text>
<text x="112" y="62" font-size="11" fill="#111827">100%</text>
<text x="112" y="108" font-size="11" fill="#111827">200%</text>
<text x="0" y="150" font-size="12" fill="currentColor">1000px window: 40 to 40</text>
<text x="190" y="150" font-size="12" fill="currentColor">40 to 56, 96 at 400%</text>
</svg>

A heading sized only by the window cannot be zoomed.

In words: at double zoom the `vw` heading looks exactly as before, while the clamped one gets bigger.

You want a heading that is smaller on phones and larger on wide screens. `clamp(MIN, PREFERRED, MAX)` does that in one line: it uses the middle value and never goes below the first or above the last.

```css
h1 { font-size: clamp(1.5rem, 1rem + 2.4vw, 3rem); }
```

At a 1000px window with a 16px default, the middle is 16 + 24 = 40px, which sits between 24 and 48.

Now zoom to 200%. The window is now 500 CSS pixels, so the middle is 16 + 12 = 28px. Each of those pixels is drawn twice as large, so you see 56px. At 400% the window is 250 CSS pixels, the middle is 22px, the minimum of 24px wins, and you see 96px. The text more than doubled on the way, which is what WCAG asks: text can be resized to 200% without losing content or function.

The rules that keep you safe:

1. Never use `vw` alone for font size. Add a `rem` part.
2. Keep the minimum and maximum in `rem`.
3. Keep the maximum at no more than 2.5 times the minimum (a Smashing Magazine analysis), and MDN asks for at least 2 times.

Here 3rem is exactly 2 times 1.5rem. Body text rarely needs any of this; a plain `1rem` is fine.

**Check:** Find the bug: `h1 { font-size: clamp(1rem, 5vw, 3rem); }`

<details><summary>Answer</summary>

The ratio is 3, and the middle value is pure `vw`. In a 960px window the heading is 48px. At 200% zoom the window is 480, `5vw` is 24px, and you still see 48px. Use something like `clamp(1.5rem, 1rem + 2vw, 3rem)`.

</details>

## Part 3: Zoom must not break the page

<svg viewBox="0 0 360 180" width="100%" role="img" aria-label="A narrow screen. Before, a 600 pixel box runs off the edge and its fixed height cuts off words. After, the text wraps and the box grows.">
<text x="0" y="14" font-size="12" fill="currentColor">Before</text>
<text x="200" y="14" font-size="12" fill="currentColor">After</text>
<rect x="0" y="22" width="150" height="130" fill="#ffffff" stroke="#6b7280"/>
<rect x="200" y="22" width="150" height="130" fill="#ffffff" stroke="#6b7280"/>
<svg x="0" y="22" width="150" height="130">
<text x="8" y="28" font-size="16" fill="#111827">Payment is due within 14</text>
</svg>
<text x="208" y="50" font-size="16" fill="#111827">Payment is due</text>
<text x="208" y="72" font-size="16" fill="#111827">within 14 days.</text>
<text x="208" y="94" font-size="16" fill="#111827">Reply if anything</text>
<text x="208" y="116" font-size="16" fill="#111827">looks wrong.</text>
<text x="0" y="172" font-size="12" fill="currentColor">cut off, scrolls sideways</text>
<text x="200" y="172" font-size="12" fill="currentColor">wraps, grows downward</text>
</svg>

Big text needs boxes that are allowed to grow.

In words: the fixed box loses most of the sentence and the flexible box keeps all of it.

Bigger text takes more room. If your layout cannot give it, words get clipped or the reader has to scroll left and right for every line.

The WCAG rule called reflow says a vertically scrolling page must work at 320 CSS pixels wide without scrolling in two directions. That width is what a 1280px window becomes at 400% zoom. Maps, diagrams, video and data tables may scroll sideways; the paragraphs around them may not.

```html
<meta name="viewport" content="width=device-width">
```

```css
.box { max-width: 37.5rem; }              /* a ceiling, not a fixed width */
/* no height: let the text decide */
img { max-width: 100%; height: auto; }
.row { display: flex; flex-wrap: wrap; gap: 1rem; }
body { overflow-wrap: break-word; }       /* long IDs and links can break */
.table-wrap { overflow-x: auto; }         /* only the table scrolls */
```

Leave `maximum-scale` and `user-scalable=no` out. They try to block pinch zoom. iOS 10 and later ignores them by default, and elsewhere they can stop someone from reading at all.

To test, make your window 1280px wide and press Ctrl and plus (Cmd on a Mac) until it says 400%. DevTools device mode set to 320px wide is a quick second check.

**Check:** A card has `height: 120px; overflow: hidden`. It looks fine on your screen. What will a zoom user see?

<details><summary>Answer</summary>

Cut-off text, with no way to reach it. Remove the height, or use `min-height` if the card needs a floor.

</details>

## The whole again

A reader raises the default size: your `rem` sizes follow. They zoom: your headings have a `rem` part, so they grow too. The bigger text needs room: widths are ceilings, heights are left to the content, rows wrap, and only tables and diagrams scroll sideways. Nothing in your viewport tag stops them.

## Project finish

Fix all four bugs in `page.html` from a fresh copy, then test: set the browser font to its largest, and view the page at 320px wide. Both lines of text should be readable without sideways scrolling.

One answer:

```html
<meta name="viewport" content="width=device-width">
<style>
  body { font: 1rem/1.5 sans-serif; }
  h1 { font-size: clamp(1.5rem, 1rem + 2vw, 3rem); }
  .box { max-width: 37.5rem; }
</style>
```

The four bugs were `maximum-scale=1`, the pixel font and line height, the `vw` heading and the fixed box.

## Chapter quiz

1. `.badge { font-size: 11px; }` What two problems does it have?
2. `h2 { font-size: calc(2vw + 4px); }` Will it zoom properly?
3. A nested menu uses `font-size: 0.8em` at three levels on a 16px base. What size is the deepest item?
4. `.sidebar { width: 400px; }` next to the main text. What happens at 320px?
5. A wide data table scrolls sideways at 320px. Is that a reflow failure?
6. From Chapter 1: your zoomed heading is `#6b7280` on `#f3f4f6` at 16px by default. Does zooming fix its contrast?

<details><summary>Answers</summary>

1. It ignores the reader's font setting, and it is very small. Use at least `0.75rem` for short labels and `1rem` for reading.
2. Poorly. The fixed `4px` and the `vw` part do not follow the font setting, and zoom moves only the small pixel part. Use a `rem` part.
3. 16 x 0.8 x 0.8 x 0.8 = 8.19px. Use `rem`.
4. It is wider than the screen, so the page scrolls sideways. Use `max-width` and let the row wrap.
5. No, tables that need two dimensions are excepted. The text and controls around the table still have to fit.
6. No. The ratio is 4.39 and contrast is about colour. Darken the text.

</details>
