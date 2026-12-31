# Course factory: the words

A learner says what they want to be able to do. The skills research the topic, lay out the course, write one
pilot chapter, take the learner's comments, then write the rest with visuals and quizzes. On the first run an onboarding interview saves a learner profile, and each course gets a
style preset. The core is the
method in `skills/`; the install script, the example and the render step support it.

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
| step 0 | What comes before onboarding when there is no topic: what the skill does and three choices | welcome screen, menu |
| learner profile | The saved answers about how a learner likes to work, reused for every course | learning style, persona |
| learner brief | The goal and starting point for one course, at the top of its README | requirements |
| style preset | The colours, fonts and spacing for one field, as tokens | theme pack, skin |
| site | The public pages about the course factory, built from `site/content/` | app, portal |
| design language | The shared site rules for typography, spacing, surfaces and controls | style preset |
| preset page | The site's page for one example course. Each style preset has one named after it; a further example borrows a preset | demo, template page |
| example course | A finished course in `examples/<name>/`, built by the skills. A preset page introduces one, and `git-basics` is the small one shown to someone who asks for a sample course first | demo, demo course, snippet |
| how it was built | The panel on a preset page: setup answers, research notes, pilot review and sources read, from the example course's folder | about box |
| draft | A preset page that is not finished (`draft: yes` in its file). The site does not build or link it | placeholder, hidden page |
| cover art | The image that introduces a site page and its subject | visual, which teaches an idea |
| staging | The copy of the site that a merge deploys first, hidden from search engines | preview, test server |
| prod | The public copy of the site, which only takes a build that passed on staging | live |
| render step | The plain-code step that turns a course folder into a course site (`scripts/build-site.sh`) | generator, exporter |
| course site | The web pages of one course that the render step writes: an overview, a table of contents, and per chapter an opening page, one page per sub chapter and a finish page. Each `## Part` of a Markdown chapter becomes a sub chapter page. Not the same as the site | website, app |
| course source | The folder the render step reads when a course has its own HTML pages: `data/` and `content/`. A Markdown course is turned into one first | project |
| quiz | Questions with hidden answers | test, exam |
| check | One question or command that shows an idea landed | assessment |

## Rules that always hold

- The table of contents exists before any chapter.
- A chapter uses only what earlier chapters taught.
- Every collected question has exactly one home chapter.
- Answers stay hidden until the reader opens them.
- The course site never shows the learner brief.
- A page of the course site shows only its own sources: the ones the README lists under that page's heading and the links in its own text. The overview shows every source.
- The render step is plain code. It makes no AI calls, and it replaces only a folder it built itself.
- A Markdown course has the headings in `templates/`, whatever the learner profile says.
- The learner is never labelled with a learning style.
- Every style preset has exactly one preset page of its own name. A draft is never published.
- A source listed by an example course is a page the agent opened and read.
- Prod takes only a build that passed the staging check.
