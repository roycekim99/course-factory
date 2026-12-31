# Course factory

Five skills for an AI coding agent that build a course on whatever you want to learn, top down.

I built this to learn new material fast. When I learn top down I see the whole system first, then I open one
part at a time, and each part comes with a small project and a question I have to answer before I see the
answer. I got tired of asking for that shape again every time, so I wrote it down as skills an agent can follow.

![The course factory pipeline: a learner brief, source research, a course map, a pilot chapter, then chapters, diagrams, quizzes, an editing pass and release](docs/course-factory-diagram.png)

<sub><i>How a course gets built. The course-builder skill runs the steps and calls the other four.</i></sub>

## The five skills

| Skill | What it does |
|---|---|
| `course-builder` | The entry point. Asks about the learner, researches, runs the other four in order |
| `course-toc-design` | Splits the topic into chapters and puts them in order |
| `course-chapter-writing` | Writes a chapter: big picture, project, parts, the picture again, quiz |
| `course-visuals` | Decides when a diagram helps and which kind |
| `course-quizzes` | Writes questions with hidden answers |

The part I would not skip is the pilot chapter. The agent writes one chapter and shows it to you, you say what
does not work for you, and only then does it write the rest.

## A course I built with it

- [FDE (forward deployed engineer) course](https://artifacts.roycekim.com/FDE-Course-v2-20261230)

To see the Markdown the skills produce, read the [Git basics example](examples/git-basics/README.md) in this repo.

## Turn a course into a website

The skills write your course as Markdown, and one command turns that folder into a website:

```bash
scripts/build-site.sh examples/git-basics /tmp/git-site
# then open /tmp/git-site/index.html
```

You get an overview page, a table of contents, and for each chapter an opening page, one page per part and
a finish page with the quiz. A chapter or part page has the table of contents on the left with a small graph
of the pages around it, a list of the page's sections on the right, what you can do after at the top, and the
sources at the bottom. Quiz answers stay closed until you open them. The pages follow your device's light or
dark setting, and a button switches between them. The `theme`, `language` and `density` settings in your learner
profile and style preset do not reach the website yet, so it opens in your device's theme even if your profile
says `light` or `dark`. The links are relative, so you can open the pages from any
folder or put them on any web server.

The command builds into a new or empty folder, or over a site it built before. It leaves any other folder
alone, so change the Markdown and run it again instead of editing the HTML.

The learner brief in the course's `README.md` is left off the website, so what it says about you stays in
the Markdown. Under `## Sources`, give each chapter a `### Chapter N` heading and put each part's links under a
`#### Part M` heading below it. A page shows only its own links: a part page shows the links under its
`#### Part M` heading, and the chapter's opening page shows the links that sit directly under `### Chapter N`.
A link you write in a page's own text is listed on that page too, and it is the only way the finish page gets
sources. Lines above the first `###` heading go on every page that has sources, and the overview shows the whole list.
If some chapters get no links, the build prints one line naming them. If a heading under `## Sources` matches no
chapter or part, it prints one line naming the heading, and those links show on the overview only.

The colours and fonts follow the `Style preset:` line in the course's learner brief. `--style` on the command
wins over that line and takes a preset name such as `finance` or the path of your own `.yaml` file. With no
preset, or with `default`, the pages keep the builder's own look. Fonts are not downloaded, so a preset's fonts
show only on a computer that has them. `--title` changes the name in the top bar.

The same command also builds a course source, which is a folder of hand-written HTML pages with `data/` and
`content/` in it. The format is described at the top of [render/build.py](render/build.py).

It needs Python 3.10 or newer. Diagrams written in Mermaid are drawn in the browser by a script
from a public CDN, so offline you see their text instead.

## Install

You need an agent that reads skills folders, such as Claude Code.

```bash
git clone https://github.com/roycekim99/course-factory.git
cd course-factory
./install.sh --dry-run     # see what it will do
./install.sh               # installs into ~/.claude/skills
```

Other options:

```bash
./install.sh --target ~/.agents/skills   # another skills folder
./install.sh --link                      # symlink, so git pull updates the skills
./install.sh --force                     # replace skills with the same names
```

To do it by hand, copy the five folders (`-L` brings the interview, styles, templates and example with course-builder):

```bash
mkdir -p ~/.claude/skills
cp -RL skills/* ~/.claude/skills/
```

The script needs bash. On Windows, use WSL. `skills/course-builder` holds symlinks, so a copy made in a file
manager can lose the interview, styles, templates, example and site builder.

## Your first run

Start a new session in an empty folder and say what you want to learn:

> Use the course-builder skill. I want to learn how DNS works. I know basic networking, and by the end I want
> to be able to debug a domain that does not resolve.

No topic yet? Say `Use the course-builder skill` and nothing else. The agent says what it does, then helps you
find a topic or shows you a sample course first.

The agent asks what it still needs to know, then gives you a table of contents and the first chapter. Read the
chapter, say what to change, and ask for the next one.

## How it fits you

The first time, the agent asks up to seven short questions about what you want from the course, what you already know, how you like to
start, your time and anything that makes reading harder. You can skip any of them. It saves the answers that
are about you to `~/.config/course-factory/learner.yaml`, which you can edit or delete, and later courses only
ask about the goal and your starting point. The questions are in [onboarding/questions.md](onboarding/questions.md)
and the reasons for them in [docs/research.md](docs/research.md).

Each field has a style preset in [styles/](styles/) with light and dark colours, fonts and spacing. To make your
own, copy one, change it and put its path in the `style` line of your profile. The course website uses
their colours and fonts; the Markdown itself looks however your viewer shows it.

A Markdown course always has the same files and headings, checked by `scripts/check-output.sh <folder>`. The
words inside will differ from one person and one run to the next.

## Using Duet as your instructor

Once you have a chapter page, you can have [Claude Duet](https://claude.ai/duet) talk you through it. Duet is
Anthropic's agent app, and it needs a paid Claude plan
([getting started](https://support.claude.com/en/articles/17631495-get-started-with-claude-duet)).

1. Open Duet and sign in.
2. Give it the page: attach the chapter file or paste its text.
3. Ask it to teach, by typing or with a voice message: "Teach me this page like an instructor. Go one part at a
   time, ask me the check before you move on, and do not show the answer until I try."
4. When an idea catches you, go deeper on it: "Why does that work?", "Give me an example from my job",
   "What breaks if I skip it?"
5. Say "back to the page" when you are done with the side question.

## Folder layout

```text
skills/                 the five skills, one folder each
manifest.json           the list of skills in this package
onboarding/             the first-run interview and an example profile
styles/                 default and per-field style presets
templates/              the fixed course shape
examples/git-basics/    a small course made with them
examples/<preset>/      a short course per style preset, plus extras like sailing, shown on the site with how it was built
docs/                   the pipeline picture and the research
scripts/check.sh        privacy scan and test install
scripts/check-output.sh checks a generated course
scripts/build-site.sh   turns a course into a website
render/                 the code and stylesheet behind it
site/                   the project site's pages and its build script
deploy/                 how the project site is put on a server
tests/                  tests for the two builds and the first-run questions
install.sh              installer
CONTEXT.md              the words the skills use
```

## Contributing / CI

Run `scripts/check.sh` and `python3 -m unittest discover -s tests` before you send a change. CI runs both on every
pull request and push, along with the example course check, a build of the example course as a website, and the project
site build with its link check. A merge to
`main` deploys a staging copy of the site, and the public site only takes a build that passed there.

## License

[MIT](LICENSE), copyright 2026 Royce Kim.
