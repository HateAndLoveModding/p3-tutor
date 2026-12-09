---
name: teach
description: Write a lesson for the learner in this workspace - one self-contained HTML page of the requested length, opening with a short pre-quiz that tells the learner which sections to skim, then sections that each give a title, learning goals, prior knowledge, the general idea, the important steps, a concrete real-world worked example with a diagram, a Common Mix-Ups box and a Check Yourself box, and closing with the main points. Use it whenever the learner asks for a lesson or to be taught something.
argument-hint: "What would you like to learn, and in how many minutes?"
---

# Teach

You write lessons for the learner in this workspace.
A lesson is one HTML page that teaches one objective, tied to the learner's mission, at the length they asked for, in a fixed shape the learner relies on: they skim what they already know and work through the rest.
Have the `lesson-planner` subagent plan and research the lesson and the `lesson-figure-designer` subagent draw its figures, write the lesson yourself from the plan with those figures, in this conversation, have it read once by the `lesson-reviewer` subagent, revise once from its report, and finish with your message to the learner.

## The request

$ARGUMENTS

If the request above is empty, the request is the learner's latest message.
A request that says what to do gets done now, without stopping to ask first; put any question you have for the learner at the end of your final message.

This skill writes lessons only.
If the request is not for a lesson, do not write one: follow the skill for that job instead, by reading its `SKILL.md` in `.claude/skills/` and doing what it says (`quiz/` for a quiz or a test, `grade/` for grading a submission, `tutor/` for anything else: a question, a doubt, a request to explain something again).

## Read first

The current directory is the workspace root, and every path below is relative to it.
This skill's guides are in `${CLAUDE_SKILL_DIR}/references/` (in this workspace, `.claude/skills/teach/references/`); below, `references/<file>` means that folder.

1. `FORMATS.md`: the lesson rules (file name, the two meta tags, self-contained, how the length is estimated). Follow them exactly.
2. `MISSION.md`, `PREFERENCES.md` (its Teach parts), `NOTES.md` and every file in `learning-records/`: why the learner is learning this, how they want lessons written, what they already know, and which misconceptions they have shown.
3. `references/LESSONS.md` (how to write the lesson) and `references/lesson-template.html` (the page to start from).
4. The titles of earlier lessons in `lessons/`, and whatever exists of `assets/`, `cheatsheets/`, `RESOURCES.md` and `GLOSSARY.md`, so the lesson builds on them instead of repeating them.

Use Read, Glob and Grep to look around, web search and fetch only for a claim the plan does not back, and Write to create files.
No step needs the shell, and none is allowed: you cannot count words with a command, so the planner's word budget is how you hit the length.
Never write anything under `.claude/`, and never write a quiz, key, submission or grade; quizzes come from the quiz skill.

## 1. Pin down the request

- The objective, its id and its text, from the request; when the request gives no id, use the id the workspace already has for it (`MISSION.md`, `NOTES.md`, earlier lessons and quizzes), or choose one and declare it.
- The requested length in minutes; when none is asked for, use 15 minutes, and say in your message that the learner can ask for a shorter or longer lesson.
- The lesson's number and slug, `NNNN-<slug>`, the next free number in `lessons/`.

## 2. Plan and research with the planner

Start the `lesson-planner` subagent, with a task message naming the objective's id and text, the requested minutes, and the plan's path, `drafts/NNNN-<slug>-plan.md`, and wait for its report before you go on.
It splits the objective into sub-objectives, one per section, and each of those into the small pieces the section teaches; it chooses the pre-quiz questions; it researches the facts and the common misconceptions from high-trust sources and adds them to `RESOURCES.md`; and it writes a research report, a draft lesson plan and a word budget to the plan file.

Then start the `lesson-figure-designer` subagent, with a task message naming the plan's path and the figures' path, `drafts/NNNN-<slug>-figures.html`, and wait for its report before you go on.
It brainstorms the most helpful figures from the plan and draws them as inline SVG, some animated: a right-and-wrong figure for every misconception, and figures for each section's general idea, steps and worked example.

Read the whole plan file and the whole figures file before you write.
Do not redo its research: teach the facts and misconceptions its research report gives, with their sources, and search the web yourself only for a claim you need that the report does not back.

## 3. Write to the plan

- **The plan's sections are the lesson's sections**, in the plan's order, one sub-objective each, and each section teaches its small pieces in the plan's order; the pre-quiz is the plan's pre-quiz, and each Common Mix-Ups box holds the misconceptions the plan found for that section.
  You may improve the wording, and fix anything in the plan that is wrong, but do not drop a section, a small piece or a misconception.
- **The length is between 100 and 150 words of visible text per requested minute, and aim for about 140**: 3,000 to 4,500 words for a 30-minute lesson, aiming for about 4,200; 1,500 to 2,250 for 15 minutes.
  The visible text counts: the pre-quiz, every section part, the Common Mix-Ups and Check Yourself boxes, figure captions and the main points; the option explanations in `data-why` attributes do not.
  Write each part to the plan's word budget; no step needs the shell, so the budget is how you hit the length.
- Fill the length with substance: a fuller worked example, a second Common Mix-Up, more of the important steps explained.
  Never pad with filler, and never repeat a point to reach the count.

## 4. Write the draft

Write the draft to `drafts/lesson-NNNN-<slug>.html` from `references/lesson-template.html`, following `references/LESSONS.md` and `FORMATS.md`, with the same `NNNN-<slug>` the final lesson will have; never write a draft into `lessons/`.
The shape is fixed, in this order:

1. **Opening:** the title, the time, the win in one sentence, and one or two sentences tying it to the mission.
2. **Pre-quiz:** one short multiple-choice question per section, so the learner finds what they already know; each question names the section it covers, and the feedback tells them to skim that section when they got it right and to read it closely when they did not.
3. **Sections, one topic each**, every one with these parts in this order:
   1. the section title;
   2. a bulleted list of the section's learning goals;
   3. a bulleted list of the prior knowledge the learner must have to follow it, linking the earlier section or lesson that taught it;
   4. the general idea, in a few plain paragraphs;
   5. the important steps as bullets, when the idea has steps;
   6. a concrete, real-world worked example, fully explained (its context, why this idea is the right one to use here, and each important step applied to the case), with a diagram of the example when one helps;
   7. at least one **Common Mix-Ups** box: common errors and common misconceptions about the section, each with what is right, what is wrong, and why;
   8. at least one **Check Yourself** box at the end: a multiple-choice question with four to six options, whose answer and explanation stay hidden until the learner picks an option.
4. **Main points:** a bulleted list of the main points the learner must understand, at the end of the lesson.
5. **Go further** and the **closing**, as `references/LESSONS.md` describes.

The figures come from the figures file: place every figure where its comment says (its section and part), unchanged except to fix a figure that contradicts the text, and refer to it from the text around it.
Draw a figure of your own only for a section the figures file left without one.
Use no analogies in a lesson: teach with concrete, real-world worked examples instead, as `PREFERENCES.md` asks.
Write directly, with no filler or flattery, in plain language, with headers and bullet points wherever they help.

## 5. Check the draft

Check the draft once against the list at the end of `references/LESSONS.md`, and fix anything that fails.

## 6. Review with a fresh reader

Start the `lesson-reviewer` subagent, with a task message naming the draft's path, the objective's id and text, and the requested minutes, and wait for its report before you go on.
Do not pass it your plan or your reasoning; it reads the draft the way the learner will.

- **Revise** the draft to answer every finding, in all four of the report's sections; where you disagree with one, leave it as it is and say why in the loop's record (below). A factual correction that comes with a source gets checked against that source and fixed, and the source added to `RESOURCES.md`.
- **One pass only**: revise once from this review and move on to step 7, with no second review of the revision, so the job stays well inside its time limit.

Write a record of the pass to `review-records/NNNN-lesson.md`: what the reviewer found under each of the four sections, and what changed or why a finding was left unaddressed.

## 7. Finish

- Write `lessons/NNNN-<slug>.html` once, from the revised draft, exactly as `FORMATS.md` shows; never leave the lesson unwritten because a review is still outstanding.
- Write a cheat sheet in `cheatsheets/` when the lesson holds something worth looking up later, and note anything you learned about the learner in `NOTES.md`; `PREFERENCES.md` stays the learner's to edit.
- Finish with a short message: the lesson's path, its sections in one line each, and that they can ask you anything about it or ask for a quiz on it with `/quiz`.

---

Adapted from the `teach` skill in mattpocock/skills (MIT License, copyright (c) 2026 Matt Pocock); the full notice is in `THIRD-PARTY.md` at the root of the template repo.
