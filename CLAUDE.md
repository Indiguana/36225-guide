# 36-225 guide

Static study site for CMU 36-225. Plain HTML, no build. Serve with
`python3 -m http.server 4225`. The repo is public and every push to `main`
publishes to <https://indiguana.github.io/36225-guide/> via GitHub Pages.

The site was built with the `teaching-site` skill, which lives in the gamechanger
repo at `.claude/skills/teaching-site/`. Use it for new chapters:

- Pages write only `<main>`; `assets/site.js` injects the shell. Register every
  page in its `CHAPTERS` array, and add a card to `index.html`.
- `<body data-page>` equals the filename; every `<h2>` has an `id`.
- Verify every number in `python3` before writing it.
- Never write a caption describing results that no code produced.

Validate before finishing:

```sh
python3 <path-to-gamechanger>/.claude/skills/teaching-site/scripts/check_pages.py .
```

## Scope so far

Exam 2 ran from lecture 12 through lecture 21 slide 8. The final (Thu Dec 10,
5:30–7:30pm, cumulative) adds chapters 13–22: lectures 21–35, Handouts 6–10,
Homeworks 4–9. Chapter 22 (limit theorems) follows lecture 34; Handout 10 itself
was never downloaded, so only the HO10 problems the slides show are worked.
Part 0 (chapters A–D: `axioms`, `probability-laws`, `counting`,
`counting-probability`) covers Midterm 1: lectures 4–8, Handouts 1–2, Homeworks 2–3
(HW2 is worked in chapter D, HW3 in `homework.html`). They are lettered, not numbered,
so chapters 1–22 keep their numbers. Lecture 10 and Homework 1 were never downloaded.
`final-review.html` works lecture 35 (the review lecture) P1–P5. `homework.html`
maps every homework problem to the chapter that works it, so update it when you add
homeworks (HW10 onward is not in the guide yet).
Write a literal dollar sign in body text as `<span>$</span>`, never `\$`: KaTeX
auto-render pairs a text-mode `\$` with the next `$` and swallows the words between.
Lecture slides, handouts and homeworks are not stored here.

## Shared artifact

Published at <https://claude.ai/artifact/LAAwtWqiJ3J1THdLE9i6Jf>. To update it,
run `python3 scripts/build_artifact.py`, then publish `dist/index.html` to that URL
with everything else in `dist/` as supporting files. Read the artifact first if
this is a new conversation.
