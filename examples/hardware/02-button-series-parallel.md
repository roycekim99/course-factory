# Chapter 2: Add a button, then a second LED

After this chapter you can switch your LED with a push button and wire two LEDs in series or in parallel. You can also say before you power it which of the two will be brighter.

Three sittings of about 20 minutes.

## The whole picture

<figure>
<svg viewBox="0 0 350 538" width="100%" style="max-width:440px" role="img" aria-label="Wiring diagram: jumper from plus rail to a10, push button across the middle gap in rows 10 and 12, 270 ohm resistor from g12 to g16, LED long leg h16 and short leg h17, jumper from j17 to the minus rail">
<rect x="14" y="8" width="312" height="456" rx="4" fill="none" stroke="currentColor" stroke-width="1"/>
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
<text x="75" y="276" text-anchor="middle" font-size="10" fill="currentColor">11</text>
<circle cx="30" cy="272" r="2" fill="none" stroke="currentColor" stroke-width="1"/>
<circle cx="55" cy="272" r="2" fill="none" stroke="currentColor" stroke-width="1"/>
<circle cx="95" cy="272" r="2" fill="none" stroke="currentColor" stroke-width="1"/>
<circle cx="115" cy="272" r="2" fill="none" stroke="currentColor" stroke-width="1"/>
<circle cx="135" cy="272" r="2" fill="none" stroke="currentColor" stroke-width="1"/>
<circle cx="155" cy="272" r="2" fill="none" stroke="currentColor" stroke-width="1"/>
<circle cx="175" cy="272" r="2" fill="none" stroke="currentColor" stroke-width="1"/>
<circle cx="225" cy="272" r="2" fill="none" stroke="currentColor" stroke-width="1"/>
<circle cx="245" cy="272" r="2" fill="none" stroke="currentColor" stroke-width="1"/>
<circle cx="265" cy="272" r="2" fill="none" stroke="currentColor" stroke-width="1"/>
<circle cx="285" cy="272" r="2" fill="none" stroke="currentColor" stroke-width="1"/>
<circle cx="305" cy="272" r="2" fill="none" stroke="currentColor" stroke-width="1"/>
<text x="75" y="298" text-anchor="middle" font-size="10" fill="currentColor">12</text>
<circle cx="30" cy="294" r="2" fill="none" stroke="currentColor" stroke-width="1"/>
<circle cx="55" cy="294" r="2" fill="none" stroke="currentColor" stroke-width="1"/>
<circle cx="95" cy="294" r="2" fill="none" stroke="currentColor" stroke-width="1"/>
<circle cx="115" cy="294" r="2" fill="none" stroke="currentColor" stroke-width="1"/>
<circle cx="135" cy="294" r="2" fill="none" stroke="currentColor" stroke-width="1"/>
<circle cx="155" cy="294" r="2" fill="none" stroke="currentColor" stroke-width="1"/>
<circle cx="175" cy="294" r="2" fill="none" stroke="currentColor" stroke-width="1"/>
<circle cx="225" cy="294" r="2" fill="none" stroke="currentColor" stroke-width="1"/>
<circle cx="245" cy="294" r="2" fill="none" stroke="currentColor" stroke-width="1"/>
<circle cx="265" cy="294" r="2" fill="none" stroke="currentColor" stroke-width="1"/>
<circle cx="285" cy="294" r="2" fill="none" stroke="currentColor" stroke-width="1"/>
<circle cx="305" cy="294" r="2" fill="none" stroke="currentColor" stroke-width="1"/>
<text x="75" y="320" text-anchor="middle" font-size="10" fill="currentColor">13</text>
<circle cx="30" cy="316" r="2" fill="none" stroke="currentColor" stroke-width="1"/>
<circle cx="55" cy="316" r="2" fill="none" stroke="currentColor" stroke-width="1"/>
<circle cx="95" cy="316" r="2" fill="none" stroke="currentColor" stroke-width="1"/>
<circle cx="115" cy="316" r="2" fill="none" stroke="currentColor" stroke-width="1"/>
<circle cx="135" cy="316" r="2" fill="none" stroke="currentColor" stroke-width="1"/>
<circle cx="155" cy="316" r="2" fill="none" stroke="currentColor" stroke-width="1"/>
<circle cx="175" cy="316" r="2" fill="none" stroke="currentColor" stroke-width="1"/>
<circle cx="225" cy="316" r="2" fill="none" stroke="currentColor" stroke-width="1"/>
<circle cx="245" cy="316" r="2" fill="none" stroke="currentColor" stroke-width="1"/>
<circle cx="265" cy="316" r="2" fill="none" stroke="currentColor" stroke-width="1"/>
<circle cx="285" cy="316" r="2" fill="none" stroke="currentColor" stroke-width="1"/>
<circle cx="305" cy="316" r="2" fill="none" stroke="currentColor" stroke-width="1"/>
<text x="75" y="342" text-anchor="middle" font-size="10" fill="currentColor">14</text>
<circle cx="30" cy="338" r="2" fill="none" stroke="currentColor" stroke-width="1"/>
<circle cx="55" cy="338" r="2" fill="none" stroke="currentColor" stroke-width="1"/>
<circle cx="95" cy="338" r="2" fill="none" stroke="currentColor" stroke-width="1"/>
<circle cx="115" cy="338" r="2" fill="none" stroke="currentColor" stroke-width="1"/>
<circle cx="135" cy="338" r="2" fill="none" stroke="currentColor" stroke-width="1"/>
<circle cx="155" cy="338" r="2" fill="none" stroke="currentColor" stroke-width="1"/>
<circle cx="175" cy="338" r="2" fill="none" stroke="currentColor" stroke-width="1"/>
<circle cx="225" cy="338" r="2" fill="none" stroke="currentColor" stroke-width="1"/>
<circle cx="245" cy="338" r="2" fill="none" stroke="currentColor" stroke-width="1"/>
<circle cx="265" cy="338" r="2" fill="none" stroke="currentColor" stroke-width="1"/>
<circle cx="285" cy="338" r="2" fill="none" stroke="currentColor" stroke-width="1"/>
<circle cx="305" cy="338" r="2" fill="none" stroke="currentColor" stroke-width="1"/>
<text x="75" y="364" text-anchor="middle" font-size="10" fill="currentColor">15</text>
<circle cx="30" cy="360" r="2" fill="none" stroke="currentColor" stroke-width="1"/>
<circle cx="55" cy="360" r="2" fill="none" stroke="currentColor" stroke-width="1"/>
<circle cx="95" cy="360" r="2" fill="none" stroke="currentColor" stroke-width="1"/>
<circle cx="115" cy="360" r="2" fill="none" stroke="currentColor" stroke-width="1"/>
<circle cx="135" cy="360" r="2" fill="none" stroke="currentColor" stroke-width="1"/>
<circle cx="155" cy="360" r="2" fill="none" stroke="currentColor" stroke-width="1"/>
<circle cx="175" cy="360" r="2" fill="none" stroke="currentColor" stroke-width="1"/>
<circle cx="225" cy="360" r="2" fill="none" stroke="currentColor" stroke-width="1"/>
<circle cx="245" cy="360" r="2" fill="none" stroke="currentColor" stroke-width="1"/>
<circle cx="265" cy="360" r="2" fill="none" stroke="currentColor" stroke-width="1"/>
<circle cx="285" cy="360" r="2" fill="none" stroke="currentColor" stroke-width="1"/>
<circle cx="305" cy="360" r="2" fill="none" stroke="currentColor" stroke-width="1"/>
<text x="75" y="386" text-anchor="middle" font-size="10" fill="currentColor">16</text>
<circle cx="30" cy="382" r="2" fill="none" stroke="currentColor" stroke-width="1"/>
<circle cx="55" cy="382" r="2" fill="none" stroke="currentColor" stroke-width="1"/>
<circle cx="95" cy="382" r="2" fill="none" stroke="currentColor" stroke-width="1"/>
<circle cx="115" cy="382" r="2" fill="none" stroke="currentColor" stroke-width="1"/>
<circle cx="135" cy="382" r="2" fill="none" stroke="currentColor" stroke-width="1"/>
<circle cx="155" cy="382" r="2" fill="none" stroke="currentColor" stroke-width="1"/>
<circle cx="175" cy="382" r="2" fill="none" stroke="currentColor" stroke-width="1"/>
<circle cx="225" cy="382" r="2" fill="none" stroke="currentColor" stroke-width="1"/>
<circle cx="245" cy="382" r="2" fill="none" stroke="currentColor" stroke-width="1"/>
<circle cx="265" cy="382" r="2" fill="none" stroke="currentColor" stroke-width="1"/>
<circle cx="285" cy="382" r="2" fill="none" stroke="currentColor" stroke-width="1"/>
<circle cx="305" cy="382" r="2" fill="none" stroke="currentColor" stroke-width="1"/>
<text x="75" y="408" text-anchor="middle" font-size="10" fill="currentColor">17</text>
<circle cx="30" cy="404" r="2" fill="none" stroke="currentColor" stroke-width="1"/>
<circle cx="55" cy="404" r="2" fill="none" stroke="currentColor" stroke-width="1"/>
<circle cx="95" cy="404" r="2" fill="none" stroke="currentColor" stroke-width="1"/>
<circle cx="115" cy="404" r="2" fill="none" stroke="currentColor" stroke-width="1"/>
<circle cx="135" cy="404" r="2" fill="none" stroke="currentColor" stroke-width="1"/>
<circle cx="155" cy="404" r="2" fill="none" stroke="currentColor" stroke-width="1"/>
<circle cx="175" cy="404" r="2" fill="none" stroke="currentColor" stroke-width="1"/>
<circle cx="225" cy="404" r="2" fill="none" stroke="currentColor" stroke-width="1"/>
<circle cx="245" cy="404" r="2" fill="none" stroke="currentColor" stroke-width="1"/>
<circle cx="265" cy="404" r="2" fill="none" stroke="currentColor" stroke-width="1"/>
<circle cx="285" cy="404" r="2" fill="none" stroke="currentColor" stroke-width="1"/>
<circle cx="305" cy="404" r="2" fill="none" stroke="currentColor" stroke-width="1"/>
<text x="75" y="430" text-anchor="middle" font-size="10" fill="currentColor">18</text>
<circle cx="30" cy="426" r="2" fill="none" stroke="currentColor" stroke-width="1"/>
<circle cx="55" cy="426" r="2" fill="none" stroke="currentColor" stroke-width="1"/>
<circle cx="95" cy="426" r="2" fill="none" stroke="currentColor" stroke-width="1"/>
<circle cx="115" cy="426" r="2" fill="none" stroke="currentColor" stroke-width="1"/>
<circle cx="135" cy="426" r="2" fill="none" stroke="currentColor" stroke-width="1"/>
<circle cx="155" cy="426" r="2" fill="none" stroke="currentColor" stroke-width="1"/>
<circle cx="175" cy="426" r="2" fill="none" stroke="currentColor" stroke-width="1"/>
<circle cx="225" cy="426" r="2" fill="none" stroke="currentColor" stroke-width="1"/>
<circle cx="245" cy="426" r="2" fill="none" stroke="currentColor" stroke-width="1"/>
<circle cx="265" cy="426" r="2" fill="none" stroke="currentColor" stroke-width="1"/>
<circle cx="285" cy="426" r="2" fill="none" stroke="currentColor" stroke-width="1"/>
<circle cx="305" cy="426" r="2" fill="none" stroke="currentColor" stroke-width="1"/>
<text x="75" y="452" text-anchor="middle" font-size="10" fill="currentColor">19</text>
<circle cx="30" cy="448" r="2" fill="none" stroke="currentColor" stroke-width="1"/>
<circle cx="55" cy="448" r="2" fill="none" stroke="currentColor" stroke-width="1"/>
<circle cx="95" cy="448" r="2" fill="none" stroke="currentColor" stroke-width="1"/>
<circle cx="115" cy="448" r="2" fill="none" stroke="currentColor" stroke-width="1"/>
<circle cx="135" cy="448" r="2" fill="none" stroke="currentColor" stroke-width="1"/>
<circle cx="155" cy="448" r="2" fill="none" stroke="currentColor" stroke-width="1"/>
<circle cx="175" cy="448" r="2" fill="none" stroke="currentColor" stroke-width="1"/>
<circle cx="225" cy="448" r="2" fill="none" stroke="currentColor" stroke-width="1"/>
<circle cx="245" cy="448" r="2" fill="none" stroke="currentColor" stroke-width="1"/>
<circle cx="265" cy="448" r="2" fill="none" stroke="currentColor" stroke-width="1"/>
<circle cx="285" cy="448" r="2" fill="none" stroke="currentColor" stroke-width="1"/>
<circle cx="305" cy="448" r="2" fill="none" stroke="currentColor" stroke-width="1"/>
<line x1="200" y1="40" x2="200" y2="456" stroke="currentColor" stroke-width="1" stroke-dasharray="3 4"/>
<path d="M30 250 L95 250" fill="none" stroke="currentColor" stroke-width="2.5" stroke-linejoin="round"/><circle cx="30" cy="250" r="4" fill="currentColor" stroke="currentColor" stroke-width="1.5"/><circle cx="95" cy="250" r="4" fill="currentColor" stroke="currentColor" stroke-width="1.5"/>
<rect x="178" y="244" width="44" height="56" rx="4" fill="none" stroke="currentColor" stroke-width="2.5"/><circle cx="200" cy="272.0" r="9" fill="none" stroke="currentColor" stroke-width="2"/><circle cx="175" cy="250" r="4" fill="currentColor" stroke="currentColor" stroke-width="1.5"/><circle cx="225" cy="250" r="4" fill="currentColor" stroke="currentColor" stroke-width="1.5"/><circle cx="175" cy="294" r="4" fill="currentColor" stroke="currentColor" stroke-width="1.5"/><circle cx="225" cy="294" r="4" fill="currentColor" stroke="currentColor" stroke-width="1.5"/>
<line x1="245" y1="294" x2="245" y2="382" stroke="currentColor" stroke-width="2"/><rect x="239" y="320.0" width="12" height="36" rx="4" fill="none" stroke="currentColor" stroke-width="2"/><line x1="239" y1="328.0" x2="251" y2="328.0" stroke="currentColor" stroke-width="2"/><line x1="239" y1="335.0" x2="251" y2="335.0" stroke="currentColor" stroke-width="2"/><line x1="239" y1="342.0" x2="251" y2="342.0" stroke="currentColor" stroke-width="2"/><circle cx="245" cy="294" r="4" fill="currentColor" stroke="currentColor" stroke-width="1.5"/><circle cx="245" cy="382" r="4" fill="currentColor" stroke="currentColor" stroke-width="1.5"/><text x="234" y="342.0" text-anchor="end" font-size="11" fill="currentColor" font-weight="bold">270 Ω</text>
<line x1="265" y1="382" x2="265" y2="404" stroke="currentColor" stroke-width="2"/><circle cx="279" cy="393.0" r="11" fill="none" stroke="currentColor" stroke-width="2"/><line x1="265" y1="393.0" x2="268" y2="393.0" stroke="currentColor" stroke-width="2"/><circle cx="265" cy="382" r="4" fill="currentColor" stroke="currentColor" stroke-width="1.5"/><circle cx="265" cy="404" r="4" fill="currentColor" stroke="currentColor" stroke-width="1.5"/><text x="295" y="390.0" text-anchor="start" font-size="11" fill="currentColor" font-weight="bold">LED</text><text x="295" y="403.0" text-anchor="start" font-size="9" fill="currentColor">long leg up</text>
<path d="M305 404 L305 448 L55 448" fill="none" stroke="currentColor" stroke-width="2.5" stroke-linejoin="round"/><circle cx="305" cy="404" r="4" fill="currentColor" stroke="currentColor" stroke-width="1.5"/><circle cx="55" cy="448" r="4" fill="currentColor" stroke="currentColor" stroke-width="1.5"/>
<rect x="90" y="488" width="160" height="36" rx="4" fill="none" stroke="currentColor" stroke-width="2"/>
<text x="170" y="511" text-anchor="middle" font-size="12" fill="currentColor">3 × AA pack, 4.5 V</text>
<path d="M90 498 L30 498 L30 448" fill="none" stroke="currentColor" stroke-width="2.5" stroke-linejoin="round"/>
<text x="98" y="502" text-anchor="start" font-size="13" fill="currentColor">+</text>
<path d="M90 516 L55 516 L55 448" fill="none" stroke="currentColor" stroke-width="2.5" stroke-dasharray="6 3" stroke-linejoin="round"/>
<text x="98" y="520" text-anchor="start" font-size="13" fill="currentColor">−</text>
<circle cx="30" cy="448" r="4" fill="currentColor" stroke="currentColor" stroke-width="1.5"/>
<circle cx="55" cy="448" r="4" fill="currentColor" stroke="currentColor" stroke-width="1.5"/>
</svg>
<figcaption>In at one corner of the button, out at the opposite corner.</figcaption>
</figure>

In words: power goes into the button at row 10, comes out at the opposite corner at row 12, passes the resistor and the LED, and returns to the − rail.

## The project

A two-light call button. Press it and two LEDs light, both at full brightness. Think of a "dinner is ready" light on a desk.

Done means: both are off until you press, and pulling one LED out leaves the other one working.

**Parts list**, on top of chapter 1:

| Qty | Part |
|---|---|
| 1 | Push button, 6 mm, four legs |
| 1 | Second red LED |
| 1 | Second 270 Ω resistor |
| 1 | 68 Ω resistor (blue, grey, black) |
| 3 | More jumper wires |

## Guess first

1. Two LEDs in a row on your 4.5 V pack, with one 270 Ω resistor. Brighter, dimmer or the same as one LED?

<details><summary>Answer</summary>

Much dimmer. Each LED needs about 1.9 V, so two take 3.8 V and leave only 0.7 V to push current through the resistor.

</details>

2. You put a button's two legs that are joined inside into your circuit. What does pressing it do?

<details><summary>Answer</summary>

Nothing. The current already has a metal path between those legs, so the LED stays on all the time.

</details>

## Part 1: A button is a gap you can close

<figure>
<svg viewBox="0 0 300 150" width="100%" style="max-width:340px" role="img" aria-label="A four leg push button seen from above. Diagonal corners are the safe pair to use">
<rect x="100" y="35" width="100" height="80" rx="4" fill="none" stroke="currentColor" stroke-width="2"/>
<circle cx="150" cy="75" r="24" fill="none" stroke="currentColor" stroke-width="2"/>
<line x1="70" y1="50" x2="100" y2="50" stroke="currentColor" stroke-width="3"/>
<line x1="70" y1="100" x2="100" y2="100" stroke="currentColor" stroke-width="3"/>
<line x1="200" y1="50" x2="230" y2="50" stroke="currentColor" stroke-width="3"/>
<line x1="200" y1="100" x2="230" y2="100" stroke="currentColor" stroke-width="3"/>
<circle cx="70" cy="50" r="5" fill="currentColor" stroke="currentColor" stroke-width="1.5"/>
<circle cx="230" cy="100" r="5" fill="currentColor" stroke="currentColor" stroke-width="1.5"/>
<text x="60" y="45" text-anchor="end" font-size="13" fill="currentColor">in</text>
<text x="240" y="115" text-anchor="start" font-size="13" fill="currentColor">out</text>
<line x1="70" y1="50" x2="230" y2="100" stroke="currentColor" stroke-width="1.2" stroke-dasharray="4 4"/>
</svg>
<figcaption>Use two opposite corners and the button works whichever legs are joined inside.</figcaption>
</figure>

<figure>
<svg viewBox="0 0 360 145" width="100%" style="max-width:440px" role="img" aria-label="Schematic: battery, push button, 270 ohm resistor and LED in one loop">
<line x1="30" y1="40" x2="30" y2="75" stroke="currentColor" stroke-width="2"/>
<line x1="30" y1="85" x2="30" y2="120" stroke="currentColor" stroke-width="2"/>
<line x1="30" y1="120" x2="330" y2="120" stroke="currentColor" stroke-width="2"/>
<line x1="30" y1="40" x2="70" y2="40" stroke="currentColor" stroke-width="2"/>
<circle cx="70" cy="40" r="3" fill="currentColor" stroke="currentColor" stroke-width="1.5"/><circle cx="106" cy="40" r="3" fill="currentColor" stroke="currentColor" stroke-width="1.5"/><line x1="70" y1="28" x2="106" y2="28" stroke="currentColor" stroke-width="2"/><line x1="88" y1="28" x2="88" y2="18" stroke="currentColor" stroke-width="2"/><text x="88" y="62" text-anchor="middle" font-size="11" fill="currentColor">button</text>
<line x1="106" y1="40" x2="150" y2="40" stroke="currentColor" stroke-width="2"/>
<rect x="150" y="31" width="50" height="18" rx="1" fill="none" stroke="currentColor" stroke-width="2"/><text x="175" y="25" text-anchor="middle" font-size="11" fill="currentColor">270 Ω</text>
<line x1="200" y1="40" x2="250" y2="40" stroke="currentColor" stroke-width="2"/>
<path d="M250 29 L250 51 L270 40 Z" fill="none" stroke="currentColor" stroke-width="2"/><line x1="270" y1="29" x2="270" y2="51" stroke="currentColor" stroke-width="2"/><line x1="258" y1="26" x2="266" y2="18" stroke="currentColor" stroke-width="1.2"/><line x1="264" y1="28" x2="272" y2="20" stroke="currentColor" stroke-width="1.2"/><text x="260" y="66" text-anchor="middle" font-size="11" fill="currentColor">LED</text>
<line x1="270" y1="40" x2="330" y2="40" stroke="currentColor" stroke-width="2"/>
<line x1="330" y1="40" x2="330" y2="120" stroke="currentColor" stroke-width="2"/>
<line x1="16" y1="75" x2="44" y2="75" stroke="currentColor" stroke-width="2"/>
<line x1="22" y1="85" x2="38" y2="85" stroke="currentColor" stroke-width="4"/>
<text x="48" y="84" text-anchor="start" font-size="11" fill="currentColor">4.5 V</text>
</svg>
<figcaption>The button is a gap in the loop that you close with your finger.</figcaption>
</figure>

In words: the battery, button, resistor and LED sit in one loop.

Sitting one.

A push button like this is **momentary**: the loop is closed only while you hold it.

It has four legs but only two sides of a switch. The legs are joined in pairs inside.

Guides draw the pairs in different ways, and parts differ. So use two **diagonally opposite** legs, and check with a meter in chapter 3.

Seat it across the middle gap, so no two of its legs share a row strip.

**Build.** Pull the cells first. Start with the chapter 1 lamp cleared off.

1. Button across the gap: legs in **e10, e12, f10, f12**.
2. Jumper: + rail to **a10**.
3. 270 Ω from **g12** to **g16**.
4. LED long leg **h16**, short leg **h17**.
5. Jumper: **j17** to the − rail.
6. Cells in. Press.

A 6 mm Omron button of this kind is rated for about a million presses, so press it as much as you like.

| What you see | Likely cause | Fix |
|---|---|---|
| Always on | You used two legs that are joined | Move one wire to the diagonal corner |
| Never on | Button not pushed fully into the holes | Press it down until it sits flat |
| Never on | LED backwards | Swap its legs |

**Check:** move the button so it sits between the LED and the − rail. Still works?

<details><summary>Answer</summary>

Yes. It is one loop, and a gap anywhere in it stops the current. A switch can go before or after the LED.

</details>

## Part 2: Series shares the voltage

<figure>
<svg viewBox="0 0 360 180" width="100%" style="max-width:440px" role="img" aria-label="Schematic of a series circuit: one resistor and two LEDs one after another in a single loop">
<line x1="20" y1="40" x2="20" y2="75" stroke="currentColor" stroke-width="2"/>
<line x1="20" y1="85" x2="20" y2="150" stroke="currentColor" stroke-width="2"/>
<line x1="6" y1="75" x2="34" y2="75" stroke="currentColor" stroke-width="2"/>
<line x1="12" y1="85" x2="28" y2="85" stroke="currentColor" stroke-width="4"/>
<text x="38" y="84" text-anchor="start" font-size="11" fill="currentColor">4.5 V</text>
<line x1="20" y1="150" x2="330" y2="150" stroke="currentColor" stroke-width="2"/>
<line x1="20" y1="40" x2="80" y2="40" stroke="currentColor" stroke-width="2"/>
<rect x="80" y="31" width="50" height="18" rx="1" fill="none" stroke="currentColor" stroke-width="2"/><text x="105" y="25" text-anchor="middle" font-size="11" fill="currentColor">270 Ω</text>
<line x1="130" y1="40" x2="170" y2="40" stroke="currentColor" stroke-width="2"/>
<path d="M170 29 L170 51 L190 40 Z" fill="none" stroke="currentColor" stroke-width="2"/><line x1="190" y1="29" x2="190" y2="51" stroke="currentColor" stroke-width="2"/><line x1="178" y1="26" x2="186" y2="18" stroke="currentColor" stroke-width="1.2"/><line x1="184" y1="28" x2="192" y2="20" stroke="currentColor" stroke-width="1.2"/><text x="180" y="66" text-anchor="middle" font-size="11" fill="currentColor">LED 1</text>
<line x1="190" y1="40" x2="260" y2="40" stroke="currentColor" stroke-width="2"/>
<path d="M260 29 L260 51 L280 40 Z" fill="none" stroke="currentColor" stroke-width="2"/><line x1="280" y1="29" x2="280" y2="51" stroke="currentColor" stroke-width="2"/><line x1="268" y1="26" x2="276" y2="18" stroke="currentColor" stroke-width="1.2"/><line x1="274" y1="28" x2="282" y2="20" stroke="currentColor" stroke-width="1.2"/><text x="270" y="66" text-anchor="middle" font-size="11" fill="currentColor">LED 2</text>
<line x1="280" y1="40" x2="330" y2="40" stroke="currentColor" stroke-width="2"/>
<line x1="330" y1="40" x2="330" y2="150" stroke="currentColor" stroke-width="2"/>
<text x="180" y="140" text-anchor="middle" font-size="11" fill="currentColor">one path: same current everywhere</text>
</svg>
<figcaption>Series: one path, and the two LEDs share the battery's voltage.</figcaption>
</figure>

<figure>
<svg viewBox="0 0 350 406" width="100%" style="max-width:440px" role="img" aria-label="Wiring diagram of two LEDs in series: jumper to a3, 270 ohm resistor b3 to b7, first LED d7 to d9, second LED c9 to c11, jumper a11 to minus rail">
<rect x="14" y="8" width="312" height="324" rx="4" fill="none" stroke="currentColor" stroke-width="1"/>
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
<text x="75" y="276" text-anchor="middle" font-size="10" fill="currentColor">11</text>
<circle cx="30" cy="272" r="2" fill="none" stroke="currentColor" stroke-width="1"/>
<circle cx="55" cy="272" r="2" fill="none" stroke="currentColor" stroke-width="1"/>
<circle cx="95" cy="272" r="2" fill="none" stroke="currentColor" stroke-width="1"/>
<circle cx="115" cy="272" r="2" fill="none" stroke="currentColor" stroke-width="1"/>
<circle cx="135" cy="272" r="2" fill="none" stroke="currentColor" stroke-width="1"/>
<circle cx="155" cy="272" r="2" fill="none" stroke="currentColor" stroke-width="1"/>
<circle cx="175" cy="272" r="2" fill="none" stroke="currentColor" stroke-width="1"/>
<circle cx="225" cy="272" r="2" fill="none" stroke="currentColor" stroke-width="1"/>
<circle cx="245" cy="272" r="2" fill="none" stroke="currentColor" stroke-width="1"/>
<circle cx="265" cy="272" r="2" fill="none" stroke="currentColor" stroke-width="1"/>
<circle cx="285" cy="272" r="2" fill="none" stroke="currentColor" stroke-width="1"/>
<circle cx="305" cy="272" r="2" fill="none" stroke="currentColor" stroke-width="1"/>
<text x="75" y="298" text-anchor="middle" font-size="10" fill="currentColor">12</text>
<circle cx="30" cy="294" r="2" fill="none" stroke="currentColor" stroke-width="1"/>
<circle cx="55" cy="294" r="2" fill="none" stroke="currentColor" stroke-width="1"/>
<circle cx="95" cy="294" r="2" fill="none" stroke="currentColor" stroke-width="1"/>
<circle cx="115" cy="294" r="2" fill="none" stroke="currentColor" stroke-width="1"/>
<circle cx="135" cy="294" r="2" fill="none" stroke="currentColor" stroke-width="1"/>
<circle cx="155" cy="294" r="2" fill="none" stroke="currentColor" stroke-width="1"/>
<circle cx="175" cy="294" r="2" fill="none" stroke="currentColor" stroke-width="1"/>
<circle cx="225" cy="294" r="2" fill="none" stroke="currentColor" stroke-width="1"/>
<circle cx="245" cy="294" r="2" fill="none" stroke="currentColor" stroke-width="1"/>
<circle cx="265" cy="294" r="2" fill="none" stroke="currentColor" stroke-width="1"/>
<circle cx="285" cy="294" r="2" fill="none" stroke="currentColor" stroke-width="1"/>
<circle cx="305" cy="294" r="2" fill="none" stroke="currentColor" stroke-width="1"/>
<text x="75" y="320" text-anchor="middle" font-size="10" fill="currentColor">13</text>
<circle cx="30" cy="316" r="2" fill="none" stroke="currentColor" stroke-width="1"/>
<circle cx="55" cy="316" r="2" fill="none" stroke="currentColor" stroke-width="1"/>
<circle cx="95" cy="316" r="2" fill="none" stroke="currentColor" stroke-width="1"/>
<circle cx="115" cy="316" r="2" fill="none" stroke="currentColor" stroke-width="1"/>
<circle cx="135" cy="316" r="2" fill="none" stroke="currentColor" stroke-width="1"/>
<circle cx="155" cy="316" r="2" fill="none" stroke="currentColor" stroke-width="1"/>
<circle cx="175" cy="316" r="2" fill="none" stroke="currentColor" stroke-width="1"/>
<circle cx="225" cy="316" r="2" fill="none" stroke="currentColor" stroke-width="1"/>
<circle cx="245" cy="316" r="2" fill="none" stroke="currentColor" stroke-width="1"/>
<circle cx="265" cy="316" r="2" fill="none" stroke="currentColor" stroke-width="1"/>
<circle cx="285" cy="316" r="2" fill="none" stroke="currentColor" stroke-width="1"/>
<circle cx="305" cy="316" r="2" fill="none" stroke="currentColor" stroke-width="1"/>
<line x1="200" y1="40" x2="200" y2="324" stroke="currentColor" stroke-width="1" stroke-dasharray="3 4"/>
<path d="M30 96 L95 96" fill="none" stroke="currentColor" stroke-width="2.5" stroke-linejoin="round"/><circle cx="30" cy="96" r="4" fill="currentColor" stroke="currentColor" stroke-width="1.5"/><circle cx="95" cy="96" r="4" fill="currentColor" stroke="currentColor" stroke-width="1.5"/>
<line x1="115" y1="96" x2="115" y2="184" stroke="currentColor" stroke-width="2"/><rect x="109" y="122.0" width="12" height="36" rx="4" fill="none" stroke="currentColor" stroke-width="2"/><line x1="109" y1="130.0" x2="121" y2="130.0" stroke="currentColor" stroke-width="2"/><line x1="109" y1="137.0" x2="121" y2="137.0" stroke="currentColor" stroke-width="2"/><line x1="109" y1="144.0" x2="121" y2="144.0" stroke="currentColor" stroke-width="2"/><circle cx="115" cy="96" r="4" fill="currentColor" stroke="currentColor" stroke-width="1.5"/><circle cx="115" cy="184" r="4" fill="currentColor" stroke="currentColor" stroke-width="1.5"/><text x="104" y="144.0" text-anchor="end" font-size="11" fill="currentColor" font-weight="bold">270 Ω</text>
<line x1="155" y1="184" x2="155" y2="228" stroke="currentColor" stroke-width="2"/><circle cx="169" cy="206.0" r="11" fill="none" stroke="currentColor" stroke-width="2"/><line x1="155" y1="206.0" x2="158" y2="206.0" stroke="currentColor" stroke-width="2"/><circle cx="155" cy="184" r="4" fill="currentColor" stroke="currentColor" stroke-width="1.5"/><circle cx="155" cy="228" r="4" fill="currentColor" stroke="currentColor" stroke-width="1.5"/><text x="185" y="203.0" text-anchor="start" font-size="11" fill="currentColor" font-weight="bold">LED 1</text><text x="185" y="216.0" text-anchor="start" font-size="9" fill="currentColor">long leg up</text>
<line x1="135" y1="228" x2="135" y2="272" stroke="currentColor" stroke-width="2"/><circle cx="149" cy="250.0" r="11" fill="none" stroke="currentColor" stroke-width="2"/><line x1="135" y1="250.0" x2="138" y2="250.0" stroke="currentColor" stroke-width="2"/><circle cx="135" cy="228" r="4" fill="currentColor" stroke="currentColor" stroke-width="1.5"/><circle cx="135" cy="272" r="4" fill="currentColor" stroke="currentColor" stroke-width="1.5"/><text x="165" y="247.0" text-anchor="start" font-size="11" fill="currentColor" font-weight="bold">LED 2</text><text x="165" y="260.0" text-anchor="start" font-size="9" fill="currentColor">long leg up</text>
<path d="M95 272 L55 272" fill="none" stroke="currentColor" stroke-width="2.5" stroke-linejoin="round"/><circle cx="95" cy="272" r="4" fill="currentColor" stroke="currentColor" stroke-width="1.5"/><circle cx="55" cy="272" r="4" fill="currentColor" stroke="currentColor" stroke-width="1.5"/>
<rect x="90" y="356" width="160" height="36" rx="4" fill="none" stroke="currentColor" stroke-width="2"/>
<text x="170" y="379" text-anchor="middle" font-size="12" fill="currentColor">3 × AA pack, 4.5 V</text>
<path d="M90 366 L30 366 L30 316" fill="none" stroke="currentColor" stroke-width="2.5" stroke-linejoin="round"/>
<text x="98" y="370" text-anchor="start" font-size="13" fill="currentColor">+</text>
<path d="M90 384 L55 384 L55 316" fill="none" stroke="currentColor" stroke-width="2.5" stroke-dasharray="6 3" stroke-linejoin="round"/>
<text x="98" y="388" text-anchor="start" font-size="13" fill="currentColor">−</text>
<circle cx="30" cy="316" r="4" fill="currentColor" stroke="currentColor" stroke-width="1.5"/>
<circle cx="55" cy="316" r="4" fill="currentColor" stroke="currentColor" stroke-width="1.5"/>
</svg>
<figcaption>Series: LED 2 starts in row 9, the row where LED 1 ends.</figcaption>
</figure>

In words: the two LEDs sit head to tail, so the current has to go through both.

Sitting two.

In **series** there is one path. The current is the same in every part. The voltages add up to the battery's voltage.

So each extra LED eats about 1.9 V of your 4.5 V.

| LEDs in series | They need | Left for resistor | With 270 Ω |
|---|---|---|---|
| 1 | 1.9 V | 2.6 V | 9.6 mA, bright |
| 2 | 3.8 V | 0.7 V | about 2.6 mA, dim |
| 3 | 5.7 V | nothing | dark |

The mA figures are estimates. An LED's voltage moves a little with its current, so your meter will read something slightly different.

Could you shrink the resistor? 0.7 ÷ 0.010 = 70 Ω, so 68 Ω gives about 10 mA.

It is touchy, though. If your LEDs drop 2.0 V each, only 0.5 V is left and you get 7.4 mA. As the cells run down, the lights fade fast.

**Try it.** Build the drawing, look, then swap 270 for 68 Ω and look again.

Resistors in series add too: two 270 Ω make 540 Ω. Handy when a value is missing from your box.

**Check:** you built series and one LED is dark because it is backwards. What does the other one do?

<details><summary>Answer</summary>

It goes dark too. There is only one path, and the backwards LED blocks it. Turn it round and both come back.

</details>

## Part 3: Parallel gives each LED the full voltage

<figure>
<svg viewBox="0 0 360 200" width="100%" style="max-width:440px" role="img" aria-label="Schematic of a parallel circuit: two branches, each with its own resistor and LED, both across the battery">
<line x1="20" y1="40" x2="20" y2="75" stroke="currentColor" stroke-width="2"/>
<line x1="20" y1="85" x2="20" y2="150" stroke="currentColor" stroke-width="2"/>
<line x1="6" y1="75" x2="34" y2="75" stroke="currentColor" stroke-width="2"/>
<line x1="12" y1="85" x2="28" y2="85" stroke="currentColor" stroke-width="4"/>
<text x="38" y="84" text-anchor="start" font-size="11" fill="currentColor">4.5 V</text>
<line x1="20" y1="40" x2="215" y2="40" stroke="currentColor" stroke-width="2"/>
<line x1="20" y1="150" x2="20" y2="180" stroke="currentColor" stroke-width="2"/>
<line x1="20" y1="180" x2="310" y2="180" stroke="currentColor" stroke-width="2"/>
<rect x="90" y="101" width="50" height="18" rx="1" fill="none" stroke="currentColor" stroke-width="2"/><text x="115" y="95" text-anchor="middle" font-size="11" fill="currentColor">270 Ω</text>
<line x1="60" y1="40" x2="60" y2="110" stroke="currentColor" stroke-width="2"/>
<line x1="60" y1="110" x2="90" y2="110" stroke="currentColor" stroke-width="2"/>
<line x1="140" y1="110" x2="160" y2="110" stroke="currentColor" stroke-width="2"/>
<path d="M160 99 L160 121 L180 110 Z" fill="none" stroke="currentColor" stroke-width="2"/><line x1="180" y1="99" x2="180" y2="121" stroke="currentColor" stroke-width="2"/><line x1="168" y1="96" x2="176" y2="88" stroke="currentColor" stroke-width="1.2"/><line x1="174" y1="98" x2="182" y2="90" stroke="currentColor" stroke-width="1.2"/><text x="170" y="136" text-anchor="middle" font-size="11" fill="currentColor">LED 1</text>
<line x1="180" y1="110" x2="190" y2="110" stroke="currentColor" stroke-width="2"/>
<line x1="190" y1="110" x2="190" y2="180" stroke="currentColor" stroke-width="2"/>
<rect x="230" y="101" width="50" height="18" rx="1" fill="none" stroke="currentColor" stroke-width="2"/><text x="255" y="95" text-anchor="middle" font-size="11" fill="currentColor">270 Ω</text>
<line x1="215" y1="40" x2="215" y2="110" stroke="currentColor" stroke-width="2"/>
<line x1="215" y1="110" x2="230" y2="110" stroke="currentColor" stroke-width="2"/>
<line x1="280" y1="110" x2="285" y2="110" stroke="currentColor" stroke-width="2"/>
<path d="M285 99 L285 121 L305 110 Z" fill="none" stroke="currentColor" stroke-width="2"/><line x1="305" y1="99" x2="305" y2="121" stroke="currentColor" stroke-width="2"/><line x1="293" y1="96" x2="301" y2="88" stroke="currentColor" stroke-width="1.2"/><line x1="299" y1="98" x2="307" y2="90" stroke="currentColor" stroke-width="1.2"/><text x="295" y="136" text-anchor="middle" font-size="11" fill="currentColor">LED 2</text>
<line x1="305" y1="110" x2="310" y2="110" stroke="currentColor" stroke-width="2"/>
<line x1="310" y1="110" x2="310" y2="180" stroke="currentColor" stroke-width="2"/>
<circle cx="60" cy="40" r="3" fill="currentColor" stroke="currentColor" stroke-width="1.5"/>
<circle cx="215" cy="40" r="3" fill="currentColor" stroke="currentColor" stroke-width="1.5"/>
<circle cx="190" cy="180" r="3" fill="currentColor" stroke="currentColor" stroke-width="1.5"/>
</svg>
<figcaption>Parallel: two paths, each sees the full 4.5 V.</figcaption>
</figure>

<figure>
<svg viewBox="0 0 350 538" width="100%" style="max-width:440px" role="img" aria-label="Wiring diagram of two LEDs in parallel: the chapter 1 lamp twice, one starting at row 3 and one at row 12, both fed by the same rails">
<rect x="14" y="8" width="312" height="456" rx="4" fill="none" stroke="currentColor" stroke-width="1"/>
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
<text x="75" y="276" text-anchor="middle" font-size="10" fill="currentColor">11</text>
<circle cx="30" cy="272" r="2" fill="none" stroke="currentColor" stroke-width="1"/>
<circle cx="55" cy="272" r="2" fill="none" stroke="currentColor" stroke-width="1"/>
<circle cx="95" cy="272" r="2" fill="none" stroke="currentColor" stroke-width="1"/>
<circle cx="115" cy="272" r="2" fill="none" stroke="currentColor" stroke-width="1"/>
<circle cx="135" cy="272" r="2" fill="none" stroke="currentColor" stroke-width="1"/>
<circle cx="155" cy="272" r="2" fill="none" stroke="currentColor" stroke-width="1"/>
<circle cx="175" cy="272" r="2" fill="none" stroke="currentColor" stroke-width="1"/>
<circle cx="225" cy="272" r="2" fill="none" stroke="currentColor" stroke-width="1"/>
<circle cx="245" cy="272" r="2" fill="none" stroke="currentColor" stroke-width="1"/>
<circle cx="265" cy="272" r="2" fill="none" stroke="currentColor" stroke-width="1"/>
<circle cx="285" cy="272" r="2" fill="none" stroke="currentColor" stroke-width="1"/>
<circle cx="305" cy="272" r="2" fill="none" stroke="currentColor" stroke-width="1"/>
<text x="75" y="298" text-anchor="middle" font-size="10" fill="currentColor">12</text>
<circle cx="30" cy="294" r="2" fill="none" stroke="currentColor" stroke-width="1"/>
<circle cx="55" cy="294" r="2" fill="none" stroke="currentColor" stroke-width="1"/>
<circle cx="95" cy="294" r="2" fill="none" stroke="currentColor" stroke-width="1"/>
<circle cx="115" cy="294" r="2" fill="none" stroke="currentColor" stroke-width="1"/>
<circle cx="135" cy="294" r="2" fill="none" stroke="currentColor" stroke-width="1"/>
<circle cx="155" cy="294" r="2" fill="none" stroke="currentColor" stroke-width="1"/>
<circle cx="175" cy="294" r="2" fill="none" stroke="currentColor" stroke-width="1"/>
<circle cx="225" cy="294" r="2" fill="none" stroke="currentColor" stroke-width="1"/>
<circle cx="245" cy="294" r="2" fill="none" stroke="currentColor" stroke-width="1"/>
<circle cx="265" cy="294" r="2" fill="none" stroke="currentColor" stroke-width="1"/>
<circle cx="285" cy="294" r="2" fill="none" stroke="currentColor" stroke-width="1"/>
<circle cx="305" cy="294" r="2" fill="none" stroke="currentColor" stroke-width="1"/>
<text x="75" y="320" text-anchor="middle" font-size="10" fill="currentColor">13</text>
<circle cx="30" cy="316" r="2" fill="none" stroke="currentColor" stroke-width="1"/>
<circle cx="55" cy="316" r="2" fill="none" stroke="currentColor" stroke-width="1"/>
<circle cx="95" cy="316" r="2" fill="none" stroke="currentColor" stroke-width="1"/>
<circle cx="115" cy="316" r="2" fill="none" stroke="currentColor" stroke-width="1"/>
<circle cx="135" cy="316" r="2" fill="none" stroke="currentColor" stroke-width="1"/>
<circle cx="155" cy="316" r="2" fill="none" stroke="currentColor" stroke-width="1"/>
<circle cx="175" cy="316" r="2" fill="none" stroke="currentColor" stroke-width="1"/>
<circle cx="225" cy="316" r="2" fill="none" stroke="currentColor" stroke-width="1"/>
<circle cx="245" cy="316" r="2" fill="none" stroke="currentColor" stroke-width="1"/>
<circle cx="265" cy="316" r="2" fill="none" stroke="currentColor" stroke-width="1"/>
<circle cx="285" cy="316" r="2" fill="none" stroke="currentColor" stroke-width="1"/>
<circle cx="305" cy="316" r="2" fill="none" stroke="currentColor" stroke-width="1"/>
<text x="75" y="342" text-anchor="middle" font-size="10" fill="currentColor">14</text>
<circle cx="30" cy="338" r="2" fill="none" stroke="currentColor" stroke-width="1"/>
<circle cx="55" cy="338" r="2" fill="none" stroke="currentColor" stroke-width="1"/>
<circle cx="95" cy="338" r="2" fill="none" stroke="currentColor" stroke-width="1"/>
<circle cx="115" cy="338" r="2" fill="none" stroke="currentColor" stroke-width="1"/>
<circle cx="135" cy="338" r="2" fill="none" stroke="currentColor" stroke-width="1"/>
<circle cx="155" cy="338" r="2" fill="none" stroke="currentColor" stroke-width="1"/>
<circle cx="175" cy="338" r="2" fill="none" stroke="currentColor" stroke-width="1"/>
<circle cx="225" cy="338" r="2" fill="none" stroke="currentColor" stroke-width="1"/>
<circle cx="245" cy="338" r="2" fill="none" stroke="currentColor" stroke-width="1"/>
<circle cx="265" cy="338" r="2" fill="none" stroke="currentColor" stroke-width="1"/>
<circle cx="285" cy="338" r="2" fill="none" stroke="currentColor" stroke-width="1"/>
<circle cx="305" cy="338" r="2" fill="none" stroke="currentColor" stroke-width="1"/>
<text x="75" y="364" text-anchor="middle" font-size="10" fill="currentColor">15</text>
<circle cx="30" cy="360" r="2" fill="none" stroke="currentColor" stroke-width="1"/>
<circle cx="55" cy="360" r="2" fill="none" stroke="currentColor" stroke-width="1"/>
<circle cx="95" cy="360" r="2" fill="none" stroke="currentColor" stroke-width="1"/>
<circle cx="115" cy="360" r="2" fill="none" stroke="currentColor" stroke-width="1"/>
<circle cx="135" cy="360" r="2" fill="none" stroke="currentColor" stroke-width="1"/>
<circle cx="155" cy="360" r="2" fill="none" stroke="currentColor" stroke-width="1"/>
<circle cx="175" cy="360" r="2" fill="none" stroke="currentColor" stroke-width="1"/>
<circle cx="225" cy="360" r="2" fill="none" stroke="currentColor" stroke-width="1"/>
<circle cx="245" cy="360" r="2" fill="none" stroke="currentColor" stroke-width="1"/>
<circle cx="265" cy="360" r="2" fill="none" stroke="currentColor" stroke-width="1"/>
<circle cx="285" cy="360" r="2" fill="none" stroke="currentColor" stroke-width="1"/>
<circle cx="305" cy="360" r="2" fill="none" stroke="currentColor" stroke-width="1"/>
<text x="75" y="386" text-anchor="middle" font-size="10" fill="currentColor">16</text>
<circle cx="30" cy="382" r="2" fill="none" stroke="currentColor" stroke-width="1"/>
<circle cx="55" cy="382" r="2" fill="none" stroke="currentColor" stroke-width="1"/>
<circle cx="95" cy="382" r="2" fill="none" stroke="currentColor" stroke-width="1"/>
<circle cx="115" cy="382" r="2" fill="none" stroke="currentColor" stroke-width="1"/>
<circle cx="135" cy="382" r="2" fill="none" stroke="currentColor" stroke-width="1"/>
<circle cx="155" cy="382" r="2" fill="none" stroke="currentColor" stroke-width="1"/>
<circle cx="175" cy="382" r="2" fill="none" stroke="currentColor" stroke-width="1"/>
<circle cx="225" cy="382" r="2" fill="none" stroke="currentColor" stroke-width="1"/>
<circle cx="245" cy="382" r="2" fill="none" stroke="currentColor" stroke-width="1"/>
<circle cx="265" cy="382" r="2" fill="none" stroke="currentColor" stroke-width="1"/>
<circle cx="285" cy="382" r="2" fill="none" stroke="currentColor" stroke-width="1"/>
<circle cx="305" cy="382" r="2" fill="none" stroke="currentColor" stroke-width="1"/>
<text x="75" y="408" text-anchor="middle" font-size="10" fill="currentColor">17</text>
<circle cx="30" cy="404" r="2" fill="none" stroke="currentColor" stroke-width="1"/>
<circle cx="55" cy="404" r="2" fill="none" stroke="currentColor" stroke-width="1"/>
<circle cx="95" cy="404" r="2" fill="none" stroke="currentColor" stroke-width="1"/>
<circle cx="115" cy="404" r="2" fill="none" stroke="currentColor" stroke-width="1"/>
<circle cx="135" cy="404" r="2" fill="none" stroke="currentColor" stroke-width="1"/>
<circle cx="155" cy="404" r="2" fill="none" stroke="currentColor" stroke-width="1"/>
<circle cx="175" cy="404" r="2" fill="none" stroke="currentColor" stroke-width="1"/>
<circle cx="225" cy="404" r="2" fill="none" stroke="currentColor" stroke-width="1"/>
<circle cx="245" cy="404" r="2" fill="none" stroke="currentColor" stroke-width="1"/>
<circle cx="265" cy="404" r="2" fill="none" stroke="currentColor" stroke-width="1"/>
<circle cx="285" cy="404" r="2" fill="none" stroke="currentColor" stroke-width="1"/>
<circle cx="305" cy="404" r="2" fill="none" stroke="currentColor" stroke-width="1"/>
<text x="75" y="430" text-anchor="middle" font-size="10" fill="currentColor">18</text>
<circle cx="30" cy="426" r="2" fill="none" stroke="currentColor" stroke-width="1"/>
<circle cx="55" cy="426" r="2" fill="none" stroke="currentColor" stroke-width="1"/>
<circle cx="95" cy="426" r="2" fill="none" stroke="currentColor" stroke-width="1"/>
<circle cx="115" cy="426" r="2" fill="none" stroke="currentColor" stroke-width="1"/>
<circle cx="135" cy="426" r="2" fill="none" stroke="currentColor" stroke-width="1"/>
<circle cx="155" cy="426" r="2" fill="none" stroke="currentColor" stroke-width="1"/>
<circle cx="175" cy="426" r="2" fill="none" stroke="currentColor" stroke-width="1"/>
<circle cx="225" cy="426" r="2" fill="none" stroke="currentColor" stroke-width="1"/>
<circle cx="245" cy="426" r="2" fill="none" stroke="currentColor" stroke-width="1"/>
<circle cx="265" cy="426" r="2" fill="none" stroke="currentColor" stroke-width="1"/>
<circle cx="285" cy="426" r="2" fill="none" stroke="currentColor" stroke-width="1"/>
<circle cx="305" cy="426" r="2" fill="none" stroke="currentColor" stroke-width="1"/>
<text x="75" y="452" text-anchor="middle" font-size="10" fill="currentColor">19</text>
<circle cx="30" cy="448" r="2" fill="none" stroke="currentColor" stroke-width="1"/>
<circle cx="55" cy="448" r="2" fill="none" stroke="currentColor" stroke-width="1"/>
<circle cx="95" cy="448" r="2" fill="none" stroke="currentColor" stroke-width="1"/>
<circle cx="115" cy="448" r="2" fill="none" stroke="currentColor" stroke-width="1"/>
<circle cx="135" cy="448" r="2" fill="none" stroke="currentColor" stroke-width="1"/>
<circle cx="155" cy="448" r="2" fill="none" stroke="currentColor" stroke-width="1"/>
<circle cx="175" cy="448" r="2" fill="none" stroke="currentColor" stroke-width="1"/>
<circle cx="225" cy="448" r="2" fill="none" stroke="currentColor" stroke-width="1"/>
<circle cx="245" cy="448" r="2" fill="none" stroke="currentColor" stroke-width="1"/>
<circle cx="265" cy="448" r="2" fill="none" stroke="currentColor" stroke-width="1"/>
<circle cx="285" cy="448" r="2" fill="none" stroke="currentColor" stroke-width="1"/>
<circle cx="305" cy="448" r="2" fill="none" stroke="currentColor" stroke-width="1"/>
<line x1="200" y1="40" x2="200" y2="456" stroke="currentColor" stroke-width="1" stroke-dasharray="3 4"/>
<path d="M30 96 L95 96" fill="none" stroke="currentColor" stroke-width="2.5" stroke-linejoin="round"/><circle cx="30" cy="96" r="4" fill="currentColor" stroke="currentColor" stroke-width="1.5"/><circle cx="95" cy="96" r="4" fill="currentColor" stroke="currentColor" stroke-width="1.5"/>
<line x1="115" y1="96" x2="115" y2="184" stroke="currentColor" stroke-width="2"/><rect x="109" y="122.0" width="12" height="36" rx="4" fill="none" stroke="currentColor" stroke-width="2"/><line x1="109" y1="130.0" x2="121" y2="130.0" stroke="currentColor" stroke-width="2"/><line x1="109" y1="137.0" x2="121" y2="137.0" stroke="currentColor" stroke-width="2"/><line x1="109" y1="144.0" x2="121" y2="144.0" stroke="currentColor" stroke-width="2"/><circle cx="115" cy="96" r="4" fill="currentColor" stroke="currentColor" stroke-width="1.5"/><circle cx="115" cy="184" r="4" fill="currentColor" stroke="currentColor" stroke-width="1.5"/><text x="104" y="144.0" text-anchor="end" font-size="11" fill="currentColor" font-weight="bold">270 Ω</text>
<line x1="155" y1="184" x2="155" y2="206" stroke="currentColor" stroke-width="2"/><circle cx="169" cy="195.0" r="11" fill="none" stroke="currentColor" stroke-width="2"/><line x1="155" y1="195.0" x2="158" y2="195.0" stroke="currentColor" stroke-width="2"/><circle cx="155" cy="184" r="4" fill="currentColor" stroke="currentColor" stroke-width="1.5"/><circle cx="155" cy="206" r="4" fill="currentColor" stroke="currentColor" stroke-width="1.5"/><text x="185" y="192.0" text-anchor="start" font-size="11" fill="currentColor" font-weight="bold">LED 1</text><text x="185" y="205.0" text-anchor="start" font-size="9" fill="currentColor">long leg up</text>
<path d="M95 206 L55 206" fill="none" stroke="currentColor" stroke-width="2.5" stroke-linejoin="round"/><circle cx="95" cy="206" r="4" fill="currentColor" stroke="currentColor" stroke-width="1.5"/><circle cx="55" cy="206" r="4" fill="currentColor" stroke="currentColor" stroke-width="1.5"/>
<path d="M30 294 L95 294" fill="none" stroke="currentColor" stroke-width="2.5" stroke-linejoin="round"/><circle cx="30" cy="294" r="4" fill="currentColor" stroke="currentColor" stroke-width="1.5"/><circle cx="95" cy="294" r="4" fill="currentColor" stroke="currentColor" stroke-width="1.5"/>
<line x1="115" y1="294" x2="115" y2="382" stroke="currentColor" stroke-width="2"/><rect x="109" y="320.0" width="12" height="36" rx="4" fill="none" stroke="currentColor" stroke-width="2"/><line x1="109" y1="328.0" x2="121" y2="328.0" stroke="currentColor" stroke-width="2"/><line x1="109" y1="335.0" x2="121" y2="335.0" stroke="currentColor" stroke-width="2"/><line x1="109" y1="342.0" x2="121" y2="342.0" stroke="currentColor" stroke-width="2"/><circle cx="115" cy="294" r="4" fill="currentColor" stroke="currentColor" stroke-width="1.5"/><circle cx="115" cy="382" r="4" fill="currentColor" stroke="currentColor" stroke-width="1.5"/><text x="104" y="342.0" text-anchor="end" font-size="11" fill="currentColor" font-weight="bold">270 Ω</text>
<line x1="155" y1="382" x2="155" y2="404" stroke="currentColor" stroke-width="2"/><circle cx="169" cy="393.0" r="11" fill="none" stroke="currentColor" stroke-width="2"/><line x1="155" y1="393.0" x2="158" y2="393.0" stroke="currentColor" stroke-width="2"/><circle cx="155" cy="382" r="4" fill="currentColor" stroke="currentColor" stroke-width="1.5"/><circle cx="155" cy="404" r="4" fill="currentColor" stroke="currentColor" stroke-width="1.5"/><text x="185" y="390.0" text-anchor="start" font-size="11" fill="currentColor" font-weight="bold">LED 2</text><text x="185" y="403.0" text-anchor="start" font-size="9" fill="currentColor">long leg up</text>
<path d="M95 404 L55 404" fill="none" stroke="currentColor" stroke-width="2.5" stroke-linejoin="round"/><circle cx="95" cy="404" r="4" fill="currentColor" stroke="currentColor" stroke-width="1.5"/><circle cx="55" cy="404" r="4" fill="currentColor" stroke="currentColor" stroke-width="1.5"/>
<rect x="90" y="488" width="160" height="36" rx="4" fill="none" stroke="currentColor" stroke-width="2"/>
<text x="170" y="511" text-anchor="middle" font-size="12" fill="currentColor">3 × AA pack, 4.5 V</text>
<path d="M90 498 L30 498 L30 448" fill="none" stroke="currentColor" stroke-width="2.5" stroke-linejoin="round"/>
<text x="98" y="502" text-anchor="start" font-size="13" fill="currentColor">+</text>
<path d="M90 516 L55 516 L55 448" fill="none" stroke="currentColor" stroke-width="2.5" stroke-dasharray="6 3" stroke-linejoin="round"/>
<text x="98" y="520" text-anchor="start" font-size="13" fill="currentColor">−</text>
<circle cx="30" cy="448" r="4" fill="currentColor" stroke="currentColor" stroke-width="1.5"/>
<circle cx="55" cy="448" r="4" fill="currentColor" stroke="currentColor" stroke-width="1.5"/>
</svg>
<figcaption>Parallel: build the lamp twice on the same rails.</figcaption>
</figure>

In words: two complete lamps hang side by side on the same two rails.

Sitting three.

In **parallel** every branch gets the same voltage. The currents add up at the battery.

So each LED with its own 270 Ω gets 9.6 mA, and the pack supplies 19.3 mA. Both are bright. The cells run down about twice as fast as with one.

**Give each LED its own resistor.** It is tempting to share one.

With a shared resistor the two split one current. Two matched LEDs get about 4.8 mA each. No two LEDs are exactly alike, and the one with the lower voltage takes more than its half.

Got a blue or white LED? Put it beside the red one on a single 270 Ω. The blue one needs more volts than the red one lets the pair have, so only the red lights.

**Project build.** Add your button in front of both branches:

1. Cells out.
2. Button across the gap at rows 20 to 22 (or any free rows).
3. Jumper from the + rail to one button leg, row 20, column a.
4. Move both feed jumpers off the + rail. Run one from **i22** to **a3** and one from **j22** to **a12**.

Row 22 on the right is now your switched supply. It has five holes: f22 is the button leg, and you have g to j spare.

**Check:** pull LED 1 out while holding the button. What happens to LED 2?

<details><summary>Answer</summary>

Nothing. It has its own path from the switched row to the − rail. That is the difference from series.

</details>

## The whole again

<figure>
<svg viewBox="0 0 350 538" width="100%" style="max-width:440px" role="img" aria-label="Wiring diagram: jumper from plus rail to a10, push button across the middle gap in rows 10 and 12, 270 ohm resistor from g12 to g16, LED long leg h16 and short leg h17, jumper from j17 to the minus rail">
<rect x="14" y="8" width="312" height="456" rx="4" fill="none" stroke="currentColor" stroke-width="1"/>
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
<text x="75" y="276" text-anchor="middle" font-size="10" fill="currentColor">11</text>
<circle cx="30" cy="272" r="2" fill="none" stroke="currentColor" stroke-width="1"/>
<circle cx="55" cy="272" r="2" fill="none" stroke="currentColor" stroke-width="1"/>
<circle cx="95" cy="272" r="2" fill="none" stroke="currentColor" stroke-width="1"/>
<circle cx="115" cy="272" r="2" fill="none" stroke="currentColor" stroke-width="1"/>
<circle cx="135" cy="272" r="2" fill="none" stroke="currentColor" stroke-width="1"/>
<circle cx="155" cy="272" r="2" fill="none" stroke="currentColor" stroke-width="1"/>
<circle cx="175" cy="272" r="2" fill="none" stroke="currentColor" stroke-width="1"/>
<circle cx="225" cy="272" r="2" fill="none" stroke="currentColor" stroke-width="1"/>
<circle cx="245" cy="272" r="2" fill="none" stroke="currentColor" stroke-width="1"/>
<circle cx="265" cy="272" r="2" fill="none" stroke="currentColor" stroke-width="1"/>
<circle cx="285" cy="272" r="2" fill="none" stroke="currentColor" stroke-width="1"/>
<circle cx="305" cy="272" r="2" fill="none" stroke="currentColor" stroke-width="1"/>
<text x="75" y="298" text-anchor="middle" font-size="10" fill="currentColor">12</text>
<circle cx="30" cy="294" r="2" fill="none" stroke="currentColor" stroke-width="1"/>
<circle cx="55" cy="294" r="2" fill="none" stroke="currentColor" stroke-width="1"/>
<circle cx="95" cy="294" r="2" fill="none" stroke="currentColor" stroke-width="1"/>
<circle cx="115" cy="294" r="2" fill="none" stroke="currentColor" stroke-width="1"/>
<circle cx="135" cy="294" r="2" fill="none" stroke="currentColor" stroke-width="1"/>
<circle cx="155" cy="294" r="2" fill="none" stroke="currentColor" stroke-width="1"/>
<circle cx="175" cy="294" r="2" fill="none" stroke="currentColor" stroke-width="1"/>
<circle cx="225" cy="294" r="2" fill="none" stroke="currentColor" stroke-width="1"/>
<circle cx="245" cy="294" r="2" fill="none" stroke="currentColor" stroke-width="1"/>
<circle cx="265" cy="294" r="2" fill="none" stroke="currentColor" stroke-width="1"/>
<circle cx="285" cy="294" r="2" fill="none" stroke="currentColor" stroke-width="1"/>
<circle cx="305" cy="294" r="2" fill="none" stroke="currentColor" stroke-width="1"/>
<text x="75" y="320" text-anchor="middle" font-size="10" fill="currentColor">13</text>
<circle cx="30" cy="316" r="2" fill="none" stroke="currentColor" stroke-width="1"/>
<circle cx="55" cy="316" r="2" fill="none" stroke="currentColor" stroke-width="1"/>
<circle cx="95" cy="316" r="2" fill="none" stroke="currentColor" stroke-width="1"/>
<circle cx="115" cy="316" r="2" fill="none" stroke="currentColor" stroke-width="1"/>
<circle cx="135" cy="316" r="2" fill="none" stroke="currentColor" stroke-width="1"/>
<circle cx="155" cy="316" r="2" fill="none" stroke="currentColor" stroke-width="1"/>
<circle cx="175" cy="316" r="2" fill="none" stroke="currentColor" stroke-width="1"/>
<circle cx="225" cy="316" r="2" fill="none" stroke="currentColor" stroke-width="1"/>
<circle cx="245" cy="316" r="2" fill="none" stroke="currentColor" stroke-width="1"/>
<circle cx="265" cy="316" r="2" fill="none" stroke="currentColor" stroke-width="1"/>
<circle cx="285" cy="316" r="2" fill="none" stroke="currentColor" stroke-width="1"/>
<circle cx="305" cy="316" r="2" fill="none" stroke="currentColor" stroke-width="1"/>
<text x="75" y="342" text-anchor="middle" font-size="10" fill="currentColor">14</text>
<circle cx="30" cy="338" r="2" fill="none" stroke="currentColor" stroke-width="1"/>
<circle cx="55" cy="338" r="2" fill="none" stroke="currentColor" stroke-width="1"/>
<circle cx="95" cy="338" r="2" fill="none" stroke="currentColor" stroke-width="1"/>
<circle cx="115" cy="338" r="2" fill="none" stroke="currentColor" stroke-width="1"/>
<circle cx="135" cy="338" r="2" fill="none" stroke="currentColor" stroke-width="1"/>
<circle cx="155" cy="338" r="2" fill="none" stroke="currentColor" stroke-width="1"/>
<circle cx="175" cy="338" r="2" fill="none" stroke="currentColor" stroke-width="1"/>
<circle cx="225" cy="338" r="2" fill="none" stroke="currentColor" stroke-width="1"/>
<circle cx="245" cy="338" r="2" fill="none" stroke="currentColor" stroke-width="1"/>
<circle cx="265" cy="338" r="2" fill="none" stroke="currentColor" stroke-width="1"/>
<circle cx="285" cy="338" r="2" fill="none" stroke="currentColor" stroke-width="1"/>
<circle cx="305" cy="338" r="2" fill="none" stroke="currentColor" stroke-width="1"/>
<text x="75" y="364" text-anchor="middle" font-size="10" fill="currentColor">15</text>
<circle cx="30" cy="360" r="2" fill="none" stroke="currentColor" stroke-width="1"/>
<circle cx="55" cy="360" r="2" fill="none" stroke="currentColor" stroke-width="1"/>
<circle cx="95" cy="360" r="2" fill="none" stroke="currentColor" stroke-width="1"/>
<circle cx="115" cy="360" r="2" fill="none" stroke="currentColor" stroke-width="1"/>
<circle cx="135" cy="360" r="2" fill="none" stroke="currentColor" stroke-width="1"/>
<circle cx="155" cy="360" r="2" fill="none" stroke="currentColor" stroke-width="1"/>
<circle cx="175" cy="360" r="2" fill="none" stroke="currentColor" stroke-width="1"/>
<circle cx="225" cy="360" r="2" fill="none" stroke="currentColor" stroke-width="1"/>
<circle cx="245" cy="360" r="2" fill="none" stroke="currentColor" stroke-width="1"/>
<circle cx="265" cy="360" r="2" fill="none" stroke="currentColor" stroke-width="1"/>
<circle cx="285" cy="360" r="2" fill="none" stroke="currentColor" stroke-width="1"/>
<circle cx="305" cy="360" r="2" fill="none" stroke="currentColor" stroke-width="1"/>
<text x="75" y="386" text-anchor="middle" font-size="10" fill="currentColor">16</text>
<circle cx="30" cy="382" r="2" fill="none" stroke="currentColor" stroke-width="1"/>
<circle cx="55" cy="382" r="2" fill="none" stroke="currentColor" stroke-width="1"/>
<circle cx="95" cy="382" r="2" fill="none" stroke="currentColor" stroke-width="1"/>
<circle cx="115" cy="382" r="2" fill="none" stroke="currentColor" stroke-width="1"/>
<circle cx="135" cy="382" r="2" fill="none" stroke="currentColor" stroke-width="1"/>
<circle cx="155" cy="382" r="2" fill="none" stroke="currentColor" stroke-width="1"/>
<circle cx="175" cy="382" r="2" fill="none" stroke="currentColor" stroke-width="1"/>
<circle cx="225" cy="382" r="2" fill="none" stroke="currentColor" stroke-width="1"/>
<circle cx="245" cy="382" r="2" fill="none" stroke="currentColor" stroke-width="1"/>
<circle cx="265" cy="382" r="2" fill="none" stroke="currentColor" stroke-width="1"/>
<circle cx="285" cy="382" r="2" fill="none" stroke="currentColor" stroke-width="1"/>
<circle cx="305" cy="382" r="2" fill="none" stroke="currentColor" stroke-width="1"/>
<text x="75" y="408" text-anchor="middle" font-size="10" fill="currentColor">17</text>
<circle cx="30" cy="404" r="2" fill="none" stroke="currentColor" stroke-width="1"/>
<circle cx="55" cy="404" r="2" fill="none" stroke="currentColor" stroke-width="1"/>
<circle cx="95" cy="404" r="2" fill="none" stroke="currentColor" stroke-width="1"/>
<circle cx="115" cy="404" r="2" fill="none" stroke="currentColor" stroke-width="1"/>
<circle cx="135" cy="404" r="2" fill="none" stroke="currentColor" stroke-width="1"/>
<circle cx="155" cy="404" r="2" fill="none" stroke="currentColor" stroke-width="1"/>
<circle cx="175" cy="404" r="2" fill="none" stroke="currentColor" stroke-width="1"/>
<circle cx="225" cy="404" r="2" fill="none" stroke="currentColor" stroke-width="1"/>
<circle cx="245" cy="404" r="2" fill="none" stroke="currentColor" stroke-width="1"/>
<circle cx="265" cy="404" r="2" fill="none" stroke="currentColor" stroke-width="1"/>
<circle cx="285" cy="404" r="2" fill="none" stroke="currentColor" stroke-width="1"/>
<circle cx="305" cy="404" r="2" fill="none" stroke="currentColor" stroke-width="1"/>
<text x="75" y="430" text-anchor="middle" font-size="10" fill="currentColor">18</text>
<circle cx="30" cy="426" r="2" fill="none" stroke="currentColor" stroke-width="1"/>
<circle cx="55" cy="426" r="2" fill="none" stroke="currentColor" stroke-width="1"/>
<circle cx="95" cy="426" r="2" fill="none" stroke="currentColor" stroke-width="1"/>
<circle cx="115" cy="426" r="2" fill="none" stroke="currentColor" stroke-width="1"/>
<circle cx="135" cy="426" r="2" fill="none" stroke="currentColor" stroke-width="1"/>
<circle cx="155" cy="426" r="2" fill="none" stroke="currentColor" stroke-width="1"/>
<circle cx="175" cy="426" r="2" fill="none" stroke="currentColor" stroke-width="1"/>
<circle cx="225" cy="426" r="2" fill="none" stroke="currentColor" stroke-width="1"/>
<circle cx="245" cy="426" r="2" fill="none" stroke="currentColor" stroke-width="1"/>
<circle cx="265" cy="426" r="2" fill="none" stroke="currentColor" stroke-width="1"/>
<circle cx="285" cy="426" r="2" fill="none" stroke="currentColor" stroke-width="1"/>
<circle cx="305" cy="426" r="2" fill="none" stroke="currentColor" stroke-width="1"/>
<text x="75" y="452" text-anchor="middle" font-size="10" fill="currentColor">19</text>
<circle cx="30" cy="448" r="2" fill="none" stroke="currentColor" stroke-width="1"/>
<circle cx="55" cy="448" r="2" fill="none" stroke="currentColor" stroke-width="1"/>
<circle cx="95" cy="448" r="2" fill="none" stroke="currentColor" stroke-width="1"/>
<circle cx="115" cy="448" r="2" fill="none" stroke="currentColor" stroke-width="1"/>
<circle cx="135" cy="448" r="2" fill="none" stroke="currentColor" stroke-width="1"/>
<circle cx="155" cy="448" r="2" fill="none" stroke="currentColor" stroke-width="1"/>
<circle cx="175" cy="448" r="2" fill="none" stroke="currentColor" stroke-width="1"/>
<circle cx="225" cy="448" r="2" fill="none" stroke="currentColor" stroke-width="1"/>
<circle cx="245" cy="448" r="2" fill="none" stroke="currentColor" stroke-width="1"/>
<circle cx="265" cy="448" r="2" fill="none" stroke="currentColor" stroke-width="1"/>
<circle cx="285" cy="448" r="2" fill="none" stroke="currentColor" stroke-width="1"/>
<circle cx="305" cy="448" r="2" fill="none" stroke="currentColor" stroke-width="1"/>
<line x1="200" y1="40" x2="200" y2="456" stroke="currentColor" stroke-width="1" stroke-dasharray="3 4"/>
<path d="M30 250 L95 250" fill="none" stroke="currentColor" stroke-width="2.5" stroke-linejoin="round"/><circle cx="30" cy="250" r="4" fill="currentColor" stroke="currentColor" stroke-width="1.5"/><circle cx="95" cy="250" r="4" fill="currentColor" stroke="currentColor" stroke-width="1.5"/>
<rect x="178" y="244" width="44" height="56" rx="4" fill="none" stroke="currentColor" stroke-width="2.5"/><circle cx="200" cy="272.0" r="9" fill="none" stroke="currentColor" stroke-width="2"/><circle cx="175" cy="250" r="4" fill="currentColor" stroke="currentColor" stroke-width="1.5"/><circle cx="225" cy="250" r="4" fill="currentColor" stroke="currentColor" stroke-width="1.5"/><circle cx="175" cy="294" r="4" fill="currentColor" stroke="currentColor" stroke-width="1.5"/><circle cx="225" cy="294" r="4" fill="currentColor" stroke="currentColor" stroke-width="1.5"/>
<line x1="245" y1="294" x2="245" y2="382" stroke="currentColor" stroke-width="2"/><rect x="239" y="320.0" width="12" height="36" rx="4" fill="none" stroke="currentColor" stroke-width="2"/><line x1="239" y1="328.0" x2="251" y2="328.0" stroke="currentColor" stroke-width="2"/><line x1="239" y1="335.0" x2="251" y2="335.0" stroke="currentColor" stroke-width="2"/><line x1="239" y1="342.0" x2="251" y2="342.0" stroke="currentColor" stroke-width="2"/><circle cx="245" cy="294" r="4" fill="currentColor" stroke="currentColor" stroke-width="1.5"/><circle cx="245" cy="382" r="4" fill="currentColor" stroke="currentColor" stroke-width="1.5"/><text x="234" y="342.0" text-anchor="end" font-size="11" fill="currentColor" font-weight="bold">270 Ω</text>
<line x1="265" y1="382" x2="265" y2="404" stroke="currentColor" stroke-width="2"/><circle cx="279" cy="393.0" r="11" fill="none" stroke="currentColor" stroke-width="2"/><line x1="265" y1="393.0" x2="268" y2="393.0" stroke="currentColor" stroke-width="2"/><circle cx="265" cy="382" r="4" fill="currentColor" stroke="currentColor" stroke-width="1.5"/><circle cx="265" cy="404" r="4" fill="currentColor" stroke="currentColor" stroke-width="1.5"/><text x="295" y="390.0" text-anchor="start" font-size="11" fill="currentColor" font-weight="bold">LED</text><text x="295" y="403.0" text-anchor="start" font-size="9" fill="currentColor">long leg up</text>
<path d="M305 404 L305 448 L55 448" fill="none" stroke="currentColor" stroke-width="2.5" stroke-linejoin="round"/><circle cx="305" cy="404" r="4" fill="currentColor" stroke="currentColor" stroke-width="1.5"/><circle cx="55" cy="448" r="4" fill="currentColor" stroke="currentColor" stroke-width="1.5"/>
<rect x="90" y="488" width="160" height="36" rx="4" fill="none" stroke="currentColor" stroke-width="2"/>
<text x="170" y="511" text-anchor="middle" font-size="12" fill="currentColor">3 × AA pack, 4.5 V</text>
<path d="M90 498 L30 498 L30 448" fill="none" stroke="currentColor" stroke-width="2.5" stroke-linejoin="round"/>
<text x="98" y="502" text-anchor="start" font-size="13" fill="currentColor">+</text>
<path d="M90 516 L55 516 L55 448" fill="none" stroke="currentColor" stroke-width="2.5" stroke-dasharray="6 3" stroke-linejoin="round"/>
<text x="98" y="520" text-anchor="start" font-size="13" fill="currentColor">−</text>
<circle cx="30" cy="448" r="4" fill="currentColor" stroke="currentColor" stroke-width="1.5"/>
<circle cx="55" cy="448" r="4" fill="currentColor" stroke="currentColor" stroke-width="1.5"/>
</svg>
<figcaption>In at one corner of the button, out at the opposite corner.</figcaption>
</figure>

In words: your finger closes the gap, current leaves the diagonal corner, and every branch after it wakes up. With two branches, each takes its own 9.6 mA through the one button, so the button carries 19.3 mA.

## Project finish

Clear the board. Build the two-light call button from your own sketch of the schematic.

Test it: off at rest, both bright on press, one still works with the other pulled out.

## Chapter quiz

1. In series, which is the same in every part: voltage or current?
2. Two 1 kΩ resistors in parallel make what value?
3. Both LEDs glow faintly and you wanted bright. What did you likely build?
4. Your LED is on without touching the button. Fix it.
5. From chapter 1: which colour bands are on 270 Ω?
6. Design choice: a porch sign with two red LEDs on 4.5 V. Series with 68 Ω, or parallel with two 270 Ω? Say why.

<details><summary>Answers</summary>

1. Current. Voltage is the one shared out.
2. 500 Ω. Two equal resistors side by side make half of one.
3. Two LEDs in series on the 270 Ω resistor.
4. You wired across a joined pair. Use diagonal legs.
5. Red, violet, brown, then gold.
6. Parallel. It stays near 9.6 mA per LED as cells and parts vary. Series draws half the current, which saves cells, but 0.7 V of spare voltage makes brightness swing and fade.

</details>
