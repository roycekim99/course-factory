# Fixed course output

Every course written as Markdown has this shape, whoever builds it. The learner profile changes what goes
inside the sections. The headings stay as they are, in English, so the check can find them.

```text
<course folder>/
  README.md            from course-README.md
  01-<short-name>.md   from chapter.md, one file per chapter
  02-<short-name>.md
```

Run `check-output.sh <course folder>` when the files are written. It lists what is missing and exits 1.

Then `build-site.sh <course folder> <out folder>` turns the course into a website. It reads these headings,
the `**Check:**` lines and the `Style preset:` line, so keep them as they are written here. Under `## Sources`,
give each chapter its own `### Chapter N: <Title>` heading and each part a `#### Part M: <Title>` heading below it,
because a page shows only the links under its own heading and the links in its own text.
