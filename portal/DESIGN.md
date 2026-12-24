# Portal revamp: guided course plus AI tutor

Goal: someone with **no prior knowledge** opens the site and is walked through the whole course: setup, videos, practice and labs. An AI tutor knows the course and where the student is.

Instructor decisions (2026-12-10):
- **No login.** Progress lives on the device, with the existing backup and restore.
- **Tutor model:** Claude Sonnet 5.6 (`claude-sonnet-5-6`; Claude Opus 5.5 until 2026-12-24), billed through an Anthropic API key with a monthly cap. It cannot use the instructor's own Claude subscription.
- **Help policy:** hints are allowed everywhere. The tutor never writes or fixes code on the first ask. It offers, and does so only once the student confirms. The labs are past labs used as practice material, not graded work.
- Hosting comes after the site is right (see README / hosting plan).

## Three video groups (unchanged rule)
- **Concepts:** required, watched in order.
- **Practice:** optional, tiered Warm-up / Core / Stretch.
- **Lab guides.**

## Phase A: guided site, no AI (build first)
The site must be fully useful without the tutor. The tutor is an extra layer and the site works when it's off.

1. **Start here / onboarding.** A first-visit path:
   - What this course is.
   - Install Python 3.12 (Windows/macOS steps with screenshots).
   - Open IDLE.
   - Make your lab folder.
   - Connect the folder to the site (Chrome/Edge live; Safari falls back to snapshots).

   Each step has a "Done" check, shown as a progress stepper, and it can be reopened from the sidebar.
2. **The site sets up files.** Folder access becomes read-write (`showDirectoryPicker({mode:'readwrite'})`) where the browser supports it. The site can create a file such as `L8_T1.py` with the header course 1.1 teaches (name/ID comment, task headings). It always shows a preview first, and nothing is written without a click. Safari/Firefox get a download instead.
3. **Check-in questions in videos.** Data lives in `course/checkins/<file_stem>.json`: `{ t, question, kind: 'mcq'|'predict'|'type', options, answer, explain, chapter }`.
   - At `t` the player pauses and shows the card over the video. The student answers, gets the explanation, then continues.
   - The card can be skipped, and turned off in settings.
   - Results go into progress.

   Questions are authored per video from its narration: 2 to 4 per video, at chapter ends, only on what was just taught.
4. **Progress and "what next".**
   - The Home page shows the next step: next video, practice tier, or lab.
   - Unit pages show check-in scores.
   - The lab page links each lab task to its guide chapter.
5. **Lab pages.** Each lab is listed with its tasks and exact expected output. The student's matching file in the lab folder is shown beside it, live. Output checking still waits until the instructor asks for it.

## Phase B: AI tutor (after Phase A) — built 2026-12-10, see HANDOFF.md

Status: **built and tested in mock mode** (no API key on the dev machine, so no live calls yet). Marked below: ✅ built, ⬜ not built.

**Server.** A small Node service on the home server, behind Nginx Proxy Manager.
- ✅ It calls the Claude API with the official SDK (`@anthropic-ai/sdk`), streams replies to the site, and uses prompt caching for the course context. (`portal/tutor-server`, Dockerfile included; not deployed.)
- **Why not a full Claude Code / Agent SDK instance:** its value is shell and file access on the server. For a public site that must be off, because students can type anything. What's left is the same model plus our own tools, which is exactly the Messages API with custom tools.

**Context.** ✅ The cached part of the prompt holds (`tutor-server/build-context.mjs` → `context/bundle.md`):
- the course plan;
- every video's narration script (`course/scripts/*.md`) with chapter times;
- the lab sheets (`course/labs_text`);
- the pattern cards;
- the class rules: `+`/`str()` output, exact output, `end=''` allowed, `+=` and `break` allowed (`break` once taught), `max()`/`min()`/`sum()` not used for now (the tutor teaches the loop pattern instead), and on ambiguous sheets show the options and ask the TA.
- ✅ It is cached with a **1-hour TTL**, and a keep-warm (`TUTOR_WARM_HOURS`, default 08–24 local time) sends a `max_tokens: 0` pre-warm before the hour lapses, unless a real question refreshed it. About $24 a month at most; see README, "What it costs".

Per request, the site sends:
- where the student is (video, time, chapter);
- their progress;
- when a lab folder is connected: the names of its files (the tutor may read any of them; connecting the folder is the consent);
- the question.

**Tools the tutor can call** (all run in the browser or the service, never a shell):
- ✅ `get_transcript(video, from, to)` (server)
- ✅ `get_lab_task(lab, task)` (server)
- ✅ `read_student_file(path)` (the site reads any file in the connected folder directly; no per-file prompt; the panel says the tutor can read the folder's files)
- ✅ `propose_file(path, content)` (the site shows a preview and the student clicks Create)
- ✅ `seek_video(video, t)` (a "show me" link)
- ⬜ `record_note(text)` (a progress note on the device): not built; not in the Phase B brief

**Behaviour rules (system prompt):** ✅ in `tutor-server/src/rules.ts`
- Use only concepts taught up to the student's position. Name the video where something is taught.
- Hints first: point to the line or idea and ask a guiding question. Before writing or fixing code, ask "Do you want me to show the code?" and wait for yes.
- Match the class style and exact output.
- On ambiguous sheets, give the options and tell the student to ask the TA or instructor.
- Answers are short, with plain words for first-time coders.

**Cost controls:** (instructor decision, 2026-12-10: **no limits on messages or questions**)
- ✅ No per-device, per-IP or daily limits. Only technical size guards (request body, question, file, conversation length).
- A spend limit on the Console account. (⬜ the instructor sets this on the Console; it is the only backstop on spend.)
- ✅ `TUTOR_ENABLED=0` switches the tutor off cleanly in the UI ("The tutor is resting; try again later"); the same message shows if the service is unreachable.

**Surfaces:**
- ✅ An "Ask about this video" panel on the Watch page that knows the current time and chapter ("Ask about this moment" pauses the video).
- ✅ A tutor panel in the lab folder and on lab pages: "Help me find the problem in this file".
- ⬜ Tutor-asked follow-up questions after check-ins (the tutor already sees check-in scores).
- ⬜ An onboarding helper on Start here ("my IDLE won't open…").

## Phase C: later
- Practice-problem videos shown with an attached runnable starter file.
- Output checking against the lab's exact expected output, when the instructor wants it.
- Instructor view, if logins are ever added.
