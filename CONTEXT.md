# Course factory: the words

A learner says what they want to be able to do. The skills research the topic, lay out the course, write one
pilot chapter, take the learner's comments, then write the rest with visuals and quizzes. On the first run an onboarding interview saves a learner profile, and each course gets a
style preset. The core is the
method in `skills/`; the install script and the example support it.

| Word | What it means | Do not call it |
|---|---|---|
| learner | The person the course is for | student, user |
| course | Everything built for one learner goal | curriculum, program |
| course part | A group of chapters that answers one newcomer question | module, unit |
| chapter | The work that produces one thing the learner can show | lesson |
| sub chapter | One sitting inside a chapter, one new idea and one check | topic |
| part | One idea inside a chapter page; a big part is a sub chapter | block |
| pilot chapter | The first chapter built, shown to the learner before the rest | sample, draft |
| home chapter | The one chapter where a collected question is answered in full | owner |
| visual | A figure, table, worked example or annotated code that teaches one idea | graphic, decoration |
| onboarding | The first-run interview, seven questions | intake form, assessment, style test |
| learner profile | The saved answers about how a learner likes to work, reused for every course | learning style, persona |
| learner brief | The goal and starting point for one course, at the top of its README | requirements |
| style preset | The colours, fonts and spacing for one field, as tokens | theme pack, skin |
| site | The public pages about the course factory, built from `site/content/` | app, portal |
| preset page | The site's example course page for one style preset | demo, template page |
| staging | The copy of the site that a merge deploys first, hidden from search engines | preview, test server |
| prod | The public copy of the site, which only takes a build that passed on staging | live |
| quiz | Questions with hidden answers | test, exam |
| check | One question or command that shows an idea landed | assessment |

## Rules that always hold

- The table of contents exists before any chapter.
- A chapter uses only what earlier chapters taught.
- Every collected question has exactly one home chapter.
- Answers stay hidden until the reader opens them.
- A Markdown course has the headings in `templates/`, whatever the learner profile says.
- The learner is never labelled with a learning style.
- Every style preset has exactly one preset page.
- Prod takes only a build that passed the staging check.
