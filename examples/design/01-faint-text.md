# Chapter 1: Find and fix text that is too faint

After this chapter you can put a number on how readable any two colours are, spot the pairs in your own app that fail, and fix them in CSS. You can also say which parts of a screen need a lower number and which need none.

## The whole picture

<svg viewBox="0 0 360 190" width="100%" role="img" aria-label="Before and after of an invoice card. Before, grey label text has a ratio of 2.54 and the button 2.28. After, the label has 7.56 and the button 5.02.">
<text x="0" y="14" font-size="13" fill="currentColor">Before</text>
<text x="190" y="14" font-size="13" fill="currentColor">After</text>
<rect x="0" y="22" width="170" height="130" rx="8" fill="#ffffff" stroke="#6b7280"/>
<rect x="190" y="22" width="170" height="130" rx="8" fill="#ffffff" stroke="#6b7280"/>
<text x="14" y="52" font-size="13" fill="#9ca3af">Amount due</text>
<text x="204" y="52" font-size="13" fill="#4b5563">Amount due</text>
<text x="14" y="78" font-size="20" fill="#111827">$1,240.00</text>
<text x="204" y="78" font-size="20" fill="#111827">$1,240.00</text>
<rect x="14" y="100" width="142" height="36" rx="6" fill="#22c55e"/>
<rect x="204" y="100" width="142" height="36" rx="6" fill="#15803d"/>
<text x="85" y="123" font-size="14" text-anchor="middle" fill="#ffffff">Pay invoice</text>
<text x="275" y="123" font-size="14" text-anchor="middle" fill="#ffffff">Pay invoice</text>
<text x="0" y="170" font-size="12" fill="currentColor">label 2.54 : 1</text>
<text x="0" y="186" font-size="12" fill="currentColor">button 2.28 : 1</text>
<text x="190" y="170" font-size="12" fill="currentColor">label 7.56 : 1</text>
<text x="190" y="186" font-size="12" fill="currentColor">button 5.02 : 1</text>
</svg>

The same card passes once two colour values change.

In words: on the left, a pale grey label and white text on bright green are hard to read. On the right, a darker grey and a darker green fix both, and nothing else moved.

## The project

You build a checked version of an invoice card like the one above. Someone on a small team would ask for this after a customer says they cannot read the amount label on a phone outside. It is done when every text pair on the card scores at least 4.5 and the input border scores at least 3.

Save this as `card.html` and open it:

```html
<!doctype html>
<meta name="viewport" content="width=device-width">
<style>
  body { font-family: sans-serif; background: #f3f4f6; }
  .label { color: #9ca3af; }
  .hint  { color: #6b7280; }
  input  { border: 1px solid #d1d5db; padding: 8px; }
  button { background: #22c55e; color: #ffffff; border: 0; padding: 10px 16px; }
</style>
<p class="label">Amount due</p>
<p class="hint">Due in 14 days</p>
<input aria-label="Reference" placeholder="Reference">
<button>Pay invoice</button>
```

The dollar amounts and the 14 days are made up.

## Guess first

1. `#777777` text on white looks almost the same as `#767676`. Do both pass for body text?

<details><summary>Answer</summary>

No. `#767676` scores 4.54 and passes. `#777777` scores 4.48 and fails, because the bar is 4.5 and the number is not rounded up.

</details>

2. A grey that passes on white sits on a light grey card instead. Can it start failing?

<details><summary>Answer</summary>

Yes. The score belongs to the pair. `#6b7280` scores 4.83 on white and 4.39 on `#f3f4f6`.

</details>

## Part 1: Contrast is one number you can compute

<svg viewBox="0 0 360 200" width="100%" role="img" aria-label="Four specimens on white. Light grey cccccc scores 1.61, grey 999999 scores 2.85, grey 767676 scores 4.54, grey 595959 scores 7.01.">
<rect x="0" y="0" width="220" height="200" fill="#ffffff" stroke="#6b7280"/>
<text x="12" y="34" font-size="16" fill="#cccccc">Your export is ready</text>
<text x="12" y="84" font-size="16" fill="#999999">Your export is ready</text>
<text x="12" y="134" font-size="16" fill="#767676">Your export is ready</text>
<text x="12" y="184" font-size="16" fill="#595959">Your export is ready</text>
<text x="232" y="34" font-size="13" fill="currentColor">#ccc  1.61</text>
<text x="232" y="84" font-size="13" fill="currentColor">#999  2.85</text>
<text x="232" y="134" font-size="13" fill="currentColor">#767676  4.54</text>
<text x="232" y="184" font-size="13" fill="currentColor">#595959  7.01</text>
</svg>

The higher the number, the further the text stands from its background.

In words: the same sentence in four greys, from nearly invisible at 1.61 to clear at 7.01.

Contrast ratio is a score for two colours, from 1:1 (identical) to 21:1 (black on white). You need it because your eyes are a bad test: you know what the label says, and your monitor is probably better than your user's phone in sunlight.

The Web Content Accessibility Guidelines (WCAG) are the W3C's standard for this. At level AA, the level this course aims at, normal text needs 4.5:1. There is also a stricter level, AAA, at 7:1.

The score comes from relative luminance, which is how bright a colour is on a scale from 0 for black to 1 for white. Each red, green and blue channel is first converted from the stored value to linear light, then the three are weighted. Green counts most. Then you divide the lighter by the darker, with 0.05 added to both.

Paste this into your browser console. It is the formula and nothing more:

```js
function lum(hex) {
  const [r, g, b] = [1, 3, 5].map(i => {
    const c = parseInt(hex.slice(i, i + 2), 16) / 255;
    return c <= 0.04045 ? c / 12.92 : ((c + 0.055) / 1.055) ** 2.4;
  });
  return 0.2126 * r + 0.7152 * g + 0.0722 * b;   // weighted brightness
}
function ratio(a, b) {
  const [hi, lo] = [lum(a), lum(b)].sort((x, y) => y - x);
  return ((hi + 0.05) / (lo + 0.05)).toFixed(2);  // 6-digit hex only
}
ratio('#9ca3af', '#ffffff'); // "2.54"
```

The order of the two arguments does not matter, because the function sorts them. The one trap is `toFixed`, which rounds for display: if it shows `4.50`, look at more decimals before you call it a pass.

You can also skip the code. In Chrome DevTools, inspect an element, open the colour picker next to `color`, and expand the contrast ratio section. It shows whether the pair meets AA or AAA and can suggest a passing colour.

**Check:** A teammate writes "contrast is 4.47, close enough to 4.5, approved". Find the bug.

<details><summary>Answer</summary>

Ratios are thresholds and are not rounded. 4.47 fails, and even 4.499 fails. Darken the text one step and measure again.

</details>

## Part 2: Find the pairs that fail in your own app

<svg viewBox="0 0 360 172" width="100%" role="img" aria-label="Three failing specimens and their fixes. Grey on grey card 4.39 becomes 6.87. White on blue 3.68 becomes 6.70. Blue link on dark panel 2.84 becomes light grey at 9.96.">
<rect x="0" y="0" width="170" height="44" fill="#f3f4f6"/>
<text x="10" y="27" font-size="14" fill="#6b7280">Updated today</text>
<text x="122" y="27" font-size="12" fill="#111827">4.39</text>
<rect x="190" y="0" width="170" height="44" fill="#f3f4f6"/>
<text x="200" y="27" font-size="14" fill="#4b5563">Updated today</text>
<text x="312" y="27" font-size="12" fill="#111827">6.87</text>
<rect x="0" y="60" width="170" height="44" fill="#3b82f6"/>
<text x="10" y="87" font-size="14" fill="#ffffff">Save changes</text>
<text x="122" y="87" font-size="12" fill="#ffffff">3.68</text>
<rect x="190" y="60" width="170" height="44" fill="#1d4ed8"/>
<text x="200" y="87" font-size="14" fill="#ffffff">Save changes</text>
<text x="312" y="87" font-size="12" fill="#ffffff">6.70</text>
<rect x="0" y="120" width="170" height="44" fill="#1f2937"/>
<text x="10" y="147" font-size="14" fill="#2563eb" text-decoration="underline">View receipt</text>
<text x="122" y="147" font-size="12" fill="#ffffff">2.84</text>
<rect x="190" y="120" width="170" height="44" fill="#1f2937"/>
<text x="200" y="147" font-size="14" fill="#d1d5db" text-decoration="underline">View receipt</text>
<text x="312" y="147" font-size="12" fill="#ffffff">9.96</text>
</svg>

Most failures are a fine colour put on the wrong background.

In words: each row shows a failing pair on the left and its fix on the right.

A design token or utility class such as `text-gray-500` looks safe because it passed once. It passed against one background. Here are four places where that breaks, each one common in app code.

1. Grey text on a tinted card. `#6b7280` passes on white at 4.83 and fails on `#f3f4f6` at 4.39. Use `#4b5563`, which scores 6.87.
2. White text on a bright brand colour. White on `#3b82f6` scores 3.68. White on `#1d4ed8` scores 6.70.
3. Dark mode that only swaps the background. A link in `#2563eb` scores 5.17 on white and 2.84 on `#1f2937`.
4. Faded text made with `opacity`. See-through text mixes with what is behind it, which lowers the contrast. `#111827` at `opacity: 0.5` on white paints as about `#888c93`, which scores 3.38.

Fix colours where they are defined, so every screen gets the fix:

```css
:root {
  --text: #111827;
  --text-muted: #4b5563;  /* passes on white and on --surface */
  --surface: #f3f4f6;
  --link: #1d4ed8;
}
@media (prefers-color-scheme: dark) {
  :root {
    --text: #e5e7eb;
    --text-muted: #d1d5db;
    --surface: #1f2937;
    --link: #d1d5db;      /* pair it with an underline */
  }
}
```

Text over a photo or gradient has many backgrounds. Test the spot where the text and background are closest, and if it fails, put a solid or darkened layer behind the words.

To sweep a whole page, open DevTools, go to Lighthouse, run an accessibility report and read the contrast section. An automated report only sees what was on screen, so open your error states, menus and dark mode and check those by hand too.

**Check:** Find the bug: `.note { color: #111827; opacity: .5; }` on a white page, with a comment that says "17:1, safe".

<details><summary>Answer</summary>

The comment measured the declared colour. The painted colour is the mix with white, about `#888c93`, at 3.38. Drop the opacity and set a solid muted colour such as `#4b5563`.

</details>

## Part 3: Borders, focus rings and big text have their own bar

<svg viewBox="0 0 360 150" width="100%" role="img" aria-label="An input with a pale border at 1.47 to 1 next to an input with a darker border at 4.83 to 1.">
<rect x="0" y="0" width="360" height="100" fill="#ffffff"/>
<text x="14" y="26" font-size="13" fill="#111827">Reference</text>
<rect x="14" y="36" width="150" height="38" rx="4" fill="#ffffff" stroke="#d1d5db"/>
<text x="196" y="26" font-size="13" fill="#111827">Reference</text>
<rect x="196" y="36" width="150" height="38" rx="4" fill="#ffffff" stroke="#6b7280"/>
<text x="14" y="122" font-size="12" fill="currentColor">#d1d5db border: 1.47</text>
<text x="196" y="122" font-size="12" fill="currentColor">#6b7280 border: 4.83</text>
<text x="14" y="142" font-size="12" fill="currentColor">needs 3 : 1</text>
</svg>

If the border is the only thing that shows where to type, it has to be visible.

In words: the left field nearly disappears into the page and the right field has a clear edge.

4.5 is the number for normal text. Using it everywhere makes you darken things that are fine, and forgetting the other rules leaves controls invisible.

| What | Minimum at AA |
|---|---|
| Normal text | 4.5:1 |
| Large text: 24px and up, or about 18.5px and up if bold | 3:1 |
| Input borders, icons and chart parts you need to understand, focus rings, states such as checked | 3:1 |
| Disabled controls, logos, pure decoration | none |

So white on `#3b82f6` at 3.68 is fine for a 24px heading and not fine for a 14px button label. Very thin fonts may not count as large even at those sizes.

A focus ring is the outline that shows where the keyboard is. It is compared with what sits next to it:

```css
input { border: 1px solid #6b7280; }
:focus-visible { outline: 3px solid #1d4ed8; outline-offset: 2px; }
```

Links inside a paragraph have one more rule. If you remove the underline, the link colour needs 3:1 against the words around it, on top of 4.5:1 against the background. Keeping the underline is easier.

Placeholder text disappears as soon as someone types, so use a real visible label for anything the user has to remember.

**Check:** A status icon is `#9ca3af` on white, and it is the only thing that says a payment failed. What is wrong?

<details><summary>Answer</summary>

Two things. It scores 2.54, under the 3:1 needed for a graphic that carries meaning. Also, colour or a lone icon is a weak message: write "Payment failed" next to it.

</details>

## The whole again

Start at the card in the first picture. For each thing you can see, ask what it is: normal text, large text, a control or graphic you need, or something exempt. Take the foreground and the background that are really painted, after any tint or opacity. Compute the ratio, compare it with the bar for that kind of thing, and change the token if it fails. Then repeat in dark mode and on hover, focus and error states.

## Project finish

Fix `card.html` from a fresh copy without scrolling up. Run `ratio()` on each pair against the page background `#f3f4f6`, or against the button or input colour where that applies. You are done when the label, the hint and the button text are at 4.5 or more, the input border is at 3 or more, and Tab shows a ring you can see.

One answer: `.label, .hint { color: #4b5563; }` (6.87), `button { background: #15803d; }` (5.02 with white), `input { border-color: #6b7280; }`, plus the focus rule from Part 3.

## Chapter quiz

Find the bug or decide.

1. `body { background: #f3f4f6 } .meta { color: #6b7280 }` with 13px text.
2. A dark theme sets `--bg: #111827` and keeps `--muted: #6b7280`.
3. A heading is 28px in white on `#3b82f6`. A reviewer rejects it for being under 4.5.
4. A disabled "Send" button scores 2.3. Is it a WCAG contrast failure?
5. `a { color: #111827; text-decoration: none }` inside paragraphs coloured `#374151`.
6. Lighthouse reports no contrast errors. Your colleague says the app is done. What did the report possibly miss?

<details><summary>Answers</summary>

1. It fails: 4.39 and 13px is normal text. It would pass on white, which is why it slipped through.
2. It scores 3.67 on the dark background and fails for normal text. A lighter grey such as `#9ca3af` scores 6.99.
3. The reviewer is wrong. 28px is large text, so the bar is 3:1 and 3.68 passes.
4. No. Inactive controls are exempt. It may still be worth making readable.
5. The link has no underline and is nearly the same darkness as the text around it, far under 3:1. Underline it.
6. Anything not on screen during the run: closed menus, error messages, hover and focus states, the other colour theme, text over images.

</details>
