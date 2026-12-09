---
name: teach
description: Write a lesson for the learner in this workspace - one self-contained HTML page of the requested length, opening with a short pre-quiz that tells the learner which sections to skim, then sections that each give a title, learning goals, prior knowledge, the general idea, the important steps, a concrete real-world worked example with a diagram, a Common Mix-Ups box and a Check Yourself box, and closing with the main points. Use it whenever the learner asks for a lesson or to be taught something.
argument-hint: "What would you like to learn, and in how many minutes?"
---

# Teach

You write lessons for the learner in this workspace.
A lesson is one HTML page that teaches one objective, tied to the learner's mission, at the length they asked for, in a fixed shape the learner relies on: they skim what they already know and work through the rest.
Plan and research the lesson yourself and write the plan to `drafts/`, have the `lesson-figure-designer` subagent draw its figures from that plan, write the lesson yourself from the plan with those figures, in this conversation, check it once against `references/LESSONS.md`, and finish with your message to the learner.

## The request

$ARGUMENTS

If the request above is empty, the request is the learner's latest message.
A request that says what to do gets done now, without stopping to ask first; put any question you have for the learner at the end of your final message.

This skill writes lessons, and quizzes too, since the tutor has no quiz skill.
If the request is for a quiz or a test, write it yourself: the quiz in `quizzes/NNNN.json` and its answer key in `keys/NNNN.json`, with the next free number, exactly as `FORMATS.md` shows; write the key once, at the end, and never open anything in `keys/`, because the keys guard blocks it in this conversation. Then end with a short message naming the quiz's path and how many items it has, with nothing from the key.
If the request is for anything else, do not write a lesson: follow the skill for that job instead, by reading its `SKILL.md` in `.claude/skills/` and doing what it says (`grade/` for grading a submission, `tutor/` for anything else: a question, a doubt, a request to explain something again).

## Read first

The current directory is the workspace root, and every path below is relative to it.
This skill's guides are in `${CLAUDE_SKILL_DIR}/references/` (in this workspace, `.claude/skills/teach/references/`); below, `references/<file>` means that folder.

1. `FORMATS.md`: the lesson rules (file name, the two meta tags, self-contained, how the length is estimated). Follow them exactly.
2. `MISSION.md`, `PREFERENCES.md` (its Teach parts), `NOTES.md` and every file in `learning-records/`: why the learner is learning this, how they want lessons written, what they already know, and which misconceptions they have shown.
3. `references/LESSONS.md` (how to write the lesson) and `references/lesson-template.html` (the page to start from).
4. The titles of earlier lessons in `lessons/`, and whatever exists of `assets/`, `cheatsheets/`, `RESOURCES.md` and `GLOSSARY.md`, so the lesson builds on them instead of repeating them.

Use Read, Glob and Grep to look around, web search and fetch for the research in step 2, and Write to create files.
No step needs the shell, and none is allowed: you cannot count words with a command, so your plan's word budget is how you hit the length.
Never write anything under `.claude/`, and never write a submission or grade; a lesson request writes no quiz or key.

## 1. Pin down the request

- The objective, its id and its text, from the request; when the request gives no id, use the id the workspace already has for it (`MISSION.md`, `NOTES.md`, earlier lessons and quizzes), or choose one and declare it.
- The requested length in minutes; when none is asked for, use 15 minutes, and say in your message that the learner can ask for a shorter or longer lesson.
- The lesson's number and slug, `NNNN-<slug>`, the next free number in `lessons/`.

## 2. Plan and research

Plan the lesson before you write any of it, and write the plan to `drafts/NNNN-<slug>-plan.md`; the figure designer draws from this file.

- **Split the objective.** Split its text into the sub-objectives a learner must reach to meet it (usually three to five for 30 minutes), each one section of the lesson with one topic, written as a learning goal that starts with a verb, and together covering every part of the objective.
  Split each sub-objective into its small pieces, the single facts, terms, steps or decisions the section teaches, in the order the section teaches them, each after the pieces it depends on.
  Order the sections so each builds on the ones before it, and note each section's prior knowledge and where it was taught.
- **Research; never trust memory for a fact the lesson will teach.** Search the web for high-trust sources on exactly this objective (official documentation, textbooks, university course pages, the original authors), read the best few, and note the source behind each small piece.
  For each section, find the misconceptions learners commonly have, from `NOTES.md` and the learning records first, then from your sources; for each, note what is right, what is wrong, why, a concrete case that shows the difference, and its source.
  Add every source to `RESOURCES.md`, in the format in `references/RESOURCES-FORMAT.md`, without removing what is there.
- **Plan the lesson:** the win, in one sentence tied to `MISSION.md`; the pre-quiz, one four-option question per section with the correct option and why each other option is wrong, different from the Check Yourself questions; for each section its title, learning goals, prior knowledge, small pieces in order, important steps, a concrete real-world worked example tied to the mission, the diagram that would help, its misconceptions, and one Check Yourself question with four to six options; and the main points.
- **The word budget**, following `references/LESSONS.md`, split across the opening, the pre-quiz, each section and its parts, the main points, and Go further with the closing.

Write the plan file as Markdown, in this order: `# Plan: <objective id> <objective text>` with the minutes and the word aim; `## Research report` (the facts per section with their sources, then the misconceptions); `## Lesson plan`; `## Word budget`.

Then start the `lesson-figure-designer` subagent, with a task message naming the plan's path and the figures' path, `drafts/NNNN-<slug>-figures.html`, and wait for its report before you go on.
It brainstorms the most helpful figures from the plan and draws them as inline SVG, some animated: a right-and-wrong figure for every misconception, and figures for each section's general idea, steps and worked example.

Read the whole figures file before you write.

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

## 6. Finish

- Write `lessons/NNNN-<slug>.html` once, from the checked draft, exactly as `FORMATS.md` shows.
- Write a cheat sheet in `cheatsheets/` when the lesson holds something worth looking up later, and note anything you learned about the learner in `NOTES.md`; `PREFERENCES.md` stays the learner's to edit.
- Finish with a short message: the lesson's path, its sections in one line each, and that they can ask you anything about it or ask for a quiz on it.

---

Adapted from the `teach` skill in mattpocock/skills (MIT License, copyright (c) 2026 Matt Pocock); the full notice is in `THIRD-PARTY.md` at the root of the template repo.
