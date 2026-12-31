# Example course: Git basics

This is a short sample of what the course skills produce. It was written from scratch for this repo. A real
chapter runs 10 to 20 hours; these two are cut down to about an hour each so you can read the whole thing.

## Learner brief

- Who is learning: someone who writes files on a computer and has used a terminal a few times.
- What they know: folders, files, running a command. No Git.
- At the end they can: save versions of a folder, undo an unsaved edit, try an idea on a branch and merge it.
- Deadline and optional topics: none. Remotes and hosting are left out.

## Table of contents

| No. | Chapter | What you build | Hours | Needs | Why here |
|---|---|---|---|---|---|
| 1 | [Save versions of your work](01-save-your-work.md) | A recipe folder with a readable history | 1 | none | Everything else needs commits |
| 2 | [Try an idea without breaking what works](02-try-an-idea.md) | A spicy version of a recipe, merged back | 1 | 1 | A branch points at a commit |

The pilot chapter is chapter 1.

## Questions and their home chapter

| No. | Question | Home |
|---|---|---|
| 1 | What is a commit? | 1 |
| 2 | Why is there a step between editing and committing? | 1 |
| 3 | How do I undo an edit I have not staged? | 1 |
| 4 | What is a branch? | 2 |
| 5 | What is a merge conflict and how do I fix one? | 2 |

5 questions, 5 with a home.

## Sources

From the Pro Git book. You need Git 2.28 or newer, for `git init -b`.

### Chapter 1: Save versions of your work

#### Part 1: A commit is a saved version

- [What is Git?](https://git-scm.com/book/en/v2/Getting-Started-What-is-Git%3F)

#### Part 2: The staging area is where you pick

- [Recording changes to the repository](https://git-scm.com/book/en/v2/Git-Basics-Recording-Changes-to-the-Repository)

### Chapter 2: Try an idea without breaking what works

#### Part 1: A branch is a movable label

- [Branches in a nutshell](https://git-scm.com/book/en/v2/Git-Branching-Branches-in-a-Nutshell)

#### Part 2: Merge the idea back

- [Basic branching and merging](https://git-scm.com/book/en/v2/Git-Branching-Basic-Branching-and-Merging)

#### Part 3: Fix a conflict

- [Basic branching and merging](https://git-scm.com/book/en/v2/Git-Branching-Basic-Branching-and-Merging)
