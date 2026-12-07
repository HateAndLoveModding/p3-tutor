# Verified facts

Things I have confirmed that no file or command in this repo can show, such as having read a file.
The verifier (`claude --agent p3-verify`) adds a line here only after I confirm it in a session, and it checks everything it can check instead of asking.
Each line: the date, the fact in my words, and the guide page that asks for it.

## 1 Set up

- 2026-11-10: I opened work/p3-tutor as its own VS Code window. (guide/01-setup.html, "Open work/p3-tutor as its own VS Code window")
- 2026-11-10: I opened guide/index.html in my browser and bookmarked it. (guide/01-setup.html, "Open this guide from your repo")
- 2026-11-10: I started the Guide with claude --agent p3-guide, its header showed @p3-guide and it told me a next step, and I started the Builder with plain claude in a second terminal. (guide/02-two-windows.html, "Done when")

## 2 The baseline

- 2026-11-09: I have read KNOWN-GAPS.md. (guide/03-baseline.html, "KNOWN-GAPS.md: what I saw")
- 2026-11-09: I have read reviews/README.md. (guide/03-baseline.html, "Then read reviews/README.md")

## 4 Step 1, c1-skills

- 2026-11-20: I read every output of the c1-skills full run, with the lesson opened in my browser. (guide/08-step1-skills.html, "The Run line and the outputs")
- 2026-11-20: In my c1-skills live tries I started with a lesson request and saw Skill(teach), Skill(quiz), Skill(grade) and Skill(tutor) each load. (guide/08-step1-skills.html, "Your own sessions route requests through tutor/CLAUDE.md")
- 2026-11-20: I took the c1-skills full run's quiz before I opened its key; I lost the answers I wrote then and rewrote them from memory in c1-skills-final-evaluation-full-run.md. (guide/08-step1-skills.html, "The Run line and the outputs")

## 5 Step 2, c2-review

- 2026-12-07: I read every output of the c2-review full run: the lesson in my browser, the quiz before its key, both grades, and the loop records. (guide/09-step2-review-loops.html, "The Run line and the outputs")

## Left as is

- 2026-12-07: I am leaving the c2-review live tries undone, because the README makes them optional. (guide/09-step2-review-loops.html, "Live tries, with fork mode off")
