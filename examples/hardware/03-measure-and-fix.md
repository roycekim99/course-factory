# Chapter 3: Measure it and find the fault

After this chapter you can read volts, ohms and milliamps on your own circuit. When a lamp stays dark, you can find the broken spot in a few minutes without pulling everything apart.

Three sittings of about 20 minutes.

## The whole picture

<figure>
<svg viewBox="0 0 350 340" width="100%" style="max-width:440px" role="img" aria-label="The chapter 1 lamp with four test points: the plus rail, row 3, row 7 and row 8. Black probe stays on the minus rail">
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
<circle cx="30" cy="52" r="5" fill="none" stroke="currentColor" stroke-width="2"/><line x1="35" y1="52" x2="66" y2="52" stroke="currentColor" stroke-width="1"/><circle cx="75" cy="52" r="9" fill="none" stroke="currentColor" stroke-width="2"/><text x="75" y="56" text-anchor="middle" font-size="11" fill="currentColor">1</text>
<circle cx="175" cy="96" r="5" fill="none" stroke="currentColor" stroke-width="2"/><line x1="180" y1="96" x2="188" y2="96" stroke="currentColor" stroke-width="1"/><circle cx="197" cy="96" r="9" fill="none" stroke="currentColor" stroke-width="2"/><text x="197" y="100" text-anchor="middle" font-size="11" fill="currentColor">2</text>
<circle cx="175" cy="184" r="5" fill="none" stroke="currentColor" stroke-width="2"/><line x1="180" y1="184" x2="211" y2="184" stroke="currentColor" stroke-width="1"/><circle cx="220" cy="184" r="9" fill="none" stroke="currentColor" stroke-width="2"/><text x="220" y="188" text-anchor="middle" font-size="11" fill="currentColor">3</text>
<circle cx="135" cy="206" r="5" fill="none" stroke="currentColor" stroke-width="2"/><line x1="140" y1="206" x2="104" y2="206" stroke="currentColor" stroke-width="1"/><circle cx="113" cy="206" r="9" fill="none" stroke="currentColor" stroke-width="2"/><text x="113" y="210" text-anchor="middle" font-size="11" fill="currentColor">4</text>
<rect x="90" y="290" width="160" height="36" rx="4" fill="none" stroke="currentColor" stroke-width="2"/>
<text x="170" y="313" text-anchor="middle" font-size="12" fill="currentColor">3 × AA pack, 4.5 V</text>
<path d="M90 300 L30 300 L30 250" fill="none" stroke="currentColor" stroke-width="2.5" stroke-linejoin="round"/>
<text x="98" y="304" text-anchor="start" font-size="13" fill="currentColor">+</text>
<path d="M90 318 L55 318 L55 250" fill="none" stroke="currentColor" stroke-width="2.5" stroke-dasharray="6 3" stroke-linejoin="round"/>
<text x="98" y="322" text-anchor="start" font-size="13" fill="currentColor">−</text>
<circle cx="30" cy="250" r="4" fill="currentColor" stroke="currentColor" stroke-width="1.5"/>
<circle cx="55" cy="250" r="4" fill="currentColor" stroke="currentColor" stroke-width="1.5"/>
</svg>
<figcaption>Black probe stays on the − rail. Red probe hops 1, 2, 3, 4.</figcaption>
</figure>

In words: clip or hold the black probe on the − rail. Touch the red probe to four places along the loop. The numbers tell you where it breaks.

## The project

Fault hunt. You build the chapter 1 lamp, break it in a hidden way, and fix it using only the meter. Ask someone to plant the fault while you look away, or write three faults on slips and pick one blind.

Done means: you name the fault before you touch a wire, three times.

**Parts list**

| Qty | Part | Notes |
|---|---|---|
| 1 | Digital multimeter | DC volts, ohms, continuity beep, mA |
| 2 | Test leads | Check the insulation is whole |
| 1 | Chapter 1 lamp | Built and working |

This is for battery circuits only. Wall sockets need training and are not part of this course.

## Guess first

1. The LED is dark. You measure 4.5 V across the LED itself. Good or bad?

<details><summary>Answer</summary>

Bad, and useful. A lit red LED has about 1.9 V across it. Seeing the whole supply there says no current flows and the LED is the open spot: backwards or dead.

</details>

2. You set the meter to mA and touch the probes to the two battery leads. What happens?

<details><summary>Answer</summary>

On the current setting the meter is nearly a plain wire. You short the pack through it and can blow the meter's fuse. Never measure current that way.

</details>

## Part 1: Volts, with the power on

<figure>
<svg viewBox="0 0 360 150" width="100%" style="max-width:440px" role="img" aria-label="Meter jacks: black lead stays in COM. Red lead goes in the volt and ohm jack for volts, ohms and beeps, and in the milliamp jack only for current">
<rect x="10" y="20" width="340" height="110" rx="4" fill="none" stroke="currentColor" stroke-width="2"/>
<circle cx="70" cy="75" r="16" fill="none" stroke="currentColor" stroke-width="3"/>
<circle cx="180" cy="75" r="16" fill="none" stroke="currentColor" stroke-width="3"/>
<circle cx="290" cy="75" r="16" fill="none" stroke="currentColor" stroke-width="3"/>
<text x="70" y="110" text-anchor="middle" font-size="13" fill="currentColor">mA</text>
<text x="180" y="110" text-anchor="middle" font-size="13" fill="currentColor">COM</text>
<text x="290" y="110" text-anchor="middle" font-size="13" fill="currentColor">V Ω</text>
<text x="70" y="45" text-anchor="middle" font-size="11" fill="currentColor">red: current only</text>
<text x="180" y="45" text-anchor="middle" font-size="11" fill="currentColor">black: always</text>
<text x="290" y="45" text-anchor="middle" font-size="11" fill="currentColor">red: everything else</text>
</svg>
<figcaption>Move the red lead back to V Ω as soon as you finish a current reading. Many meters have a separate big A jack too.</figcaption>
</figure>

<figure>
<svg viewBox="0 0 360 145" width="100%" style="max-width:440px" role="img" aria-label="Schematic with a voltmeter across the resistor and another across the LED, probes touching both ends while the circuit is powered">
<line x1="30" y1="40" x2="30" y2="75" stroke="currentColor" stroke-width="2"/>
<line x1="30" y1="85" x2="30" y2="130" stroke="currentColor" stroke-width="2"/>
<line x1="30" y1="130" x2="330" y2="130" stroke="currentColor" stroke-width="2"/>
<line x1="30" y1="40" x2="100" y2="40" stroke="currentColor" stroke-width="2"/>
<rect x="100" y="31" width="50" height="18" rx="1" fill="none" stroke="currentColor" stroke-width="2"/><text x="125" y="25" text-anchor="middle" font-size="11" fill="currentColor">270 Ω</text>
<line x1="150" y1="40" x2="240" y2="40" stroke="currentColor" stroke-width="2"/>
<path d="M240 29 L240 51 L260 40 Z" fill="none" stroke="currentColor" stroke-width="2"/><line x1="260" y1="29" x2="260" y2="51" stroke="currentColor" stroke-width="2"/><line x1="248" y1="26" x2="256" y2="18" stroke="currentColor" stroke-width="1.2"/><line x1="254" y1="28" x2="262" y2="20" stroke="currentColor" stroke-width="1.2"/><text x="250" y="66" text-anchor="middle" font-size="11" fill="currentColor"></text>
<text x="250" y="14" text-anchor="middle" font-size="11" fill="currentColor">LED</text>
<line x1="260" y1="40" x2="330" y2="40" stroke="currentColor" stroke-width="2"/>
<line x1="330" y1="40" x2="330" y2="130" stroke="currentColor" stroke-width="2"/>
<line x1="16" y1="75" x2="44" y2="75" stroke="currentColor" stroke-width="2"/>
<line x1="22" y1="85" x2="38" y2="85" stroke="currentColor" stroke-width="4"/>
<text x="48" y="84" text-anchor="start" font-size="11" fill="currentColor">4.5 V</text>
<line x1="100" y1="40" x2="100" y2="85" stroke="currentColor" stroke-width="1.2" stroke-dasharray="4 3"/>
<line x1="150" y1="40" x2="150" y2="85" stroke="currentColor" stroke-width="1.2" stroke-dasharray="4 3"/>
<line x1="100" y1="85" x2="111" y2="85" stroke="currentColor" stroke-width="1.2" stroke-dasharray="4 3"/>
<line x1="139" y1="85" x2="150" y2="85" stroke="currentColor" stroke-width="1.2" stroke-dasharray="4 3"/>
<circle cx="125" cy="85" r="14" fill="none" stroke="currentColor" stroke-width="2"/><text x="125" y="90" text-anchor="middle" font-size="14" fill="currentColor">V</text>
<text x="125" y="115" text-anchor="middle" font-size="11" fill="currentColor">reads 2.6 V</text>
<line x1="240" y1="40" x2="240" y2="85" stroke="currentColor" stroke-width="1.2" stroke-dasharray="4 3"/>
<line x1="260" y1="40" x2="260" y2="85" stroke="currentColor" stroke-width="1.2" stroke-dasharray="4 3"/>
<line x1="240" y1="85" x2="236" y2="85" stroke="currentColor" stroke-width="1.2" stroke-dasharray="4 3"/>
<line x1="260" y1="85" x2="264" y2="85" stroke="currentColor" stroke-width="1.2" stroke-dasharray="4 3"/>
<circle cx="250" cy="85" r="14" fill="none" stroke="currentColor" stroke-width="2"/><text x="250" y="90" text-anchor="middle" font-size="14" fill="currentColor">V</text>
<text x="250" y="115" text-anchor="middle" font-size="11" fill="currentColor">reads 1.9 V</text>
</svg>
<figcaption>Volts: power on, probes across the part, circuit left as it is.</figcaption>
</figure>

In words: for volts you touch both ends of a part and leave the circuit alone.

Sitting one.

Black lead in **COM**. Red lead in **V Ω**. Dial to DC volts, the V with straight lines.

No auto range? Pick the lowest range above what you expect. For 4.5 V that is often 20 V.

Power on. Then measure:

| Probe across | Expect |
|---|---|
| The two rails | 4.5 to 4.8 V |
| The resistor | about 2.6 V |
| The LED | about 1.9 V |

Add the last two. They should match the rails. If they do, you have just checked the sum from chapter 1 on real parts.

A minus sign means your probes are swapped. No harm.

**Get current for free.** Divide the resistor's volts by its ohms: 2.6 ÷ 270 = 9.6 mA.

**Check:** you read 2.2 V across your 270 Ω resistor. What current is flowing, and is the LED's voltage higher or lower than 1.9 V?

<details><summary>Answer</summary>

2.2 ÷ 270 = 8.1 mA. On a 4.5 V supply that leaves 2.3 V for the LED, so higher.

</details>

## Part 2: Ohms, beeps and milliamps

<figure>
<svg viewBox="0 0 360 145" width="100%" style="max-width:440px" role="img" aria-label="Schematic with the meter in series: the loop is broken after the LED and the current flows through the meter">
<line x1="30" y1="40" x2="30" y2="75" stroke="currentColor" stroke-width="2"/>
<line x1="30" y1="85" x2="30" y2="130" stroke="currentColor" stroke-width="2"/>
<line x1="30" y1="40" x2="80" y2="40" stroke="currentColor" stroke-width="2"/>
<rect x="80" y="31" width="50" height="18" rx="1" fill="none" stroke="currentColor" stroke-width="2"/><text x="105" y="25" text-anchor="middle" font-size="11" fill="currentColor">270 Ω</text>
<line x1="130" y1="40" x2="200" y2="40" stroke="currentColor" stroke-width="2"/>
<path d="M200 29 L200 51 L220 40 Z" fill="none" stroke="currentColor" stroke-width="2"/><line x1="220" y1="29" x2="220" y2="51" stroke="currentColor" stroke-width="2"/><line x1="208" y1="26" x2="216" y2="18" stroke="currentColor" stroke-width="1.2"/><line x1="214" y1="28" x2="222" y2="20" stroke="currentColor" stroke-width="1.2"/><text x="210" y="66" text-anchor="middle" font-size="11" fill="currentColor">LED</text>
<line x1="220" y1="40" x2="330" y2="40" stroke="currentColor" stroke-width="2"/>
<line x1="330" y1="40" x2="330" y2="130" stroke="currentColor" stroke-width="2"/>
<line x1="30" y1="130" x2="166" y2="130" stroke="currentColor" stroke-width="2"/>
<circle cx="180" cy="130" r="14" fill="none" stroke="currentColor" stroke-width="2"/><text x="180" y="135" text-anchor="middle" font-size="14" fill="currentColor">mA</text>
<line x1="194" y1="130" x2="330" y2="130" stroke="currentColor" stroke-width="2"/>
<line x1="16" y1="75" x2="44" y2="75" stroke="currentColor" stroke-width="2"/>
<line x1="22" y1="85" x2="38" y2="85" stroke="currentColor" stroke-width="4"/>
<text x="48" y="84" text-anchor="start" font-size="11" fill="currentColor">4.5 V</text>
<text x="150" y="120" text-anchor="end" font-size="10" fill="currentColor">black</text>
<text x="212" y="120" text-anchor="start" font-size="10" fill="currentColor">red</text>
</svg>
<figcaption>Current: open the loop and put the meter in the gap.</figcaption>
</figure>

In words: for current the meter becomes part of the loop.

Sitting two.

**Ohms. Cells out first.** A live circuit gives wrong readings.

Lift one leg of the resistor, or the whole part, so nothing else is measured with it. A gold band 270 Ω should read between 256.5 and 283.5 Ω. `OL` means the range is too low or the path is open.

**Continuity. Cells out too.** Touch the probes together first and listen for the beep.

A beep means a very low resistance path. The limit depends on the meter: the Fluke 12E manual says under 50 Ω.

Use it on your button from chapter 2. Probe two legs without pressing: a beep means they are joined inside.

**A surprise with LEDs.** Many meters have a diode test. The Fluke 12E tests with 1.1 to 1.6 V, which is less than your red LED needs. On such a meter a good LED can read as open. Test it in your lamp instead.

**Milliamps.** Do these in order.

1. Cells out.
2. Red lead to the **mA** jack. Dial to DC mA. If you do not know the size of the current, start on the big A jack.
3. Pull only the rail end of the **a8** jumper. Plug a spare jumper into the − rail.
4. Red probe on the loose end of the first jumper, black probe on the loose end of the spare.
5. Cells in. Read about 9.6 mA.
6. Cells out. Spare out, first jumper back in the rail. **Red lead back to V Ω.**

**Reading nothing in mA?** The fuse may have blown. The 12E manual has a fuse test, and your manual will too.

**Check:** which needs the cells in: volts, ohms, continuity, current?

<details><summary>Answer</summary>

Volts and current. Both measure something that only exists while power flows. Ohms and continuity use the meter's own small supply, so your cells must be out.

</details>

## Part 3: Walk the loop

<figure>
<svg viewBox="0 0 350 340" width="100%" style="max-width:440px" role="img" aria-label="The chapter 1 lamp with four test points: the plus rail, row 3, row 7 and row 8. Black probe stays on the minus rail">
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
<circle cx="30" cy="52" r="5" fill="none" stroke="currentColor" stroke-width="2"/><line x1="35" y1="52" x2="66" y2="52" stroke="currentColor" stroke-width="1"/><circle cx="75" cy="52" r="9" fill="none" stroke="currentColor" stroke-width="2"/><text x="75" y="56" text-anchor="middle" font-size="11" fill="currentColor">1</text>
<circle cx="175" cy="96" r="5" fill="none" stroke="currentColor" stroke-width="2"/><line x1="180" y1="96" x2="188" y2="96" stroke="currentColor" stroke-width="1"/><circle cx="197" cy="96" r="9" fill="none" stroke="currentColor" stroke-width="2"/><text x="197" y="100" text-anchor="middle" font-size="11" fill="currentColor">2</text>
<circle cx="175" cy="184" r="5" fill="none" stroke="currentColor" stroke-width="2"/><line x1="180" y1="184" x2="211" y2="184" stroke="currentColor" stroke-width="1"/><circle cx="220" cy="184" r="9" fill="none" stroke="currentColor" stroke-width="2"/><text x="220" y="188" text-anchor="middle" font-size="11" fill="currentColor">3</text>
<circle cx="135" cy="206" r="5" fill="none" stroke="currentColor" stroke-width="2"/><line x1="140" y1="206" x2="104" y2="206" stroke="currentColor" stroke-width="1"/><circle cx="113" cy="206" r="9" fill="none" stroke="currentColor" stroke-width="2"/><text x="113" y="210" text-anchor="middle" font-size="11" fill="currentColor">4</text>
<rect x="90" y="290" width="160" height="36" rx="4" fill="none" stroke="currentColor" stroke-width="2"/>
<text x="170" y="313" text-anchor="middle" font-size="12" fill="currentColor">3 × AA pack, 4.5 V</text>
<path d="M90 300 L30 300 L30 250" fill="none" stroke="currentColor" stroke-width="2.5" stroke-linejoin="round"/>
<text x="98" y="304" text-anchor="start" font-size="13" fill="currentColor">+</text>
<path d="M90 318 L55 318 L55 250" fill="none" stroke="currentColor" stroke-width="2.5" stroke-dasharray="6 3" stroke-linejoin="round"/>
<text x="98" y="322" text-anchor="start" font-size="13" fill="currentColor">−</text>
<circle cx="30" cy="250" r="4" fill="currentColor" stroke="currentColor" stroke-width="1.5"/>
<circle cx="55" cy="250" r="4" fill="currentColor" stroke="currentColor" stroke-width="1.5"/>
</svg>
<figcaption>Black probe stays on the − rail. Red probe hops 1, 2, 3, 4.</figcaption>
</figure>

In words: each test point has a number you expect when the lamp is healthy.

Sitting three. Volts mode, red lead in V Ω, cells in.

| Point | Healthy lamp |
|---|---|
| 1, + rail | 4.5 V |
| 2, row 3 | 4.5 V |
| 3, row 7 | 1.9 V |
| 4, row 8 | 0 V |

Black stays on the − rail the whole time. Read down until a number is wrong. The fault is at or just before that point.

| What you read | Likely fault |
|---|---|
| Point 1 is 0 V | No power: cells, holder lead, split rail |
| 1 good, 2 is 0 V | First jumper loose or in the wrong row |
| 2 good, 3 is 0 V | Resistor leg out, or LED legs bridged |
| 3 is 4.5 V | LED backwards or dead, or the path after it is broken |

Two faults can look alike. Split them with one more test.

For "3 is 0 V": cells out, beep between rows 7 and 8. A beep means the LED is bridged.

For "3 is 4.5 V": read point 4. At 0 V the path home is fine, so look at the LED. Above 0 V, look at the last jumper.

**Check:** points read 4.5, 4.5, 4.5, 0. The LED is dark. What is wrong?

<details><summary>Answer</summary>

No current flows, since the resistor drops nothing. The path to the − rail is good at point 4. So the LED is the gap: backwards, dead, or a leg in the wrong row.

</details>

## The whole again

<figure>
<svg viewBox="0 0 350 340" width="100%" style="max-width:440px" role="img" aria-label="The chapter 1 lamp with four test points: the plus rail, row 3, row 7 and row 8. Black probe stays on the minus rail">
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
<circle cx="30" cy="52" r="5" fill="none" stroke="currentColor" stroke-width="2"/><line x1="35" y1="52" x2="66" y2="52" stroke="currentColor" stroke-width="1"/><circle cx="75" cy="52" r="9" fill="none" stroke="currentColor" stroke-width="2"/><text x="75" y="56" text-anchor="middle" font-size="11" fill="currentColor">1</text>
<circle cx="175" cy="96" r="5" fill="none" stroke="currentColor" stroke-width="2"/><line x1="180" y1="96" x2="188" y2="96" stroke="currentColor" stroke-width="1"/><circle cx="197" cy="96" r="9" fill="none" stroke="currentColor" stroke-width="2"/><text x="197" y="100" text-anchor="middle" font-size="11" fill="currentColor">2</text>
<circle cx="175" cy="184" r="5" fill="none" stroke="currentColor" stroke-width="2"/><line x1="180" y1="184" x2="211" y2="184" stroke="currentColor" stroke-width="1"/><circle cx="220" cy="184" r="9" fill="none" stroke="currentColor" stroke-width="2"/><text x="220" y="188" text-anchor="middle" font-size="11" fill="currentColor">3</text>
<circle cx="135" cy="206" r="5" fill="none" stroke="currentColor" stroke-width="2"/><line x1="140" y1="206" x2="104" y2="206" stroke="currentColor" stroke-width="1"/><circle cx="113" cy="206" r="9" fill="none" stroke="currentColor" stroke-width="2"/><text x="113" y="210" text-anchor="middle" font-size="11" fill="currentColor">4</text>
<rect x="90" y="290" width="160" height="36" rx="4" fill="none" stroke="currentColor" stroke-width="2"/>
<text x="170" y="313" text-anchor="middle" font-size="12" fill="currentColor">3 × AA pack, 4.5 V</text>
<path d="M90 300 L30 300 L30 250" fill="none" stroke="currentColor" stroke-width="2.5" stroke-linejoin="round"/>
<text x="98" y="304" text-anchor="start" font-size="13" fill="currentColor">+</text>
<path d="M90 318 L55 318 L55 250" fill="none" stroke="currentColor" stroke-width="2.5" stroke-dasharray="6 3" stroke-linejoin="round"/>
<text x="98" y="322" text-anchor="start" font-size="13" fill="currentColor">−</text>
<circle cx="30" cy="250" r="4" fill="currentColor" stroke="currentColor" stroke-width="1.5"/>
<circle cx="55" cy="250" r="4" fill="currentColor" stroke="currentColor" stroke-width="1.5"/>
</svg>
<figcaption>Black probe stays on the − rail. Red probe hops 1, 2, 3, 4.</figcaption>
</figure>

In words: power starts at 4.5 V, stays there to row 3, falls to 1.9 V after the resistor, and reaches 0 V after the LED. A healthy circuit is that staircase going down. A fault is where the stairs stop making sense.

## Project finish

Plant a fault, walk away for a minute, come back and hunt. Do it three times: a turned LED, a resistor moved one row, a missing last jumper.

For each, write four readings and your verdict before you fix it. Pass: three right verdicts.

## Chapter quiz

1. Where do the two leads go for a voltage reading?
2. Why lift one leg before measuring a resistor?
3. Your meter reads `OL` on a resistor you know is 10 kΩ, range 200 Ω. Why?
4. From chapter 2: with two parallel LEDs, what should you read in series with the battery?
5. Points read 0, 0, 0, 0. First two things to check?
6. Explain to a friend why measuring current is riskier than measuring volts.

<details><summary>Answers</summary>

1. Black in COM, red in V Ω.
2. Otherwise other parts in the circuit are measured along with it.
3. 10 kΩ is bigger than the 200 Ω range. Turn up the range.
4. About 19.3 mA, two branches of 9.6 mA with rounding.
5. Cells seated and pointing the right way, then the holder's leads in the rails.
6. For volts the meter lets almost no current through, so touching two points changes little. For current it is nearly a wire, so putting it across the supply is a short.

</details>
