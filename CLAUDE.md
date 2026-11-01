# 36-225 guide

Static study site for CMU 36-225. Plain HTML, no build. Serve with
`python3 -m http.server 4225`. This repo is private; keep it that way.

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

Exam 2 runs from lecture 12 through lecture 21 slide 8, per the instructor's note
"coverage of Exam 2 ends here". Chapter 1 is review. Chapter 13 (joint
distributions, Handout 6) is past that cutoff and is where final-exam material
should continue. Lecture slides and handouts are not stored here.

## Shared artifact

Published at <https://claude.ai/artifact/LAAwtWqiJ3J1THdLE9i6Jf>. To update it,
run `python3 scripts/build_artifact.py`, then publish `dist/index.html` to that URL
with everything else in `dist/` as supporting files. Read the artifact first if
this is a new conversation.
