# Light an LED safely on a breadboard

## Learner brief

- Who is learning: Sam, a made-up hands-on tinkerer who loses focus in long text and has 20 minutes at a sitting.
- What they know: how to change batteries and follow flat-pack furniture drawings. No electronics yet.
- At the end they can: build an LED circuit with a button, pick its resistor, and find a fault with a multimeter.
- Deadline and optional topics: no deadline. No soldering, no mains, no microcontrollers.
- Style preset: hardware

## Table of contents

| No. | Chapter | What you build | Hours | Needs | Why here |
|---|---|---|---|---|---|
| 1 | [Light one LED without cooking it](01-light-one-led.md) | A "power is on" lamp | 1 | none | Gives a lit LED on day one |
| 2 | [Add a button, then a second LED](02-button-series-parallel.md) | A two-light call button | 1 | 1 | Changes the lamp you already have |
| 3 | [Measure it and find the fault](03-measure-and-fix.md) | A fault hunt | 1 | 1, 2 | Needs working circuits to measure |

## Questions and their home chapter

| No. | Question | Home |
|---|---|---|
| 1 | Which breadboard holes are joined? | 1 |
| 2 | Why does an LED need a resistor? | 1 |
| 3 | How do you pick the resistor value? | 1 |
| 4 | How do you read the colour bands? | 1 |
| 5 | Which legs of a four-leg button do you use? | 2 |
| 6 | What happens to voltage and current in series and in parallel? | 2 |
| 7 | Why does each parallel LED get its own resistor? | 2 |
| 8 | Why won't three red LEDs in series light on 4.5 V? | 2 |
| 9 | How do you measure voltage? | 3 |
| 10 | How do you measure resistance and continuity? | 3 |
| 11 | How do you measure current without blowing the fuse? | 3 |
| 12 | How do you find the fault in a dark circuit? | 3 |

## Sources

### Chapter 1

#### Part 1: The breadboard is already wired inside

- [Adafruit: Breadboards for Beginners](https://learn.adafruit.com/breadboards-for-beginners.md?view=all): five-hole rows, split rails, 30 rows on a half board, solid 22 AWG wire.
- [Wikipedia: Breadboard](https://en.wikipedia.org/wiki/Breadboard): 2.54 mm hole spacing and the notch down the middle.

#### Part 2: The resistor sets the current

- [Kingbright WP7113ID datasheet](https://www.kingbrightusa.com/images/catalog/SPEC/WP7113ID.pdf): 1.9 V typical and 2.3 V maximum at 10 mA, 30 mA limit, 5 V reverse limit.
- [Adafruit: Forward Voltage and KVL](https://learn.adafruit.com/all-about-leds/forward-voltage-and-kvl?view=all): the resistor and LED share the supply voltage and carry the same current.
- [Adafruit: Circuits from scratch](https://learn.adafruit.com/lets-put-leds-in-things/from-scratch): the resistor sum, rounding up, three 1.5 V cells make 4.5 V.
- [Adafruit: What are LEDs used for](https://learn.adafruit.com/all-about-leds/what-are-leds-used-for?view=all): long leg is plus, an LED without a resistor died.
- [Wikipedia: E series of preferred numbers](https://en.wikipedia.org/wiki/E_series_of_preferred_numbers): stocked resistor values.
- [Wikipedia: Resistor](https://en.wikipedia.org/wiki/Resistor): quarter watt parts and the power sum.
- [Adafruit: Multimeters, voltage](https://learn.adafruit.com/multimeters/voltage?view=all): a new alkaline cell read 1.588 V.

#### Part 3: Read the bands, then plug it in

- [Kingbright WP7113ID datasheet](https://www.kingbrightusa.com/images/catalog/SPEC/WP7113ID.pdf): 1.9 V typical and 2.3 V maximum at 10 mA, 30 mA limit, 5 V reverse limit.
- [Adafruit: What are LEDs used for](https://learn.adafruit.com/all-about-leds/what-are-leds-used-for?view=all): long leg is plus, an LED without a resistor died.
- [Wikipedia: Electronic color code](https://en.wikipedia.org/wiki/Electronic_color_code): band digits, multipliers and tolerances.

### Chapter 2

#### Part 1: A button is a gap you can close

- [Omron B3F tactile switch datasheet](https://cdn-shop.adafruit.com/datasheets/B3F-1000-Omron.pdf): 6 mm switches, terminal drawings, about a million operations.
- [Tinkered: Push button guide](https://www.tinkered.ai/components/push-button): legs joined in pairs, use diagonal legs.

#### Part 2: Series shares the voltage

- [Wikipedia: Series and parallel circuits](https://en.wikipedia.org/wiki/Series_and_parallel_circuits): current and voltage rules, resistor sums.
- [Wikipedia: LED circuit](https://en.wikipedia.org/wiki/LED_circuit): one resistor per series string, parallel LEDs share badly.
- [Kingbright WP7113ID datasheet](https://www.kingbrightusa.com/images/catalog/SPEC/WP7113ID.pdf): the LED voltage used in the series table.

#### Part 3: Parallel gives each LED the full voltage

- [Wikipedia: Series and parallel circuits](https://en.wikipedia.org/wiki/Series_and_parallel_circuits): current and voltage rules, resistor sums.
- [Wikipedia: LED circuit](https://en.wikipedia.org/wiki/LED_circuit): one resistor per series string, parallel LEDs share badly.
- [Adafruit: Circuits from scratch](https://learn.adafruit.com/lets-put-leds-in-things/from-scratch): each parallel LED gets its own resistor.

### Chapter 3

#### Part 1: Volts, with the power on

- [Adafruit: Multimeters, voltage](https://learn.adafruit.com/multimeters/voltage?view=all): DC ranges on real cells.
- [Adafruit: Collin's Lab multimeter transcript](https://learn.adafruit.com/collins-lab-multimeters/transcript?view=all): choose the lowest range above the expected voltage.

#### Part 2: Ohms, beeps and milliamps

- [Fluke 12E users manual](https://media.fluke.com/1f3fb1e3-f623-49e3-959e-b10800c0f119_original%20file.pdf): beep under 50 Ω, diode test voltage, fuses, power off for ohms, current in series.
- [Fluke: How to test for continuity](https://www.fluke.com/en-us/learn/blog/digital-multimeters/how-to-test-for-continuity): lead positions, and a 40 Ω beep point.
- [Adafruit: Multimeters, continuity](https://learn.adafruit.com/multimeters/continuity.md): test unpowered, touch probes first.
- [Adafruit: Multimeters, resistance](https://learn.adafruit.com/multimeters/resistance): take the part out of circuit, what OL means.
- [Adafruit: Multimeters, current](https://learn.adafruit.com/multimeters/current): break the circuit, start on the high range.
- [Wikipedia: Multimeter](https://en.wikipedia.org/wiki/Multimeter): fuses and input impedance.
