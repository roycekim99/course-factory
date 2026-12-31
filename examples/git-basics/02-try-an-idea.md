# Chapter 2: Try an idea without breaking what works

After this chapter you can try a change on its own branch, merge it when you like it, and fix a merge conflict.

## The whole picture

```mermaid
gitGraph
  commit id: "fried rice"
  commit id: "scallion"
  branch spicy
  commit id: "chili"
  checkout main
  commit id: "toast"
  merge spicy
```

*A branch lets two versions grow side by side and join later.*

In words: `main` has two commits, `spicy` starts there and adds chili, `main` adds toast, then `spicy` is
merged into `main`, which now has both.

## The project

Your friend wants a spicy fried rice and you are not sure it will be good. Build it on a branch, then merge it.
It is done when `git branch --merged main` lists `spicy` and the recipe on `main` has the chili in it.

Start with the `recipes` folder from chapter 1, with nothing left uncommitted.

## Guess first

1. You make a branch and commit on it. What happens to the files on `main`?

<details><summary>Answer</summary>

Nothing. The commit belongs to the branch you are on. Part 1 shows this.

</details>

## Part 1: A branch is a movable label

A branch is a name that points at one commit and moves forward when you commit on it. Without one, a half
finished idea sits in the same line as the version you cook from.

```bash
git switch -c spicy                  # make the branch and move to it
echo "chili" >> fried-rice.txt
git commit -am "Add chili"           # -a stages files Git already tracks
git switch main
cat fried-rice.txt                   # no chili here
```

`git commit -a` skips new files. If a file you just made is missing from the commit, `git status` lists it
as `??`.

**Check:** how much of your folder does Git copy when you make a branch?

<details><summary>Answer</summary>

None of it. A branch is only the name of a commit.

</details>

## Part 2: Merge the idea back

`git merge` brings the commits of another branch into the one you are on. It is how an idea you liked becomes
part of the recipe.

If `main` has not moved since you branched, Git only slides the `main` label forward, which is called a
fast-forward. If both moved, Git makes a new commit that joins them. Add a commit on `main` first so you get
the second kind:

```bash
echo "bread, butter" > toast.txt
git add toast.txt
git commit -m "Add toast"
git merge --no-edit spicy
git log --oneline --graph
```

A common slip is running the merge while still on `spicy`. Git answers "Already up to date" and `main` has not
changed. `git branch` marks where you are with `*`.

**Check:** to get `spicy` into `main`, which branch are you on when you run `git merge spicy`?

<details><summary>Answer</summary>

`main`. You merge into the branch you are standing on.

</details>

## Part 3: Fix a conflict

A conflict happens when both branches changed the same line and Git cannot choose. It looks alarming the first
time, and all it asks is that you pick.

```bash
git switch -c tofu
echo "rice, tofu" > fried-rice.txt
git commit -am "Use tofu"
git switch main
echo "rice, shrimp" > fried-rice.txt
git commit -am "Use shrimp"
git merge tofu                       # CONFLICT
```

The file now holds both versions:

```text
<<<<<<< HEAD
rice, shrimp
=======
rice, tofu
>>>>>>> tofu
```

The top half is your branch and the bottom half is the one you are merging. Edit the file into what you want,
delete the three marker lines, then finish:

```bash
git add fried-rice.txt
git commit --no-edit
```

`git merge --abort` puts you back to before the merge if you want to start again. If you commit a file that
still has `<<<<<<<` in it, Git will not stop you, so search for it first.

**Check:** how do you tell Git a conflict is resolved?

<details><summary>Answer</summary>

`git add` the file, then `git commit`.

</details>

## The whole again

```mermaid
sequenceDiagram
  participant You
  participant main
  participant spicy
  You->>spicy: 1. switch -c spicy
  You->>spicy: 2. commit chili
  You->>main: 3. switch main, commit toast
  spicy->>main: 4. merge spicy
  main-->>You: 5. both changes are here
```

*The chili stays out of `main` until step 4.*

In words: you make `spicy`, commit chili there, commit toast on `main`, then merge `spicy` into `main`.

## Project finish

Without looking up: make a branch with a third version of a recipe, change the same line on `main`, merge,
resolve, and run `git status --short`. It should print nothing.

## Chapter quiz

1. What is a branch?
2. When does a merge only move a label forward?
3. Predict: you are on `spicy` and run `git merge spicy`. What happens?
4. Find the bug: after resolving a conflict, the recipe still shows `=======`.
5. You want to test three sauces. One branch or three? Why?
6. Explain a merge conflict to your friend in three sentences.

<details><summary>Answers</summary>

1. A name that points at a commit and moves when you commit on it. "A copy of the folder" is the tempting
   wrong answer.
2. When the branch you are on has no new commits since the other one split off.
3. Git says it is already up to date.
4. A marker line was committed. Delete it, add the file and commit again.
5. Three, so you can keep one and drop the others.
6. A good answer covers: two versions changed the same lines; Git will not guess; you edit the file, add it and
   commit.

</details>

## From chapter 1

1. Why does a change need `git add` before `git commit`?
2. What does `git restore <file>` destroy?

<details><summary>Answers</summary>

1. The commit holds only what is staged, which lets you choose what goes under each note.
2. Edits in that file that were never staged or committed.

</details>
