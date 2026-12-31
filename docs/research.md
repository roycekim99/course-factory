# What the course factory is built on

Checked December 30, 2026. This has two parts: how people learn new technical material, which shaped the
first-run interview, and how course sites in each field look, which shaped the style presets.

## Learning styles

The popular idea is that each person is a visual, auditory or hands-on learner and learns best when lessons
match. The test for it is strict: one group has to do best with one method and another group with a different
method. [Pashler and colleagues (2008)](https://doi.org/10.1111/j.1539-6053.2009.01038.x) found no adequate
evidence for that and advised against building learning-style tests into teaching.
[A 2024 meta-analysis](https://doi.org/10.3389/fpsyg.2024.1428732) of 21 studies and 1,712 people did find a
small average gain from matching (g = 0.31), but only 26% of the outcome measures showed the crossover the idea
needs, and the authors judged the studies weak and the gain too small and too rare to be worth it. So this
package never labels anyone. It asks what you prefer, uses that to decide what comes first, and gives everyone
drawings and examples where the material calls for them.

## What does help

What you already know changes what helps.
[A meta-analysis of 60 experiments](https://doi.org/10.1016/j.learninstruc.2025.102142) found that beginners
learn more with a lot of guidance (d = 0.51) and experienced people learn more with less (d = -0.43 for the
guided version). This is why the interview asks where you are, and why the answer changes how much is worked
out for you.

Worked examples help, with a medium effect in mathematics
([Barbieri and colleagues, 2023](https://doi.org/10.1007/s10648-023-09745-1), g = 0.48). We are carrying that
over to technical subjects, which the study did not test.

Testing yourself and spacing practice out were rated the most useful of ten study techniques in
[Dunlosky and colleagues (2013)](https://doi.org/10.1177/1529100612453266), and rereading and highlighting were
rated low. That is why every course has checks, whatever the profile says.

Pictures with words tend to beat words alone. The large figures often quoted come from one lab
([Mayer's principles](https://www.unh.edu/teaching-learning-resource-hub/sites/default/files/media/2023-06/itow-research-based-principles-for-designing-multimedia-instruction-mayer.pdf)),
so expect less than they suggest.

## Top down or bottom up

We found no study that settles this for adults learning technical subjects alone. There is support nearby.
Giving an overview first helps learning and memory in a
[review of 135 studies of advance organizers](https://doi.org/10.3102/00028312017002211). Teaching through
whole real tasks did well in a [meta-analysis of the 4C/ID model](https://doi.org/10.1007/s10984-021-09373-y)
(d = 0.79, 12 studies that differ a lot from each other). Trying a problem before being taught it also helped
in [53 studies](https://doi.org/10.3102/00346543211019105) (g = 0.36), mostly in school and university settings,
and not for young children. So all three starting orders in the interview are reasonable, and the default is the
overview first.

## Preferences are not the same as learning

In [a randomized physics course](https://doi.org/10.1073/pnas.1821936116), students in the active sections
learned more and felt they had learned less. A person's answers are a good place to start and a poor final
word, which is why the pilot chapter is followed by "what was hard?".

## How many questions

No study gives the right number for a learning interview. What we have:

- Longer surveys get fewer people to start and finish, and later answers get faster and shorter. This is from a
  [web survey experiment](https://doi.org/10.1093/poq/nfp031) comparing stated lengths of 10, 20 and 30 minutes,
  much longer than ours.
- [SurveyMonkey's data from 100,000 surveys](https://www.surveymonkey.com/curiosity/survey_questions_and_completion_rates/)
  shows drop-off rising fastest over the first 15 questions.
- Some product companies advise [three to five onboarding questions](https://www.appcues.com/blog/user-onboarding-surveys).
  That is advice from a vendor with no published data behind it.
- Choice raised motivation, most with two to four choices in a row, in
  [41 studies](https://doi.org/10.1037/0033-2909.134.2.270). Those were choices during a task, so this is only a
  loose guide.

We chose seven, as a judgment: each one changes something in the course, all can be skipped, the whole thing
takes about two minutes, and later courses ask only two. A question that changes nothing gets cut.

## Telling preferences apart, and asking kindly

People's ratings of their own ability match test results only moderately (a
[summary of 22 meta-analyses](https://doi.org/10.1177/1745691613518075) puts the average correlation at .29,
and it is higher when the rating is about one specific area). So the interview asks what you have done with the
topic, with concrete options, and does not ask you to rate yourself. That concrete options work better is our
reasoning; we found no head-to-head test.

The wording rules (say there are no wrong answers, allow skipping, ask about wishes and experience, never name a
type, show the answers back) come from ordinary interviewing practice. We found no study that tests them for
this use. They have also not yet been tested with learners using this package.

## How course sites look

On December 30, 2026 we read the public stylesheets of course and publication sites and counted the fonts and
strong colours in them. 39 of the 48 addresses tried had something to read; the rest refused automated requests
or had no usable colours or fonts. A count of stylesheet colours includes code highlighting and framework
defaults, so treat it as a sketch of each brand. Blue was the leading accent on 15 of 37 sites with a
measurable accent, and Inter was the most common named font.

| Field | What we saw | Preset choice |
|---|---|---|
| Software | [boot.dev](https://www.boot.dev): DM Sans, gold. [Supabase docs](https://supabase.com/docs): Inter and Manrope, emerald on near-black. [MDN](https://developer.mozilla.org): Inter, JetBrains Mono. [freeCodeCamp](https://www.freecodecamp.org): Lato, blue. [egghead](https://egghead.io): Nunito, Caveat, warm yellow | Inter, green accent, compact |
| Product management | [Lenny's Newsletter](https://www.lennysnewsletter.com): Spectral serif, gold and orange. [Product School](https://productschool.com): Saans, blue. [Reforge](https://www.reforge.com): ABC Diatype and Inter, blue. [Maven](https://maven.com): Graphik with serifs, coral. [SVPG](https://www.svpg.com): Open Sans, Lato | Serif headings on warm white, blue accent |
| Data and AI | [DeepLearning.AI](https://www.deeplearning.ai): Geist, pink and teal. [Hugging Face Learn](https://huggingface.co/learn): Source Sans, IBM Plex Mono, purple. [fast.ai](https://www.fast.ai): IBM Plex | Source Sans 3, violet accent |
| Design | [IxDF](https://www.interaction-design.org): Arimo, Source Serif, blue. [Refactoring UI](https://refactoringui.com): Inter, blue. [Shift Nudge](https://shiftnudge.com): Soehne, red. [DesignCode](https://designcode.io): Inter and Geist, violet on black | Inter, violet accent, roomy |
| Finance | [CFI](https://corporatefinanceinstitute.com): Utopia serif and Inter, navy. [Wall Street Prep](https://www.wallstreetprep.com): Inter, blue and teal. [Khan Academy](https://www.khanacademy.org): Inter, blue. [BIWS](https://breakingintowallstreet.com): Inter, red and navy. [Varsity](https://zerodha.com/varsity/): Inter | Serif headings, navy accent, compact |
| Health | [NHS](https://www.nhs.uk): Frutiger, NHS blue. [AMBOSS](https://www.amboss.com): Lato, deep teal. [Huberman Lab](https://www.hubermanlab.com): Inter, sky blue. [Kenhub](https://www.kenhub.com): Pluto Sans, yellow and green. [Lecturio](https://www.lecturio.com): Noto Sans, green | Source Sans 3, deep teal, roomy |
| Hardware, audio and video | [Arduino docs](https://docs.arduino.cc): Typonine and Open Sans, teal. [SparkFun Learn](https://learn.sparkfun.com): Montserrat, Open Sans, teal. [Adafruit Learn](https://learn.adafruit.com): Proxima Nova, blue. [AVIXA](https://www.avixa.org): Euclid and Apercu, red | Open Sans, teal accent, compact |
| Cooking and hobbies | [America's Test Kitchen](https://www.americastestkitchen.com): Proxima Nova with serifs, tomato red. [King Arthur Baking](https://www.kingarthurbaking.com): Brandon Grotesque, red. [Just One Cookbook](https://www.justonecookbook.com): Mencken serif. [Joshua Weissman](https://www.joshuaweissman.com): Poppins, Lora. [Budget Bytes](https://www.budgetbytes.com): Montserrat, yellow | Lora headings on cream, deep red, roomy |

The presets are our own picks that lean on those patterns. They use freely licensed fonts, and no brand's exact
palette. The dark colours and the density settings are design judgment and were not measured. Every text and
accent colour reaches a 4.5:1 contrast on its background, which `scripts/check.sh` checks.

The default preset is Inter on white with a blue accent, because those were the most common in the sample.
