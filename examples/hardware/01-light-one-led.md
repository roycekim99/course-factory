# Chapter 1: Light one LED without cooking it

After this chapter you can plug a red LED into a breadboard, pick a resistor that protects it, and read that resistor's colour bands. You finish with a light that is on, on your own desk.

Three sittings of about 20 minutes. One part each.

## The whole picture

<figure>
<svg viewBox="0 0 350 340" width="100%" style="max-width:440px" role="img" aria-label="Wiring diagram: jumper from plus rail to a3, 270 ohm resistor from b3 to b7, LED long leg in d7 and short leg in d8, jumper from a8 to minus rail, battery on the rails">
<rect x="14" y="8" width="312" height="258" rx="4" fill="none" stroke="currentColor" stroke-width="1"/>
<text x="30" y="24" text-anchor="middle" font-size="15" fill="currentColor">+</text>
<text x="55" y="24" text-anchor="middle" font-size="15" fill="currentColor">−</text>
<text x="95" y="32" text-anchor="middle" font-size="11" fill="currentColor">a</text>
<text x="115" y="32" text-anchor="middle" font-size="11" fill="currentColor">b</text>
<text x="135" y="32" text-anchor="middle" font-size="11" fill="currentColor">c</text>
<text x="155" y="32" text-anchor="middle" font-size="11" fill="currentColor">d</text>
<text x="175" y="32" text-anchor="middle" font-size="11" fill="currentColor">e</text>
<text x="225" y="32" text-anchor="middle" font-size="11" fill="currentColor">f</text>
<text x="245" y="32" text-anchor="middle" font-size="11" fill="currentColor">g</text>
<text x="265" y="32" text-anchor="middle" font-size="11" fill="currentColor">h</text>
<text x="285" y="32" text-anchor="middle" font-size="11" fill="currentColor">i</text>
<text x="305" y="32" text-anchor="middle" font-size="11" fill="currentColor">j</text>
<text x="75" y="56" text-anchor="middle" font-size="10" fill="currentColor">1</text>
<circle cx="30" cy="52" r="2" fill="none" stroke="currentColor" stroke-width="1"/>
<circle cx="55" cy="52" r="2" fill="none" stroke="currentColor" stroke-width="1"/>
<circle cx="95" cy="52" r="2" fill="none" stroke="currentColor" stroke-width="1"/>
<circle cx="115" cy="52" r="2" fill="none" stroke="currentColor" stroke-width="1"/>
<circle cx="135" cy="52" r="2" fill="none" stroke="currentColor" stroke-width="1"/>
<circle cx="155" cy="52" r="2" fill="none" stroke="currentColor" stroke-width="1"/>
<circle cx="175" cy="52" r="2" fill="none" stroke="currentColor" stroke-width="1"/>
<circle cx="225" cy="52" r="2" fill="none" stroke="currentColor" stroke-width="1"/>
<circle cx="245" cy="52" r="2" fill="none" stroke="currentColor" stroke-width="1"/>
<circle cx="265" cy="52" r="2" fill="none" stroke="currentColor" stroke-width="1"/>
<circle cx="285" cy="52" r="2" fill="none" stroke="currentColor" stroke-width="1"/>
<circle cx="305" cy="52" r="2" fill="none" stroke="currentColor" stroke-width="1"/>
<text x="75" y="78" text-anchor="middle" font-size="10" fill="currentColor">2</text>
<circle cx="30" cy="74" r="2" fill="none" stroke="currentColor" stroke-width="1"/>
<circle cx="55" cy="74" r="2" fill="none" stroke="currentColor" stroke-width="1"/>
<circle cx="95" cy="74" r="2" fill="none" stroke="currentColor" stroke-width="1"/>
<circle cx="115" cy="74" r="2" fill="none" stroke="currentColor" stroke-width="1"/>
<circle cx="135" cy="74" r="2" fill="none" stroke="currentColor" stroke-width="1"/>
<circle cx="155" cy="74" r="2" fill="none" stroke="currentColor" stroke-width="1"/>
<circle cx="175" cy="74" r="2" fill="none" stroke="currentColor" stroke-width="1"/>
<circle cx="225" cy="74" r="2" fill="none" stroke="currentColor" stroke-width="1"/>
<circle cx="245" cy="74" r="2" fill="none" stroke="currentColor" stroke-width="1"/>
<circle cx="265" cy="74" r="2" fill="none" stroke="currentColor" stroke-width="1"/>
<circle cx="285" cy="74" r="2" fill="none" stroke="currentColor" stroke-width="1"/>
<circle cx="305" cy="74" r="2" fill="none" stroke="currentColor" stroke-width="1"/>
<text x="75" y="100" text-anchor="middle" font-size="10" fill="currentColor">3</text>
<circle cx="30" cy="96" r="2" fill="none" stroke="currentColor" stroke-width="1"/>
<circle cx="55" cy="96" r="2" fill="none" stroke="currentColor" stroke-width="1"/>
<circle cx="95" cy="96" r="2" fill="none" stroke="currentColor" stroke-width="1"/>
<circle cx="115" cy="96" r="2" fill="none" stroke="currentColor" stroke-width="1"/>
<circle cx="135" cy="96" r="2" fill="none" stroke="currentColor" stroke-width="1"/>
<circle cx="155" cy="96" r="2" fill="none" stroke="currentColor" stroke-width="1"/>
<circle cx="175" cy="96" r="2" fill="none" stroke="currentColor" stroke-width="1"/>
<circle cx="225" cy="96" r="2" fill="none" stroke="currentColor" stroke-width="1"/>
<circle cx="245" cy="96" r="2" fill="none" stroke="currentColor" stroke-width="1"/>
<circle cx="265" cy="96" r="2" fill="none" stroke="currentColor" stroke-width="1"/>
<circle cx="285" cy="96" r="2" fill="none" stroke="currentColor" stroke-width="1"/>
<circle cx="305" cy="96" r="2" fill="none" stroke="currentColor" stroke-width="1"/>
<text x="75" y="122" text-anchor="middle" font-size="10" fill="currentColor">4</text>
<circle cx="30" cy="118" r="2" fill="none" stroke="currentColor" stroke-width="1"/>
<circle cx="55" cy="118" r="2" fill="none" stroke="currentColor" stroke-width="1"/>
<circle cx="95" cy="118" r="2" fill="none" stroke="currentColor" stroke-width="1"/>
<circle cx="115" cy="118" r="2" fill="none" stroke="currentColor" stroke-width="1"/>
<circle cx="135" cy="118" r="2" fill="none" stroke="currentColor" stroke-width="1"/>
<circle cx="155" cy="118" r="2" fill="none" stroke="currentColor" stroke-width="1"/>
<circle cx="175" cy="118" r="2" fill="none" stroke="currentColor" stroke-width="1"/>
<circle cx="225" cy="118" r="2" fill="none" stroke="currentColor" stroke-width="1"/>
<circle cx="245" cy="118" r="2" fill="none" stroke="currentColor" stroke-width="1"/>
<circle cx="265" cy="118" r="2" fill="none" stroke="currentColor" stroke-width="1"/>
<circle cx="285" cy="118" r="2" fill="none" stroke="currentColor" stroke-width="1"/>
<circle cx="305" cy="118" r="2" fill="none" stroke="currentColor" stroke-width="1"/>
<text x="75" y="144" text-anchor="middle" font-size="10" fill="currentColor">5</text>
<circle cx="30" cy="140" r="2" fill="none" stroke="currentColor" stroke-width="1"/>
<circle cx="55" cy="140" r="2" fill="none" stroke="currentColor" stroke-width="1"/>
<circle cx="95" cy="140" r="2" fill="none" stroke="currentColor" stroke-width="1"/>
<circle cx="115" cy="140" r="2" fill="none" stroke="currentColor" stroke-width="1"/>
<circle cx="135" cy="140" r="2" fill="none" stroke="currentColor" stroke-width="1"/>
<circle cx="155" cy="140" r="2" fill="none" stroke="currentColor" stroke-width="1"/>
<circle cx="175" cy="140" r="2" fill="none" stroke="currentColor" stroke-width="1"/>
<circle cx="225" cy="140" r="2" fill="none" stroke="currentColor" stroke-width="1"/>
<circle cx="245" cy="140" r="2" fill="none" stroke="currentColor" stroke-width="1"/>
<circle cx="265" cy="140" r="2" fill="none" stroke="currentColor" stroke-width="1"/>
<circle cx="285" cy="140" r="2" fill="none" stroke="currentColor" stroke-width="1"/>
<circle cx="305" cy="140" r="2" fill="none" stroke="currentColor" stroke-width="1"/>
<text x="75" y="166" text-anchor="middle" font-size="10" fill="currentColor">6</text>
<circle cx="30" cy="162" r="2" fill="none" stroke="currentColor" stroke-width="1"/>
<circle cx="55" cy="162" r="2" fill="none" stroke="currentColor" stroke-width="1"/>
<circle cx="95" cy="162" r="2" fill="none" stroke="currentColor" stroke-width="1"/>
<circle cx="115" cy="162" r="2" fill="none" stroke="currentColor" stroke-width="1"/>
<circle cx="135" cy="162" r="2" fill="none" stroke="currentColor" stroke-width="1"/>
<circle cx="155" cy="162" r="2" fill="none" stroke="currentColor" stroke-width="1"/>
<circle cx="175" cy="162" r="2" fill="none" stroke="currentColor" stroke-width="1"/>
<circle cx="225" cy="162" r="2" fill="none" stroke="currentColor" stroke-width="1"/>
<circle cx="245" cy="162" r="2" fill="none" stroke="currentColor" stroke-width="1"/>
<circle cx="265" cy="162" r="2" fill="none" stroke="currentColor" stroke-width="1"/>
<circle cx="285" cy="162" r="2" fill="none" stroke="currentColor" stroke-width="1"/>
<circle cx="305" cy="162" r="2" fill="none" stroke="currentColor" stroke-width="1"/>
<text x="75" y="188" text-anchor="middle" font-size="10" fill="currentColor">7</text>
<circle cx="30" cy="184" r="2" fill="none" stroke="currentColor" stroke-width="1"/>
<circle cx="55" cy="184" r="2" fill="none" stroke="currentColor" stroke-width="1"/>
<circle cx="95" cy="184" r="2" fill="none" stroke="currentColor" stroke-width="1"/>
<circle cx="115" cy="184" r="2" fill="none" stroke="currentColor" stroke-width="1"/>
<circle cx="135" cy="184" r="2" fill="none" stroke="currentColor" stroke-width="1"/>
<circle cx="155" cy="184" r="2" fill="none" stroke="currentColor" stroke-width="1"/>
<circle cx="175" cy="184" r="2" fill="none" stroke="currentColor" stroke-width="1"/>
<circle cx="225" cy="184" r="2" fill="none" stroke="currentColor" stroke-width="1"/>
<circle cx="245" cy="184" r="2" fill="none" stroke="currentColor" stroke-width="1"/>
<circle cx="265" cy="184" r="2" fill="none" stroke="currentColor" stroke-width="1"/>
<circle cx="285" cy="184" r="2" fill="none" stroke="currentColor" stroke-width="1"/>
<circle cx="305" cy="184" r="2" fill="none" stroke="currentColor" stroke-width="1"/>
<text x="75" y="210" text-anchor="middle" font-size="10" fill="currentColor">8</text>
<circle cx="30" cy="206" r="2" fill="none" stroke="currentColor" stroke-width="1"/>
<circle cx="55" cy="206" r="2" fill="none" stroke="currentColor" stroke-width="1"/>
<circle cx="95" cy="206" r="2" fill="none" stroke="currentColor" stroke-width="1"/>
<circle cx="115" cy="206" r="2" fill="none" stroke="currentColor" stroke-width="1"/>
<circle cx="135" cy="206" r="2" fill="none" stroke="currentColor" stroke-width="1"/>
<circle cx="155" cy="206" r="2" fill="none" stroke="currentColor" stroke-width="1"/>
<circle cx="175" cy="206" r="2" fill="none" stroke="currentColor" stroke-width="1"/>
<circle cx="225" cy="206" r="2" fill="none" stroke="currentColor" stroke-width="1"/>
<circle cx="245" cy="206" r="2" fill="none" stroke="currentColor" stroke-width="1"/>
<circle cx="265" cy="206" r="2" fill="none" stroke="currentColor" stroke-width="1"/>
<circle cx="285" cy="206" r="2" fill="none" stroke="currentColor" stroke-width="1"/>
<circle cx="305" cy="206" r="2" fill="none" stroke="currentColor" stroke-width="1"/>
<text x="75" y="232" text-anchor="middle" font-size="10" fill="currentColor">9</text>
<circle cx="30" cy="228" r="2" fill="none" stroke="currentColor" stroke-width="1"/>
<circle cx="55" cy="228" r="2" fill="none" stroke="currentColor" stroke-width="1"/>
<circle cx="95" cy="228" r="2" fill="none" stroke="currentColor" stroke-width="1"/>
<circle cx="115" cy="228" r="2" fill="none" stroke="currentColor" stroke-width="1"/>
<circle cx="135" cy="228" r="2" fill="none" stroke="currentColor" stroke-width="1"/>
<circle cx="155" cy="228" r="2" fill="none" stroke="currentColor" stroke-width="1"/>
<circle cx="175" cy="228" r="2" fill="none" stroke="currentColor" stroke-width="1"/>
<circle cx="225" cy="228" r="2" fill="none" stroke="currentColor" stroke-width="1"/>
<circle cx="245" cy="228" r="2" fill="none" stroke="currentColor" stroke-width="1"/>
<circle cx="265" cy="228" r="2" fill="none" stroke="currentColor" stroke-width="1"/>
<circle cx="285" cy="228" r="2" fill="none" stroke="currentColor" stroke-width="1"/>
<circle cx="305" cy="228" r="2" fill="none" stroke="currentColor" stroke-width="1"/>
<text x="75" y="254" text-anchor="middle" font-size="10" fill="currentColor">10</text>
<circle cx="30" cy="250" r="2" fill="none" stroke="currentColor" stroke-width="1"/>
<circle cx="55" cy="250" r="2" fill="none" stroke="currentColor" stroke-width="1"/>
<circle cx="95" cy="250" r="2" fill="none" stroke="currentColor" stroke-width="1"/>
<circle cx="115" cy="250" r="2" fill="none" stroke="currentColor" stroke-width="1"/>
<circle cx="135" cy="250" r="2" fill="none" stroke="currentColor" stroke-width="1"/>
<circle cx="155" cy="250" r="2" fill="none" stroke="currentColor" stroke-width="1"/>
<circle cx="175" cy="250" r="2" fill="none" stroke="currentColor" stroke-width="1"/>
<circle cx="225" cy="250" r="2" fill="none" stroke="currentColor" stroke-width="1"/>
<circle cx="245" cy="250" r="2" fill="none" stroke="currentColor" stroke-width="1"/>
<circle cx="265" cy="250" r="2" fill="none" stroke="currentColor" stroke-width="1"/>
<circle cx="285" cy="250" r="2" fill="none" stroke="currentColor" stroke-width="1"/>
<circle cx="305" cy="250" r="2" fill="none" stroke="currentColor" stroke-width="1"/>
<line x1="200" y1="40" x2="200" y2="258" stroke="currentColor" stroke-width="1" stroke-dasharray="3 4"/>
<path d="M30 96 L95 96" fill="none" stroke="currentColor" stroke-width="2.5" stroke-linejoin="round"/><circle cx="30" cy="96" r="4" fill="currentColor" stroke="currentColor" stroke-width="1.5"/><circle cx="95" cy="96" r="4" fill="currentColor" stroke="currentColor" stroke-width="1.5"/>
<line x1="115" y1="96" x2="115" y2="184" stroke="currentColor" stroke-width="2"/><rect x="109" y="122.0" width="12" height="36" rx="4" fill="none" stroke="currentColor" stroke-width="2"/><line x1="109" y1="130.0" x2="121" y2="130.0" stroke="currentColor" stroke-width="2"/><line x1="109" y1="137.0" x2="121" y2="137.0" stroke="currentColor" stroke-width="2"/><line x1="109" y1="144.0" x2="121" y2="144.0" stroke="currentColor" stroke-width="2"/><circle cx="115" cy="96" r="4" fill="currentColor" stroke="currentColor" stroke-width="1.5"/><circle cx="115" cy="184" r="4" fill="currentColor" stroke="currentColor" stroke-width="1.5"/><text x="104" y="144.0" text-anchor="end" font-size="11" fill="currentColor" font-weight="bold">270 Ω</text>
<line x1="155" y1="184" x2="155" y2="206" stroke="currentColor" stroke-width="2"/><circle cx="169" cy="195.0" r="11" fill="none" stroke="currentColor" stroke-width="2"/><line x1="155" y1="195.0" x2="158" y2="195.0" stroke="currentColor" stroke-width="2"/><circle cx="155" cy="184" r="4" fill="currentColor" stroke="currentColor" stroke-width="1.5"/><circle cx="155" cy="206" r="4" fill="currentColor" stroke="currentColor" stroke-width="1.5"/><text x="185" y="192.0" text-anchor="start" font-size="11" fill="currentColor" font-weight="bold">LED</text><text x="185" y="205.0" text-anchor="start" font-size="9" fill="currentColor">long leg up</text>
<path d="M95 206 L55 206" fill="none" stroke="currentColor" stroke-width="2.5" stroke-linejoin="round"/><circle cx="95" cy="206" r="4" fill="currentColor" stroke="currentColor" stroke-width="1.5"/><circle cx="55" cy="206" r="4" fill="currentColor" stroke="currentColor" stroke-width="1.5"/>
<rect x="90" y="290" width="160" height="36" rx="4" fill="none" stroke="currentColor" stroke-width="2"/>
<text x="170" y="313" text-anchor="middle" font-size="12" fill="currentColor">3 × AA pack, 4.5 V</text>
<path d="M90 300 L30 300 L30 250" fill="none" stroke="currentColor" stroke-width="2.5" stroke-linejoin="round"/>
<text x="98" y="304" text-anchor="start" font-size="13" fill="currentColor">+</text>
<path d="M90 318 L55 318 L55 250" fill="none" stroke="currentColor" stroke-width="2.5" stroke-dasharray="6 3" stroke-linejoin="round"/>
<text x="98" y="322" text-anchor="start" font-size="13" fill="currentColor">−</text>
<circle cx="30" cy="250" r="4" fill="currentColor" stroke="currentColor" stroke-width="1.5"/>
<circle cx="55" cy="250" r="4" fill="currentColor" stroke="currentColor" stroke-width="1.5"/>
</svg>
<figcaption>Project 1: rail, row 3, resistor, row 7, LED, row 8, rail. One loop.</figcaption>
</figure>

In words: the battery's plus wire feeds the plus rail. A jumper takes it to row 3, the resistor carries it to row 7, the LED carries it to row 8, and a second jumper takes it back to the minus rail.

<figure>
<svg viewBox="0 0 360 145" width="100%" style="max-width:440px" role="img" aria-label="Schematic: 4.5 volt battery, 270 ohm resistor and red LED in one loop, 9.6 milliamps">
<line x1="30" y1="40" x2="30" y2="75" stroke="currentColor" stroke-width="2"/>
<line x1="30" y1="85" x2="30" y2="130" stroke="currentColor" stroke-width="2"/>
<line x1="30" y1="130" x2="330" y2="130" stroke="currentColor" stroke-width="2"/>
<line x1="30" y1="40" x2="100" y2="40" stroke="currentColor" stroke-width="2"/>
<rect x="100" y="31" width="50" height="18" rx="1" fill="none" stroke="currentColor" stroke-width="2"/><text x="125" y="25" text-anchor="middle" font-size="11" fill="currentColor">270 Ω</text><text x="125" y="64" text-anchor="middle" font-size="10" fill="currentColor">2.6 V</text>
<line x1="150" y1="40" x2="240" y2="40" stroke="currentColor" stroke-width="2"/>
<path d="M240 29 L240 51 L260 40 Z" fill="none" stroke="currentColor" stroke-width="2"/><line x1="260" y1="29" x2="260" y2="51" stroke="currentColor" stroke-width="2"/><line x1="248" y1="26" x2="256" y2="18" stroke="currentColor" stroke-width="1.2"/><line x1="254" y1="28" x2="262" y2="20" stroke="currentColor" stroke-width="1.2"/><text x="250" y="66" text-anchor="middle" font-size="11" fill="currentColor">red LED</text><text x="250" y="79" text-anchor="middle" font-size="10" fill="currentColor">1.9 V</text>
<line x1="260" y1="40" x2="330" y2="40" stroke="currentColor" stroke-width="2"/>
<line x1="330" y1="40" x2="330" y2="130" stroke="currentColor" stroke-width="2"/>
<line x1="16" y1="75" x2="44" y2="75" stroke="currentColor" stroke-width="2"/>
<line x1="22" y1="85" x2="38" y2="85" stroke="currentColor" stroke-width="4"/>
<text x="48" y="84" text-anchor="start" font-size="11" fill="currentColor">4.5 V</text>
<text x="21" y="72" text-anchor="end" font-size="13" fill="currentColor">+</text>
<text x="190" y="32" text-anchor="middle" font-size="11" fill="currentColor">9.6 mA →</text>
<text x="70" y="56" text-anchor="middle" font-size="11" fill="currentColor">1</text>
<text x="195" y="56" text-anchor="middle" font-size="11" fill="currentColor">2</text>
<text x="300" y="56" text-anchor="middle" font-size="11" fill="currentColor">3</text>
</svg>
<figcaption>The battery's 4.5 V is split: 2.6 V across the resistor and 1.9 V across the LED.</figcaption>
</figure>

In words: this is the same circuit drawn as a schematic, which shows what connects to what and ignores where the holes are.

## The project

You build a "power is on" lamp: one red LED that lights from a battery pack. It is the lamp you would put on any box you make later, so you can see at a glance that it has power.

Done means: the LED is on, and you can say what each of the three bands that set your resistor's value means.

**Parts list**

| Qty | Part | Notes |
|---|---|---|
| 1 | Solderless breadboard | Half size has 30 rows |
| 1 | Holder for 3 AA cells, with leads | Three 1.5 V cells make 4.5 V |
| 3 | AA alkaline cells | |
| 1 | Red 5 mm LED | |
| 1 | 270 Ω resistor, quarter watt | red, violet, brown, gold |
| 2 | Jumper wires | Solid core, 22 AWG |

Use batteries for this course. Keep mains electricity out of it.

## Guess first

1. You push both legs of an LED into holes a3 and c3. Will it light?

<details><summary>Answer</summary>

No. Holes a3 to e3 are one strip of metal, so both legs are on the same piece of metal. The current goes through the metal and skips the LED.

</details>

2. What happens to an LED wired straight to a battery pack with no resistor?

<details><summary>Answer</summary>

Nothing limits the current, so the LED can burn out. Adafruit's guide tried it with a 9 V supply: one blink, then a dead LED.

</details>

## Part 1: The breadboard is already wired inside

<figure>
<svg viewBox="0 0 350 186" width="100%" style="max-width:440px" role="img" aria-label="Breadboard with thick lines showing which holes are joined: five across on each side of the gap, and each power rail top to bottom">
<rect x="14" y="8" width="312" height="170" rx="4" fill="none" stroke="currentColor" stroke-width="1"/>
<text x="30" y="24" text-anchor="middle" font-size="15" fill="currentColor">+</text>
<text x="55" y="24" text-anchor="middle" font-size="15" fill="currentColor">−</text>
<text x="95" y="32" text-anchor="middle" font-size="11" fill="currentColor">a</text>
<text x="115" y="32" text-anchor="middle" font-size="11" fill="currentColor">b</text>
<text x="135" y="32" text-anchor="middle" font-size="11" fill="currentColor">c</text>
<text x="155" y="32" text-anchor="middle" font-size="11" fill="currentColor">d</text>
<text x="175" y="32" text-anchor="middle" font-size="11" fill="currentColor">e</text>
<text x="225" y="32" text-anchor="middle" font-size="11" fill="currentColor">f</text>
<text x="245" y="32" text-anchor="middle" font-size="11" fill="currentColor">g</text>
<text x="265" y="32" text-anchor="middle" font-size="11" fill="currentColor">h</text>
<text x="285" y="32" text-anchor="middle" font-size="11" fill="currentColor">i</text>
<text x="305" y="32" text-anchor="middle" font-size="11" fill="currentColor">j</text>
<text x="75" y="56" text-anchor="middle" font-size="10" fill="currentColor">1</text>
<circle cx="30" cy="52" r="2" fill="none" stroke="currentColor" stroke-width="1"/>
<circle cx="55" cy="52" r="2" fill="none" stroke="currentColor" stroke-width="1"/>
<circle cx="95" cy="52" r="2" fill="none" stroke="currentColor" stroke-width="1"/>
<circle cx="115" cy="52" r="2" fill="none" stroke="currentColor" stroke-width="1"/>
<circle cx="135" cy="52" r="2" fill="none" stroke="currentColor" stroke-width="1"/>
<circle cx="155" cy="52" r="2" fill="none" stroke="currentColor" stroke-width="1"/>
<circle cx="175" cy="52" r="2" fill="none" stroke="currentColor" stroke-width="1"/>
<circle cx="225" cy="52" r="2" fill="none" stroke="currentColor" stroke-width="1"/>
<circle cx="245" cy="52" r="2" fill="none" stroke="currentColor" stroke-width="1"/>
<circle cx="265" cy="52" r="2" fill="none" stroke="currentColor" stroke-width="1"/>
<circle cx="285" cy="52" r="2" fill="none" stroke="currentColor" stroke-width="1"/>
<circle cx="305" cy="52" r="2" fill="none" stroke="currentColor" stroke-width="1"/>
<text x="75" y="78" text-anchor="middle" font-size="10" fill="currentColor">2</text>
<circle cx="30" cy="74" r="2" fill="none" stroke="currentColor" stroke-width="1"/>
<circle cx="55" cy="74" r="2" fill="none" stroke="currentColor" stroke-width="1"/>
<circle cx="95" cy="74" r="2" fill="none" stroke="currentColor" stroke-width="1"/>
<circle cx="115" cy="74" r="2" fill="none" stroke="currentColor" stroke-width="1"/>
<circle cx="135" cy="74" r="2" fill="none" stroke="currentColor" stroke-width="1"/>
<circle cx="155" cy="74" r="2" fill="none" stroke="currentColor" stroke-width="1"/>
<circle cx="175" cy="74" r="2" fill="none" stroke="currentColor" stroke-width="1"/>
<circle cx="225" cy="74" r="2" fill="none" stroke="currentColor" stroke-width="1"/>
<circle cx="245" cy="74" r="2" fill="none" stroke="currentColor" stroke-width="1"/>
<circle cx="265" cy="74" r="2" fill="none" stroke="currentColor" stroke-width="1"/>
<circle cx="285" cy="74" r="2" fill="none" stroke="currentColor" stroke-width="1"/>
<circle cx="305" cy="74" r="2" fill="none" stroke="currentColor" stroke-width="1"/>
<text x="75" y="100" text-anchor="middle" font-size="10" fill="currentColor">3</text>
<circle cx="30" cy="96" r="2" fill="none" stroke="currentColor" stroke-width="1"/>
<circle cx="55" cy="96" r="2" fill="none" stroke="currentColor" stroke-width="1"/>
<circle cx="95" cy="96" r="2" fill="none" stroke="currentColor" stroke-width="1"/>
<circle cx="115" cy="96" r="2" fill="none" stroke="currentColor" stroke-width="1"/>
<circle cx="135" cy="96" r="2" fill="none" stroke="currentColor" stroke-width="1"/>
<circle cx="155" cy="96" r="2" fill="none" stroke="currentColor" stroke-width="1"/>
<circle cx="175" cy="96" r="2" fill="none" stroke="currentColor" stroke-width="1"/>
<circle cx="225" cy="96" r="2" fill="none" stroke="currentColor" stroke-width="1"/>
<circle cx="245" cy="96" r="2" fill="none" stroke="currentColor" stroke-width="1"/>
<circle cx="265" cy="96" r="2" fill="none" stroke="currentColor" stroke-width="1"/>
<circle cx="285" cy="96" r="2" fill="none" stroke="currentColor" stroke-width="1"/>
<circle cx="305" cy="96" r="2" fill="none" stroke="currentColor" stroke-width="1"/>
<text x="75" y="122" text-anchor="middle" font-size="10" fill="currentColor">4</text>
<circle cx="30" cy="118" r="2" fill="none" stroke="currentColor" stroke-width="1"/>
<circle cx="55" cy="118" r="2" fill="none" stroke="currentColor" stroke-width="1"/>
<circle cx="95" cy="118" r="2" fill="none" stroke="currentColor" stroke-width="1"/>
<circle cx="115" cy="118" r="2" fill="none" stroke="currentColor" stroke-width="1"/>
<circle cx="135" cy="118" r="2" fill="none" stroke="currentColor" stroke-width="1"/>
<circle cx="155" cy="118" r="2" fill="none" stroke="currentColor" stroke-width="1"/>
<circle cx="175" cy="118" r="2" fill="none" stroke="currentColor" stroke-width="1"/>
<circle cx="225" cy="118" r="2" fill="none" stroke="currentColor" stroke-width="1"/>
<circle cx="245" cy="118" r="2" fill="none" stroke="currentColor" stroke-width="1"/>
<circle cx="265" cy="118" r="2" fill="none" stroke="currentColor" stroke-width="1"/>
<circle cx="285" cy="118" r="2" fill="none" stroke="currentColor" stroke-width="1"/>
<circle cx="305" cy="118" r="2" fill="none" stroke="currentColor" stroke-width="1"/>
<text x="75" y="144" text-anchor="middle" font-size="10" fill="currentColor">5</text>
<circle cx="30" cy="140" r="2" fill="none" stroke="currentColor" stroke-width="1"/>
<circle cx="55" cy="140" r="2" fill="none" stroke="currentColor" stroke-width="1"/>
<circle cx="95" cy="140" r="2" fill="none" stroke="currentColor" stroke-width="1"/>
<circle cx="115" cy="140" r="2" fill="none" stroke="currentColor" stroke-width="1"/>
<circle cx="135" cy="140" r="2" fill="none" stroke="currentColor" stroke-width="1"/>
<circle cx="155" cy="140" r="2" fill="none" stroke="currentColor" stroke-width="1"/>
<circle cx="175" cy="140" r="2" fill="none" stroke="currentColor" stroke-width="1"/>
<circle cx="225" cy="140" r="2" fill="none" stroke="currentColor" stroke-width="1"/>
<circle cx="245" cy="140" r="2" fill="none" stroke="currentColor" stroke-width="1"/>
<circle cx="265" cy="140" r="2" fill="none" stroke="currentColor" stroke-width="1"/>
<circle cx="285" cy="140" r="2" fill="none" stroke="currentColor" stroke-width="1"/>
<circle cx="305" cy="140" r="2" fill="none" stroke="currentColor" stroke-width="1"/>
<text x="75" y="166" text-anchor="middle" font-size="10" fill="currentColor">6</text>
<circle cx="30" cy="162" r="2" fill="none" stroke="currentColor" stroke-width="1"/>
<circle cx="55" cy="162" r="2" fill="none" stroke="currentColor" stroke-width="1"/>
<circle cx="95" cy="162" r="2" fill="none" stroke="currentColor" stroke-width="1"/>
<circle cx="115" cy="162" r="2" fill="none" stroke="currentColor" stroke-width="1"/>
<circle cx="135" cy="162" r="2" fill="none" stroke="currentColor" stroke-width="1"/>
<circle cx="155" cy="162" r="2" fill="none" stroke="currentColor" stroke-width="1"/>
<circle cx="175" cy="162" r="2" fill="none" stroke="currentColor" stroke-width="1"/>
<circle cx="225" cy="162" r="2" fill="none" stroke="currentColor" stroke-width="1"/>
<circle cx="245" cy="162" r="2" fill="none" stroke="currentColor" stroke-width="1"/>
<circle cx="265" cy="162" r="2" fill="none" stroke="currentColor" stroke-width="1"/>
<circle cx="285" cy="162" r="2" fill="none" stroke="currentColor" stroke-width="1"/>
<circle cx="305" cy="162" r="2" fill="none" stroke="currentColor" stroke-width="1"/>
<line x1="200" y1="40" x2="200" y2="170" stroke="currentColor" stroke-width="1" stroke-dasharray="3 4"/>
<line x1="95" y1="52" x2="175" y2="52" stroke="currentColor" stroke-width="6"/>
<line x1="225" y1="52" x2="305" y2="52" stroke="currentColor" stroke-width="6"/>
<line x1="95" y1="74" x2="175" y2="74" stroke="currentColor" stroke-width="6"/>
<line x1="225" y1="74" x2="305" y2="74" stroke="currentColor" stroke-width="6"/>
<line x1="95" y1="96" x2="175" y2="96" stroke="currentColor" stroke-width="6"/>
<line x1="225" y1="96" x2="305" y2="96" stroke="currentColor" stroke-width="6"/>
<line x1="95" y1="118" x2="175" y2="118" stroke="currentColor" stroke-width="6"/>
<line x1="225" y1="118" x2="305" y2="118" stroke="currentColor" stroke-width="6"/>
<line x1="95" y1="140" x2="175" y2="140" stroke="currentColor" stroke-width="6"/>
<line x1="225" y1="140" x2="305" y2="140" stroke="currentColor" stroke-width="6"/>
<line x1="95" y1="162" x2="175" y2="162" stroke="currentColor" stroke-width="6"/>
<line x1="225" y1="162" x2="305" y2="162" stroke="currentColor" stroke-width="6"/>
<line x1="30" y1="52" x2="30" y2="162" stroke="currentColor" stroke-width="6"/>
<line x1="55" y1="52" x2="55" y2="162" stroke="currentColor" stroke-width="6"/>
</svg>
<figcaption>Thick lines are metal. Five holes across are joined, the middle gap is not, and each rail runs lengthwise.</figcaption>
</figure>

In words: thick lines mark the metal clips you cannot see.

Sitting one. No power yet.

Holes are 2.54 mm apart. Under each half row is one metal clip with five holes: a to e, or f to j.

The gap down the middle breaks the row. Row 3 on the left and row 3 on the right are strangers.

The two long rails by the + and − marks run lengthwise. You feed power into them once and tap it anywhere.

**Where it fails.** Some long boards split each rail halfway down. Look for a break in the printed stripe. If your lamp works at one end of the board and not the other, bridge the break with a jumper.

**One rule to build by:** the two legs of a part go in two *different* rows. Both legs in one half row means the part is skipped.

**Check:** build nothing yet. Put your finger on a hole that is joined to c8. Now one that looks close to c8 and is not joined.

<details><summary>Answer</summary>

Joined: a8, b8, d8 or e8. Not joined: f8 (across the gap) or c9 (next row).

</details>

## Part 2: The resistor sets the current

<figure>
<svg viewBox="0 0 360 145" width="100%" style="max-width:440px" role="img" aria-label="Schematic: 4.5 volt battery, 270 ohm resistor and red LED in one loop, 9.6 milliamps">
<line x1="30" y1="40" x2="30" y2="75" stroke="currentColor" stroke-width="2"/>
<line x1="30" y1="85" x2="30" y2="130" stroke="currentColor" stroke-width="2"/>
<line x1="30" y1="130" x2="330" y2="130" stroke="currentColor" stroke-width="2"/>
<line x1="30" y1="40" x2="100" y2="40" stroke="currentColor" stroke-width="2"/>
<rect x="100" y="31" width="50" height="18" rx="1" fill="none" stroke="currentColor" stroke-width="2"/><text x="125" y="25" text-anchor="middle" font-size="11" fill="currentColor">270 Ω</text><text x="125" y="64" text-anchor="middle" font-size="10" fill="currentColor">2.6 V</text>
<line x1="150" y1="40" x2="240" y2="40" stroke="currentColor" stroke-width="2"/>
<path d="M240 29 L240 51 L260 40 Z" fill="none" stroke="currentColor" stroke-width="2"/><line x1="260" y1="29" x2="260" y2="51" stroke="currentColor" stroke-width="2"/><line x1="248" y1="26" x2="256" y2="18" stroke="currentColor" stroke-width="1.2"/><line x1="254" y1="28" x2="262" y2="20" stroke="currentColor" stroke-width="1.2"/><text x="250" y="66" text-anchor="middle" font-size="11" fill="currentColor">red LED</text><text x="250" y="79" text-anchor="middle" font-size="10" fill="currentColor">1.9 V</text>
<line x1="260" y1="40" x2="330" y2="40" stroke="currentColor" stroke-width="2"/>
<line x1="330" y1="40" x2="330" y2="130" stroke="currentColor" stroke-width="2"/>
<line x1="16" y1="75" x2="44" y2="75" stroke="currentColor" stroke-width="2"/>
<line x1="22" y1="85" x2="38" y2="85" stroke="currentColor" stroke-width="4"/>
<text x="48" y="84" text-anchor="start" font-size="11" fill="currentColor">4.5 V</text>
<text x="21" y="72" text-anchor="end" font-size="13" fill="currentColor">+</text>
<text x="190" y="32" text-anchor="middle" font-size="11" fill="currentColor">9.6 mA →</text>
<text x="70" y="56" text-anchor="middle" font-size="11" fill="currentColor">1</text>
<text x="195" y="56" text-anchor="middle" font-size="11" fill="currentColor">2</text>
<text x="300" y="56" text-anchor="middle" font-size="11" fill="currentColor">3</text>
</svg>
<figcaption>The battery's 4.5 V is split: 2.6 V across the resistor and 1.9 V across the LED.</figcaption>
</figure>

In words: one loop, so the same 9.6 mA goes through the resistor and the LED.

Sitting two. Paper and calculator.

An LED does not hold back current well by itself. The resistor does that job. Without it the LED can die.

Three units come up. Volts (V) is the push. Amps (A) is how much flows, and 1 A is 1000 mA. Ohms (Ω) is how hard a part resists the flow.

You need three numbers.

**Supply voltage.** Your pack: 4.5 V.

**Forward voltage.** The volts the LED uses up while lit. For Kingbright's red WP7113ID it is 1.9 V typical and 2.3 V at most, measured at 10 mA. Your LED's datasheet may differ a little.

**Current.** How much you want to flow. This LED's limit is 30 mA. Pick 10 mA, which leaves plenty of room.

Now two steps.

1. Volts left for the resistor: 4.5 − 1.9 = 2.6 V.
2. Ohm's law, R = V ÷ I: 2.6 ÷ 0.010 = 260 Ω.

Shops stock set values. Near 260 you find 220, 270 and 330. Round **up**, because more resistance means less current. You get **270 Ω**.

Check your choice: 2.6 ÷ 270 = 0.0096 A, which is 9.6 mA.

| Resistor | Current with a 1.9 V LED | What you see |
|---|---|---|
| 270 Ω | 9.6 mA | The project value |
| 330 Ω | 7.9 mA | A bit less |
| 1 kΩ | 2.6 mA | Clearly dimmer |

**Fresh cells.** New AA cells read above 1.5 V. At 1.588 V each, a figure from Adafruit's meter guide, the pack is 4.76 V and your 270 Ω passes about 10.6 mA. Still safe.

**Heat.** The resistor turns 2.6 V × 9.6 mA = 25 mW into heat. A quarter watt part takes 250 mW, so it stays cool.

**Check:** you swap to a 9 V supply and keep a 1.9 V LED at 10 mA. Which resistor do you fetch: 270, 680 or 820 Ω?

<details><summary>Answer</summary>

(9 − 1.9) ÷ 0.010 = 710 Ω. Round up to 820 Ω. 680 is just under 710, so it lets through a little more than you planned (10.4 mA). The 270 Ω would pass 26 mA, close to the 30 mA limit.

</details>

## Part 3: Read the bands, then plug it in

<figure>
<svg viewBox="0 0 360 150" width="100%" style="max-width:440px" role="img" aria-label="A resistor with bands red, violet, brown and gold, read as 270 ohms plus or minus 5 percent">
<rect x="60" y="30" width="240" height="50" rx="14" fill="none" stroke="currentColor" stroke-width="2"/>
<line x1="10" y1="55" x2="60" y2="55" stroke="currentColor" stroke-width="2"/>
<line x1="300" y1="55" x2="350" y2="55" stroke="currentColor" stroke-width="2"/>
<rect x="90" y="30" width="14" height="50" rx="0" fill="none" stroke="currentColor" stroke-width="1.5"/>
<text x="97" y="100" text-anchor="middle" font-size="12" fill="currentColor">red</text>
<text x="97" y="116" text-anchor="middle" font-size="13" fill="currentColor">2</text>
<rect x="120" y="30" width="14" height="50" rx="0" fill="none" stroke="currentColor" stroke-width="1.5"/>
<text x="122" y="100" text-anchor="middle" font-size="12" fill="currentColor">violet</text>
<text x="122" y="116" text-anchor="middle" font-size="13" fill="currentColor">7</text>
<rect x="150" y="30" width="14" height="50" rx="0" fill="none" stroke="currentColor" stroke-width="1.5"/>
<text x="164" y="100" text-anchor="middle" font-size="12" fill="currentColor">brown</text>
<text x="164" y="116" text-anchor="middle" font-size="13" fill="currentColor">×10</text>
<rect x="250" y="30" width="14" height="50" rx="0" fill="none" stroke="currentColor" stroke-width="1.5"/>
<text x="257" y="100" text-anchor="middle" font-size="12" fill="currentColor">gold</text>
<text x="257" y="116" text-anchor="middle" font-size="13" fill="currentColor">±5%</text>
<text x="180" y="20" text-anchor="middle" font-size="11" fill="currentColor">read from the end far from gold</text>
<text x="180" y="140" text-anchor="middle" font-size="11" fill="currentColor">2, 7, then one zero = 270 Ω</text>
</svg>
<figcaption>Two digit bands, one multiplier band, one tolerance band.</figcaption>
</figure>

In words: red is 2, violet is 7, brown means add one zero, gold means within 5 percent.

<figure>
<svg viewBox="0 0 300 170" width="100%" style="max-width:360px" role="img" aria-label="A red LED with one long leg, the anode, going to plus and one short leg, the cathode, going to minus. The rim has a flat side by the short leg">
<path d="M110 80 L110 45 Q150 0 190 45 L190 80" fill="none" stroke="currentColor" stroke-width="2" stroke-linejoin="round"/>
<path d="M104 80 L196 80" fill="none" stroke="currentColor" stroke-width="3" stroke-linejoin="round"/>
<line x1="130" y1="80" x2="130" y2="160" stroke="currentColor" stroke-width="3"/>
<line x1="170" y1="80" x2="170" y2="135" stroke="currentColor" stroke-width="3"/>
<text x="122" y="150" text-anchor="end" font-size="11" fill="currentColor">long leg = plus</text>
<text x="178" y="130" text-anchor="start" font-size="11" fill="currentColor">short leg = minus</text>
<text x="200" y="60" text-anchor="start" font-size="11" fill="currentColor">flat rim side</text>
</svg>
<figcaption>Long leg toward plus. If the legs were trimmed, look for the flat side on the minus side.</figcaption>
</figure>

In words: the long leg goes toward plus.

Sitting three. This is the fun one.

| Colour | Digit | Colour | Digit |
|---|---|---|---|
| Black | 0 | Green | 5 |
| Brown | 1 | Blue | 6 |
| Red | 2 | Violet | 7 |
| Orange | 3 | Grey | 8 |
| Yellow | 4 | White | 9 |

Band 1 and band 2 are digits. Band 3 says how many zeros to add. Band 4 is the tolerance: gold is ±5%, silver ±10%, brown ±1%.

Hold the resistor with the gold band on the right and read from the left.

So a gold 270 Ω part can really be anything from 256.5 to 283.5 Ω. That is fine here.

A resistor works either way round. An LED does not.

**Build it.** Keep the battery holder empty until step 6.

1. Holder's red lead into any hole of the + rail, black lead into any hole of the − rail.
2. Jumper: + rail to **a3**.
3. Resistor: **b3** to **b7**.
4. LED long leg in **d7**.
5. LED short leg in **d8**. Then a jumper from **a8** to the − rail.
6. Put in the cells.

**Fault finding**

| What you see | Likely cause | Fix |
|---|---|---|
| Dark | LED backwards | Swap its two legs |
| Dark | A leg one row off | Count rows against the drawing |
| Dark | Holder leads not gripping | Stranded leads bend; reseat them or use a holder with pin ends |
| Dark | Split rail | Bridge the break |
| Very dim | 10 kΩ picked by mistake (brown, black, orange) | Swap for 270 Ω |
| Cells warm | Rails joined by a wire | Pull a cell out at once, then find the wire |

A backwards LED here comes to no harm: it is rated for 5 V in reverse and your pack is below that.

**Check:** break it on purpose. Turn the LED around, predict, then power it. Put it back.

<details><summary>Answer</summary>

It stays dark, because an LED passes current one way only. Turned back, it lights again. You now know what that fault looks like.

</details>

## The whole again

<figure>
<svg viewBox="0 0 350 340" width="100%" style="max-width:440px" role="img" aria-label="Wiring diagram: jumper from plus rail to a3, 270 ohm resistor from b3 to b7, LED long leg in d7 and short leg in d8, jumper from a8 to minus rail, battery on the rails">
<rect x="14" y="8" width="312" height="258" rx="4" fill="none" stroke="currentColor" stroke-width="1"/>
<text x="30" y="24" text-anchor="middle" font-size="15" fill="currentColor">+</text>
<text x="55" y="24" text-anchor="middle" font-size="15" fill="currentColor">−</text>
<text x="95" y="32" text-anchor="middle" font-size="11" fill="currentColor">a</text>
<text x="115" y="32" text-anchor="middle" font-size="11" fill="currentColor">b</text>
<text x="135" y="32" text-anchor="middle" font-size="11" fill="currentColor">c</text>
<text x="155" y="32" text-anchor="middle" font-size="11" fill="currentColor">d</text>
<text x="175" y="32" text-anchor="middle" font-size="11" fill="currentColor">e</text>
<text x="225" y="32" text-anchor="middle" font-size="11" fill="currentColor">f</text>
<text x="245" y="32" text-anchor="middle" font-size="11" fill="currentColor">g</text>
<text x="265" y="32" text-anchor="middle" font-size="11" fill="currentColor">h</text>
<text x="285" y="32" text-anchor="middle" font-size="11" fill="currentColor">i</text>
<text x="305" y="32" text-anchor="middle" font-size="11" fill="currentColor">j</text>
<text x="75" y="56" text-anchor="middle" font-size="10" fill="currentColor">1</text>
<circle cx="30" cy="52" r="2" fill="none" stroke="currentColor" stroke-width="1"/>
<circle cx="55" cy="52" r="2" fill="none" stroke="currentColor" stroke-width="1"/>
<circle cx="95" cy="52" r="2" fill="none" stroke="currentColor" stroke-width="1"/>
<circle cx="115" cy="52" r="2" fill="none" stroke="currentColor" stroke-width="1"/>
<circle cx="135" cy="52" r="2" fill="none" stroke="currentColor" stroke-width="1"/>
<circle cx="155" cy="52" r="2" fill="none" stroke="currentColor" stroke-width="1"/>
<circle cx="175" cy="52" r="2" fill="none" stroke="currentColor" stroke-width="1"/>
<circle cx="225" cy="52" r="2" fill="none" stroke="currentColor" stroke-width="1"/>
<circle cx="245" cy="52" r="2" fill="none" stroke="currentColor" stroke-width="1"/>
<circle cx="265" cy="52" r="2" fill="none" stroke="currentColor" stroke-width="1"/>
<circle cx="285" cy="52" r="2" fill="none" stroke="currentColor" stroke-width="1"/>
<circle cx="305" cy="52" r="2" fill="none" stroke="currentColor" stroke-width="1"/>
<text x="75" y="78" text-anchor="middle" font-size="10" fill="currentColor">2</text>
<circle cx="30" cy="74" r="2" fill="none" stroke="currentColor" stroke-width="1"/>
<circle cx="55" cy="74" r="2" fill="none" stroke="currentColor" stroke-width="1"/>
<circle cx="95" cy="74" r="2" fill="none" stroke="currentColor" stroke-width="1"/>
<circle cx="115" cy="74" r="2" fill="none" stroke="currentColor" stroke-width="1"/>
<circle cx="135" cy="74" r="2" fill="none" stroke="currentColor" stroke-width="1"/>
<circle cx="155" cy="74" r="2" fill="none" stroke="currentColor" stroke-width="1"/>
<circle cx="175" cy="74" r="2" fill="none" stroke="currentColor" stroke-width="1"/>
<circle cx="225" cy="74" r="2" fill="none" stroke="currentColor" stroke-width="1"/>
<circle cx="245" cy="74" r="2" fill="none" stroke="currentColor" stroke-width="1"/>
<circle cx="265" cy="74" r="2" fill="none" stroke="currentColor" stroke-width="1"/>
<circle cx="285" cy="74" r="2" fill="none" stroke="currentColor" stroke-width="1"/>
<circle cx="305" cy="74" r="2" fill="none" stroke="currentColor" stroke-width="1"/>
<text x="75" y="100" text-anchor="middle" font-size="10" fill="currentColor">3</text>
<circle cx="30" cy="96" r="2" fill="none" stroke="currentColor" stroke-width="1"/>
<circle cx="55" cy="96" r="2" fill="none" stroke="currentColor" stroke-width="1"/>
<circle cx="95" cy="96" r="2" fill="none" stroke="currentColor" stroke-width="1"/>
<circle cx="115" cy="96" r="2" fill="none" stroke="currentColor" stroke-width="1"/>
<circle cx="135" cy="96" r="2" fill="none" stroke="currentColor" stroke-width="1"/>
<circle cx="155" cy="96" r="2" fill="none" stroke="currentColor" stroke-width="1"/>
<circle cx="175" cy="96" r="2" fill="none" stroke="currentColor" stroke-width="1"/>
<circle cx="225" cy="96" r="2" fill="none" stroke="currentColor" stroke-width="1"/>
<circle cx="245" cy="96" r="2" fill="none" stroke="currentColor" stroke-width="1"/>
<circle cx="265" cy="96" r="2" fill="none" stroke="currentColor" stroke-width="1"/>
<circle cx="285" cy="96" r="2" fill="none" stroke="currentColor" stroke-width="1"/>
<circle cx="305" cy="96" r="2" fill="none" stroke="currentColor" stroke-width="1"/>
<text x="75" y="122" text-anchor="middle" font-size="10" fill="currentColor">4</text>
<circle cx="30" cy="118" r="2" fill="none" stroke="currentColor" stroke-width="1"/>
<circle cx="55" cy="118" r="2" fill="none" stroke="currentColor" stroke-width="1"/>
<circle cx="95" cy="118" r="2" fill="none" stroke="currentColor" stroke-width="1"/>
<circle cx="115" cy="118" r="2" fill="none" stroke="currentColor" stroke-width="1"/>
<circle cx="135" cy="118" r="2" fill="none" stroke="currentColor" stroke-width="1"/>
<circle cx="155" cy="118" r="2" fill="none" stroke="currentColor" stroke-width="1"/>
<circle cx="175" cy="118" r="2" fill="none" stroke="currentColor" stroke-width="1"/>
<circle cx="225" cy="118" r="2" fill="none" stroke="currentColor" stroke-width="1"/>
<circle cx="245" cy="118" r="2" fill="none" stroke="currentColor" stroke-width="1"/>
<circle cx="265" cy="118" r="2" fill="none" stroke="currentColor" stroke-width="1"/>
<circle cx="285" cy="118" r="2" fill="none" stroke="currentColor" stroke-width="1"/>
<circle cx="305" cy="118" r="2" fill="none" stroke="currentColor" stroke-width="1"/>
<text x="75" y="144" text-anchor="middle" font-size="10" fill="currentColor">5</text>
<circle cx="30" cy="140" r="2" fill="none" stroke="currentColor" stroke-width="1"/>
<circle cx="55" cy="140" r="2" fill="none" stroke="currentColor" stroke-width="1"/>
<circle cx="95" cy="140" r="2" fill="none" stroke="currentColor" stroke-width="1"/>
<circle cx="115" cy="140" r="2" fill="none" stroke="currentColor" stroke-width="1"/>
<circle cx="135" cy="140" r="2" fill="none" stroke="currentColor" stroke-width="1"/>
<circle cx="155" cy="140" r="2" fill="none" stroke="currentColor" stroke-width="1"/>
<circle cx="175" cy="140" r="2" fill="none" stroke="currentColor" stroke-width="1"/>
<circle cx="225" cy="140" r="2" fill="none" stroke="currentColor" stroke-width="1"/>
<circle cx="245" cy="140" r="2" fill="none" stroke="currentColor" stroke-width="1"/>
<circle cx="265" cy="140" r="2" fill="none" stroke="currentColor" stroke-width="1"/>
<circle cx="285" cy="140" r="2" fill="none" stroke="currentColor" stroke-width="1"/>
<circle cx="305" cy="140" r="2" fill="none" stroke="currentColor" stroke-width="1"/>
<text x="75" y="166" text-anchor="middle" font-size="10" fill="currentColor">6</text>
<circle cx="30" cy="162" r="2" fill="none" stroke="currentColor" stroke-width="1"/>
<circle cx="55" cy="162" r="2" fill="none" stroke="currentColor" stroke-width="1"/>
<circle cx="95" cy="162" r="2" fill="none" stroke="currentColor" stroke-width="1"/>
<circle cx="115" cy="162" r="2" fill="none" stroke="currentColor" stroke-width="1"/>
<circle cx="135" cy="162" r="2" fill="none" stroke="currentColor" stroke-width="1"/>
<circle cx="155" cy="162" r="2" fill="none" stroke="currentColor" stroke-width="1"/>
<circle cx="175" cy="162" r="2" fill="none" stroke="currentColor" stroke-width="1"/>
<circle cx="225" cy="162" r="2" fill="none" stroke="currentColor" stroke-width="1"/>
<circle cx="245" cy="162" r="2" fill="none" stroke="currentColor" stroke-width="1"/>
<circle cx="265" cy="162" r="2" fill="none" stroke="currentColor" stroke-width="1"/>
<circle cx="285" cy="162" r="2" fill="none" stroke="currentColor" stroke-width="1"/>
<circle cx="305" cy="162" r="2" fill="none" stroke="currentColor" stroke-width="1"/>
<text x="75" y="188" text-anchor="middle" font-size="10" fill="currentColor">7</text>
<circle cx="30" cy="184" r="2" fill="none" stroke="currentColor" stroke-width="1"/>
<circle cx="55" cy="184" r="2" fill="none" stroke="currentColor" stroke-width="1"/>
<circle cx="95" cy="184" r="2" fill="none" stroke="currentColor" stroke-width="1"/>
<circle cx="115" cy="184" r="2" fill="none" stroke="currentColor" stroke-width="1"/>
<circle cx="135" cy="184" r="2" fill="none" stroke="currentColor" stroke-width="1"/>
<circle cx="155" cy="184" r="2" fill="none" stroke="currentColor" stroke-width="1"/>
<circle cx="175" cy="184" r="2" fill="none" stroke="currentColor" stroke-width="1"/>
<circle cx="225" cy="184" r="2" fill="none" stroke="currentColor" stroke-width="1"/>
<circle cx="245" cy="184" r="2" fill="none" stroke="currentColor" stroke-width="1"/>
<circle cx="265" cy="184" r="2" fill="none" stroke="currentColor" stroke-width="1"/>
<circle cx="285" cy="184" r="2" fill="none" stroke="currentColor" stroke-width="1"/>
<circle cx="305" cy="184" r="2" fill="none" stroke="currentColor" stroke-width="1"/>
<text x="75" y="210" text-anchor="middle" font-size="10" fill="currentColor">8</text>
<circle cx="30" cy="206" r="2" fill="none" stroke="currentColor" stroke-width="1"/>
<circle cx="55" cy="206" r="2" fill="none" stroke="currentColor" stroke-width="1"/>
<circle cx="95" cy="206" r="2" fill="none" stroke="currentColor" stroke-width="1"/>
<circle cx="115" cy="206" r="2" fill="none" stroke="currentColor" stroke-width="1"/>
<circle cx="135" cy="206" r="2" fill="none" stroke="currentColor" stroke-width="1"/>
<circle cx="155" cy="206" r="2" fill="none" stroke="currentColor" stroke-width="1"/>
<circle cx="175" cy="206" r="2" fill="none" stroke="currentColor" stroke-width="1"/>
<circle cx="225" cy="206" r="2" fill="none" stroke="currentColor" stroke-width="1"/>
<circle cx="245" cy="206" r="2" fill="none" stroke="currentColor" stroke-width="1"/>
<circle cx="265" cy="206" r="2" fill="none" stroke="currentColor" stroke-width="1"/>
<circle cx="285" cy="206" r="2" fill="none" stroke="currentColor" stroke-width="1"/>
<circle cx="305" cy="206" r="2" fill="none" stroke="currentColor" stroke-width="1"/>
<text x="75" y="232" text-anchor="middle" font-size="10" fill="currentColor">9</text>
<circle cx="30" cy="228" r="2" fill="none" stroke="currentColor" stroke-width="1"/>
<circle cx="55" cy="228" r="2" fill="none" stroke="currentColor" stroke-width="1"/>
<circle cx="95" cy="228" r="2" fill="none" stroke="currentColor" stroke-width="1"/>
<circle cx="115" cy="228" r="2" fill="none" stroke="currentColor" stroke-width="1"/>
<circle cx="135" cy="228" r="2" fill="none" stroke="currentColor" stroke-width="1"/>
<circle cx="155" cy="228" r="2" fill="none" stroke="currentColor" stroke-width="1"/>
<circle cx="175" cy="228" r="2" fill="none" stroke="currentColor" stroke-width="1"/>
<circle cx="225" cy="228" r="2" fill="none" stroke="currentColor" stroke-width="1"/>
<circle cx="245" cy="228" r="2" fill="none" stroke="currentColor" stroke-width="1"/>
<circle cx="265" cy="228" r="2" fill="none" stroke="currentColor" stroke-width="1"/>
<circle cx="285" cy="228" r="2" fill="none" stroke="currentColor" stroke-width="1"/>
<circle cx="305" cy="228" r="2" fill="none" stroke="currentColor" stroke-width="1"/>
<text x="75" y="254" text-anchor="middle" font-size="10" fill="currentColor">10</text>
<circle cx="30" cy="250" r="2" fill="none" stroke="currentColor" stroke-width="1"/>
<circle cx="55" cy="250" r="2" fill="none" stroke="currentColor" stroke-width="1"/>
<circle cx="95" cy="250" r="2" fill="none" stroke="currentColor" stroke-width="1"/>
<circle cx="115" cy="250" r="2" fill="none" stroke="currentColor" stroke-width="1"/>
<circle cx="135" cy="250" r="2" fill="none" stroke="currentColor" stroke-width="1"/>
<circle cx="155" cy="250" r="2" fill="none" stroke="currentColor" stroke-width="1"/>
<circle cx="175" cy="250" r="2" fill="none" stroke="currentColor" stroke-width="1"/>
<circle cx="225" cy="250" r="2" fill="none" stroke="currentColor" stroke-width="1"/>
<circle cx="245" cy="250" r="2" fill="none" stroke="currentColor" stroke-width="1"/>
<circle cx="265" cy="250" r="2" fill="none" stroke="currentColor" stroke-width="1"/>
<circle cx="285" cy="250" r="2" fill="none" stroke="currentColor" stroke-width="1"/>
<circle cx="305" cy="250" r="2" fill="none" stroke="currentColor" stroke-width="1"/>
<line x1="200" y1="40" x2="200" y2="258" stroke="currentColor" stroke-width="1" stroke-dasharray="3 4"/>
<path d="M30 96 L95 96" fill="none" stroke="currentColor" stroke-width="2.5" stroke-linejoin="round"/><circle cx="30" cy="96" r="4" fill="currentColor" stroke="currentColor" stroke-width="1.5"/><circle cx="95" cy="96" r="4" fill="currentColor" stroke="currentColor" stroke-width="1.5"/>
<line x1="115" y1="96" x2="115" y2="184" stroke="currentColor" stroke-width="2"/><rect x="109" y="122.0" width="12" height="36" rx="4" fill="none" stroke="currentColor" stroke-width="2"/><line x1="109" y1="130.0" x2="121" y2="130.0" stroke="currentColor" stroke-width="2"/><line x1="109" y1="137.0" x2="121" y2="137.0" stroke="currentColor" stroke-width="2"/><line x1="109" y1="144.0" x2="121" y2="144.0" stroke="currentColor" stroke-width="2"/><circle cx="115" cy="96" r="4" fill="currentColor" stroke="currentColor" stroke-width="1.5"/><circle cx="115" cy="184" r="4" fill="currentColor" stroke="currentColor" stroke-width="1.5"/><text x="104" y="144.0" text-anchor="end" font-size="11" fill="currentColor" font-weight="bold">270 Ω</text>
<line x1="155" y1="184" x2="155" y2="206" stroke="currentColor" stroke-width="2"/><circle cx="169" cy="195.0" r="11" fill="none" stroke="currentColor" stroke-width="2"/><line x1="155" y1="195.0" x2="158" y2="195.0" stroke="currentColor" stroke-width="2"/><circle cx="155" cy="184" r="4" fill="currentColor" stroke="currentColor" stroke-width="1.5"/><circle cx="155" cy="206" r="4" fill="currentColor" stroke="currentColor" stroke-width="1.5"/><text x="185" y="192.0" text-anchor="start" font-size="11" fill="currentColor" font-weight="bold">LED</text><text x="185" y="205.0" text-anchor="start" font-size="9" fill="currentColor">long leg up</text>
<path d="M95 206 L55 206" fill="none" stroke="currentColor" stroke-width="2.5" stroke-linejoin="round"/><circle cx="95" cy="206" r="4" fill="currentColor" stroke="currentColor" stroke-width="1.5"/><circle cx="55" cy="206" r="4" fill="currentColor" stroke="currentColor" stroke-width="1.5"/>
<rect x="90" y="290" width="160" height="36" rx="4" fill="none" stroke="currentColor" stroke-width="2"/>
<text x="170" y="313" text-anchor="middle" font-size="12" fill="currentColor">3 × AA pack, 4.5 V</text>
<path d="M90 300 L30 300 L30 250" fill="none" stroke="currentColor" stroke-width="2.5" stroke-linejoin="round"/>
<text x="98" y="304" text-anchor="start" font-size="13" fill="currentColor">+</text>
<path d="M90 318 L55 318 L55 250" fill="none" stroke="currentColor" stroke-width="2.5" stroke-dasharray="6 3" stroke-linejoin="round"/>
<text x="98" y="322" text-anchor="start" font-size="13" fill="currentColor">−</text>
<circle cx="30" cy="250" r="4" fill="currentColor" stroke="currentColor" stroke-width="1.5"/>
<circle cx="55" cy="250" r="4" fill="currentColor" stroke="currentColor" stroke-width="1.5"/>
</svg>
<figcaption>Project 1: rail, row 3, resistor, row 7, LED, row 8, rail. One loop.</figcaption>
</figure>

In words: follow one loop. Pack plus, + rail, jumper to row 3, through 270 Ω to row 7, through the LED to row 8, jumper to the − rail, pack minus. A break anywhere in that loop puts the light out.

## Project finish

Pull every part out. Close the chapter. Rebuild the lamp from memory using only the parts list.

It passes when the LED lights on your first or second try and you can read your resistor aloud: "red, violet, brown: two, seven, one zero."

## Chapter quiz

1. Which holes share metal with f12?
2. Read these bands: orange, orange, brown, gold.
3. A blue LED drops 3.2 V. Supply 4.5 V, target 10 mA. What value from the set 100, 150, 270 Ω?
4. Your LED is dark. Name three things to look at, in order.
5. A resistor is brown, black, red. A friend calls it 100 Ω. Right?
6. Explain to a friend why 270 Ω and not 260 Ω.

<details><summary>Answers</summary>

1. g12, h12, i12 and j12. The gap cuts it off from a12 to e12.
2. 3, 3, one zero: 330 Ω, ±5%.
3. (4.5 − 3.2) ÷ 0.010 = 130 Ω. Round up to 150 Ω. 100 Ω would pass 13 mA.
4. LED direction, then row numbers leg by leg, then whether power reaches the rails.
5. No. Brown 1, black 0, red means two zeros: 1000 Ω, or 1 kΩ. 100 Ω is brown, black, brown.
6. 260 Ω is what the sum gives, but 270 is a stocked value just above it. Rounding up keeps the current a touch under the target.

</details>
