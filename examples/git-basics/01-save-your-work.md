# Chapter 1: Save versions of your work

After this chapter you can turn any folder into a Git repository, save versions of it with a note on each, and
throw away an edit you do not want.

## The whole picture

```mermaid
flowchart LR
  W[Working folder] -- git add --> S[Staging area]
  S -- git commit --> H[History]
  H -. git restore --source .-> W
```

*A change reaches history in two moves: you pick it, then you save it.*

In words: you edit files in the working folder, `git add` puts a change in the staging area, `git commit` saves
what is staged into history, and history can give an old version back.

## The project

You and a friend swap recipes, and your friend keeps asking what you changed. Build a `recipes` folder whose
history answers that. It is done when `git log --oneline` shows at least three commits with messages that say
what changed, and `git status --short` prints nothing.

## Guess first

1. You edit a file after running `git add` on it, then commit. Is the new edit in the commit?

<details><summary>Answer</summary>

No. `git add` stages the file as it was at that moment. The later edit stays in your folder until you add it
again. Part 2 shows this.

</details>

## Part 1: A commit is a saved version

A commit is a saved picture of your files at one moment, with a note from you. Without it you end up with
`recipe-final.txt` and `recipe-final-2.txt` and no idea which is which.

Each commit remembers the one before it, so the commits form a line you can read back. Say you changed your
fried rice on Sunday and it came out too salty. With commits you can see exactly what Sunday's change was.

```bash
git init -b main recipes   # make the folder and start a repository in it
cd recipes
echo "rice, eggs" > fried-rice.txt
git add fried-rice.txt
git commit -m "Add fried rice"
git log --oneline          # one line per commit
```

If the commit fails with "Please tell me who you are", Git has no name to put on it. Run the two
`git config --global` commands it prints, then commit again.

**Check:** you have saved nothing for a week and your disk breaks a file. What can Git give back?

<details><summary>Answer</summary>

Only what was committed. Git has no copy of work you never added or committed.

</details>

## Part 2: The staging area is where you pick

The staging area is the list of what goes into the next commit. You need it because you often change two things
at once and want to save them as two separate notes.

`git status --short` shows where each file is. `??` means Git does not track it yet. A letter on the left means
staged, a letter on the right means changed and not staged. If you shop for dinner, this is the basket: things
are in it, and you have not paid yet.

```bash
echo "scallion" >> fried-rice.txt
git add fried-rice.txt
echo "sesame oil" >> fried-rice.txt
git status --short         # MM: one change staged, a newer one not
git diff --staged          # what the next commit will hold
git diff                   # what is still only in your folder
```

The usual mistake is committing right here and believing the sesame oil went in. `git status` after the commit
still lists the file, and that is how you notice.

**Check:** which command shows you the exact lines you are about to commit?

<details><summary>Answer</summary>

`git diff --staged`. Plain `git diff` shows the changes that are not staged.

</details>

Your turn: commit only the scallion with a message of your own.

## Part 3: Undo an edit

`git restore` puts a file in your folder back to the staged or last committed version. You want it because it
lets you experiment, knowing the saved version is safe.

```bash
git restore fried-rice.txt             # throw away unstaged edits
git restore --staged fried-rice.txt    # unstage, keeping the edits
```

The first command destroys work: the sesame oil line is gone and Git cannot bring it back, because it was never
added. Read `git diff` before you run it.

**Check:** you staged a file by mistake and want to keep your edits. Which command?

<details><summary>Answer</summary>

`git restore --staged <file>`.

</details>

## The whole again

```mermaid
flowchart LR
  W["Working folder: you add scallion"] -- "1. git add" --> S["Staging area: scallion picked"]
  S -- "2. git commit" --> H["History: Add scallion"]
  H -. "3. git restore --source HEAD~1" .-> W
```

*The same two moves, with one change followed through them.*

In words: the scallion line is written, staged, then committed. Restoring from `HEAD~1`, the commit before the
latest, would bring the file without scallion back into your folder.

## Project finish

Start from an empty folder somewhere else and do it without looking up: a new repository, two recipes, three
commits. Then run `git log --oneline` and `git status --short` and compare with the "done" line above.

## Chapter quiz

1. What two things does a commit hold that a copy of a file does not?
2. `git status --short` shows `??` next to a file. What does it mean?
3. Put in order: commit, edit, add.
4. You changed a recipe and fixed a typo in another. How do you get two commits?
5. Your edit broke a recipe and you have not staged it. What do you run, and what do you lose?
6. Explain the staging area to your friend in three sentences.

<details><summary>Answers</summary>

1. A note from you and a link to the commit before it.
2. Git is not tracking the file yet, so no commit has it. It is not an error.
3. Edit, add, commit.
4. Add the first file and commit, then add the second and commit. `git add .` followed by one commit is the
   tempting wrong answer, because it puts both changes under one note.
5. `git restore <file>`. You lose the unstaged edit for good.
6. A good answer covers: it is the list for the next commit; `git add` puts a change on it as the file is right
   now; only that list gets saved. Example: "Before I save, I pick what goes in. Adding a file puts it in that
   pile as it is at that moment. Committing saves the pile and nothing else."

</details>
