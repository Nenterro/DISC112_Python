# Unit 1 overnight review log (coordinator notes for morning summary)

- 1.1 FirstProgram: reviewed+fixed (5 layout fixes: 1:49 shell clip, 5:34 wrap/scroll over menu, editor near edge, smeared code crossfade, 2 blank-screen gaps). final/u1_01_first_program.mp4 9:41. Open: `<pyshell#2>` count lower than real IDLE would be.
- 1.2 Variables: reviewed+fixed (4:10 rule line clipped at bottom = the one instructor saw; values over heading; chip padding; arrow labels; caption overlap; list pop-in overflow; 2 blank gaps). final/u1_02_variables.mp4 12:53. Reviewer wrote tools/edge_scan.py.
- 1.5 Strings: reviewed+fixed (2 Indicate flashes hiding values -> Circumscribe). final/u1_05_strings.mp4 9:17. Open: teaches `'-' * 20` string repetition (plan puts it in 6.7) and previews 'Total: ' + 50 TypeError (1.9 covers). Empty shells without >>> briefly (engine default).
- Restart ~02:19 killed all builders; relaunched reviewers (1.3,1.4,1.5,1.6,1.7,1.10,L1.0) and finishers (1.8+1.9, La, Lb+Lc) with per-video media_runs dirs.
- 1.4 MoreOperators: reviewed+fixed (lab quote under shell 1:38, "% is not a percentage" on shell edge, Tuesday Indicate hid label, unlabeled BODMAS row). 9:11 float overflow confirmed fixed. Pattern card intro confirmed good. final/u1_04_more_operators.mp4 12:21. Open: round(x) chips use `x` placeholder (could be round(rupees)).
- 1.7 Input: reviewed+fixed (prompt label over code, \n line touching editor edge -> fs 18, pattern-chapter labels on border + card footer). final/u1_07_input.mp4 10:05. Reported engine bug: subtitles split after "Rs." -> FIXED in engine _sentences (coordinator). Captions of already-rendered videos (1.6 PrintingClassWay, 1.7 Input, 1.9 ErrorMessages, maybe others) need regenerating via dry run at the end.
- 1.6 PrintingClassWay: reviewed+fixed ("Yours:" strip hid text at 5:30, predict line 6 hit editor border, float shell off-side + scrolled too soon, rectangle swallowed comma-print line, type-tag Indicate blobs). final/u1_06_printing.mp4 10:31. Open: f4 "exactly as Python holds it" -> maybe "the same way Python shows it in the box".
- RECURRING: Indicate() turns text into a solid blob hiding it (1.2,1.4,1.5,1.6). Added gotcha to AGENT_BRIEF.
- 1.3 Arithmetic: reviewed+fixed. KEY: bug-hunt working showed wrong eval order for jan + feb + mar / 3 (Python does jan+feb first) -> corrected working + narration bg6 (INSTRUCTOR TO CONFIRM). "Python's working" tool explanation re-synced + "This isn't part of IDLE" line added; "NOT what Python does" label now appears with first row; float caption "1 / 3 = 0.333…" -> "one third = 0.333…". final/u1_03_arithmetic.mp4 13:12. Open: "-" chip shorter in legend.
- L1.0 TackleALab: reviewed+fixed. KEY: all 3 pattern cards mismatched their source videos -> replaced with exact 1.4/1.7/1.8 cards. Also step-text crossfade overlap, pointer near edge, Expected captions at edge, odd-input shell scrolled. final/u1_L0_tackle_a_lab.mp4 9:56. Script exported (title/blurb written by reviewer). Open: "tuck" line says step lights up 20s early; no bug hunt (skills video, plan doesn't ask).
- 1.10 DebuggingWithPrint: reviewed+fixed. KEY: long silences (11-28s) while programs stepped -> added quick_run() for re-runs, lengthened/split narration (reviewer rewrote several beats; now 6-9s gaps max, during visible runs). Your-turn highlight sync, quote attribution alone on screen. final/u1_10_debugging_print.mp4 10:17. Script exported (title/blurb by reviewer).
- 1.8 BusinessFormulas (finisher, not yet independently reviewed): SnugMemoryPanel fix for tax overflow; rows aligned to ed.frame. final 15:21 (over 9-14 target). Q: tidy tax answers — 17/100 vs round(), "use whichever matches lab sample output" OK?
- 1.9 ErrorMessages (finisher): editor moved so line pointer not clipped (4.5 min of edge hits!). final 12:26. Adds ZeroDivisionError + Go to file/line + Show Line Numbers (not in plan). Q: bug hunt says comma hint is "only a guess", class style needs + — OK?
- ENGINE (coordinator): MemoryPanel values now shrink-to-fit box and only pop-scale when they fit (fixes 1.4/1.8/1.9 class of overflow at source).
- 1.8 independent review: fixed. KEY ACCURACY FIX: narration said write 17/100 for tidy answer — wrong (price*(17/100) still 255.00000000000003); now "multiply by 17 first, order matters" with shell 17/100 -> 0.17. 8 Indicate -> Circumscribe; pattern-card first appearance explained more; ~100s dead air removed (fast restart, quick_run bug-hunt reruns). Now 14:48. Open: still ~50s over target; engine IdleShell.restart types RESTART slowly (~5s per run) — engine follow-up.
- 1.9 independent review: fixed. KEY: traceback-anatomy highlight boxes ~3 chars off (caret box on "o" of total) -> measured after move. 6 Indicate -> Circumscribe; bottom-up reading method now named for ValueError & ZeroDivisionError too. Captions regenerated (Rs. fix). final 12:30. Open: ZeroDivisionError not in plan row (kept).
- L1a Lab8Guide (finisher): final/u1_La_lab8.mp4 14:05. Fixes: sum message per sheet (space before colon), pattern cards matched to 1.7, Indicate removed, label overlaps, bug-hunt boxes aligned, memory box widened. LAB QUESTIONS: (1) sheet 'The sum of the numbers is : ' space-before-colon typo? followed exactly; (2) Task 2 prompt style — video uses int(input('Enter first number: ')) since only Task 1 says print-then-input; confirm; (3) "print the 3 numbers" wording unspecified -> 'You entered: 5 3 2'; (4) Task 1 prompts 'Enter your name:' / 'Enter your LUMS ID:'. Note: Task 1 shows 1.7 IPO card though it uses no int(input()) (caption explains).
- L1a independent review: fixed. Space markers 1 char off; narration wrongly said 1.7 only put prompt inside input() (1.7 teaches both) -> corrected. Ambiguities 1,3,4 now stated in narration. final 14:27. Still needs ruling: space before colon; Task-2 prompt style (Task 1 only print-then-input?).
- L1b S2Lab9Guide (finisher): final 26:36. Invoice: real Python prints Rs. 8.0/108.0; video explains then uses str(round(...)) to match sheet, tells students to ask instructor. Q: round() intended or checker accepts 8.0?
- L1c S2Lab9AGuide (finisher): final 21:57. Weekdays: uses sheet 1-7, (today - 1 + days) % 7 + 1; "xth" printed literally (1th/2th/3th admitted). Age bands overlap -> uses each band's first age, labelled a choice. Sheet titled "Lab 10" w/ L10- filename; video uses L9A-... ; A2 example sentence impossible; this_year=2026 hard-coded. Chosen wordings: A4 'Amount in PKR = Rs. 6930', 'Enter amount in USD:', 'Profit Margin = 20.0%'. Lab 9 "profit margin" treated as rupee amount not % (CHECK).
- Engine bugs reported by L1b/c finisher: pattern_card name doesn't shrink; _window menu labels overflow narrow windows; set_z_index on IdleShell hides later text.
- ENGINE (coordinator): pattern_card title shrink-to-fit; menu labels dropped if they'd overflow narrow windows. (z_index issue left; documented.)
- L1c independent review: fixed. % was spoken "percent seven" -> "mod" (as 1.4); A2 narration described parts wrongly; weekday fix explained step by step; "% in quotes is just a character". Profit margin confirmed correct as percentage (finisher's note was misleading). final 22:19.
- L1b independent review: fixed. ~5.5 min silent re-runs -> quick(); piece-by-piece outline sync; rounding clearly flagged as a choice to check with instructor. final 24:14.

## Final-pass round (instructor: "fix everything in unit one and make it fully ready")
- ENGINE: RESTART line now exactly idlelib restart_line (= padding to shell width), shown at once (no typing).
- FINAL_PASS.md brief written. Final passes launched: 1.1, 1.2, 1.3, 1.5, 1.10, L1.0.
- Pending final passes (after revision agents): 1.4, 1.6, 1.7, 1.9 (IDLE hints), 1.8, La, Lc (ambiguity rule), Lb (invoice options).

### 1.1 final pass (adb590f68d0a07606)
- Fixed and accepted, 9:28. Indicate removed (Circumscribe instead). NameError shows `<pyshell#4>` (shell numbering checked against idlelib). Leftover empty editor window removed (8:02 to the end). "Did you mean" outline synced.
- Raised: real IDLE 3.12 prints **no ^^^ caret lines**. Verified in idlelib/run.py: cleanup_traceback turns frames into 4-tuples, then print_list prints them, so no column info reaches the output. **Course-wide fix:** engine/tracer.py no longer emits carets.
  - 1.1 sent back to drop its hard-coded caret line and re-render.
  - 1.2, L1.0, Lb and the hints agent are told.
  - **1.9 needs its caret narration and boxes rewritten** in its final pass.
- Not changed: window titles say 3.12.7 (venv 3.12.9); editor-chapter shell drawn empty.

### 1.5 final pass (a2a9ffcd26e36abe3)
- Fixed and accepted, 9:15. Indicate replaced with an outline.
- Every shell now shows `>>> ` first, typing at the prompt. Program runs show `>>>`, then RESTART below it.
- The `'-' * 20` separator segment is clearer: a rule caption, then `print('-' * 20)`, then the line "for your lab reports".
- Final was rendered before the caret change and showed `~~~^~~~` at 6:45, so it is sent back to re-render. 1.3 and 1.10 are told too.

### 1.3 final pass (a869e56761dc7a420)
- Fixed and accepted, 13:09.
  - 6 Indicate calls replaced with Circumscribe.
  - Operator chips are the same size.
  - Bug-hunt narration explains the left-to-right / divide-first order.
  - Bug-hunt sync: one beat per row (new optional `beats=` param on calc_step).
- Simplification noted: the working shows all three boxes looked up before adding (strictly, `mar` is read after jan+feb). The answer is the same, so left as is.
- 1.1 re-rendered without the caret line; accepted, 9:28. **1.1 done.**

### 1.10 final pass (a623d9e90f297fedb)
- Fixed and accepted, 9:37. **1.10 done.**
  - All 8 Indicate calls replaced with Circumscribe. The d6 one used to show nothing.
  - The your-turn answer now stays on screen.
  - The d1 blank screen is filled.
  - quick_run uses the engine's restart.
- No tracebacks in this video, so the caret change doesn't affect it.

### 1.2 final pass (a4c1be8dbd68d3577)
- Fixed and accepted, 12:21. **1.2 done.**
  - All Indicate calls replaced; the anatomy braces are on `customer = 'Sara'`.
  - The bug-hunt box sits on `Customer` only.
  - Re-rendered after the caret change; the bug4 narration no longer mentions marks.
  - Headings, the quotes column and the recap rows are evenly spaced. The local list-value workaround is removed.
- 1.5 re-rendered without the caret line; e5 narration rewritten to point at the File line and the code line. Accepted, 9:15. **1.5 done.**

### L1.0 final pass (a2dd45699bc85d322)
- Fixed and accepted, 10:07. **L1.0 done.**
  - Indicate removed.
  - The tuck line is synced and has a new Step-1 opener.
  - New beat u6b covers unclear sheets (note the options, ask the TA).
  - New Step 6 panel: "Lab checks are exact" (Rs.510 vs 510.0).
  - Re-rendered without carets; the File-line outline index is fixed.
  - The ValueError beat is synced.

### Lb invoice rework (a6980d12c3f7b4636)
- Task 3 now prints Python's values (8.0 / 108.0). A new segment shows the options: (a) as is, (b) int() (taught: it cuts off, doesn't round), (c) round(). The 120-price case shows where they differ. "Ask your TA" stays on screen and no option is recommended. 24:47.
- Also added: the partner header note, Task 1 "expected run (the sheet shows none)", and Task 3 int() reasoning.
- Instructor note: the sheet's sample prompts are inconsistent about trailing spaces ("First Number: " vs "Profit Margin:"). The video uses none.
- Final pass spawned.

### Ambiguity pass (a99b58de3bd479c6a): La, Lc, 1.8
- **La (14:18):**
  - New "Two details the sheet leaves open" panel: T2 prompt style A/B, and the space before the colon A/B. "Ask your TA"; the video uses A.
  - Recap row added.
- **Lc (23:09):**
  - File-name options L10 vs L9A.
  - Age-band overlaps (5/35/50) shown as A/B.
  - "xth" options: A plain 'th', B proper endings.
  - Sunday 7 vs 0.
  - A4 keeps round() (the sheet says nearest rupee), with a flag on the exact half: round(41578.5)=41578.
- **1.8 (15:31):** three ways to tidy a float. round(255.6)=256 shows round changes the value. "Match the sheet's sample. Not clear? Ask your TA."
- Renders may predate the caret change; the final passes will re-render. Final passes spawned for all three.

### 1.8 final pass (a90a332ef3ea32ef8)
- Fixed and accepted, 14:42 (was 15:31). **1.8 done.**
  - Engine restart replaces the local one.
  - About 110 words of repeated narration cut.
  - Option labels "1 reorder / 2 round() / 3 leave it" added.
  - Engine MemoryPanel replaces SnugMemoryPanel.
  - Every value re-run.

### La final pass (a2fff7b6cc2041bd7)
- Fixed and accepted, 14:24. **La done.**
  - Pacing: about 35 static stretches over 5 s were fixed by timing each reveal to its spoken phrase.
  - The options panel was checked against real Python.
- Note for later: the Task 1 pattern card uses the shared skeleton `___ = int(input('___'))`, but Task 1 uses no int(). The narration covers the difference.
- AGENT_BRIEF and REVIEW_BRIEF still said IDLE prints carets. Both are fixed.

### Lb final pass (aac440a44684a8a6e)
- Fixed and accepted, 24:59. **Lb done.** The sentence memory box shows the full value; the intro is animated; the options trade-off is reworded neutrally; no Indicate is left.

### Lc final pass (a5a0377a3a7d1473a)
- Fixed and accepted, 22:40. **Lc done.**
  - L9A ruling applied.
  - Caret narration and highlight indices fixed.
  - middle_age label fixed; the A5 paper line no longer runs off the edge.
  - Options reworded to be neutral; the sheet's 75-year example corrected.
- Open for the instructor: age bands A/B, xth, Sunday 7/0.

### IDLE hints (aad652c720b9bed5b): 1.4, 1.6, 1.7, 1.9
- New engine/idle_hints.py: calltip and completion list drawn to match idlelib 3.12.
- 1.4: hints segment for round (Tab, calltip, list), 13:58.
- 1.6: new chapter 'print's hints: sep and end' (end='' allowed, print() for a blank line), 11:39.
- 1.7: new chapter 'IDLE's hint for input()' covering prompt, =, /, newline stripped; 10:53.
- 1.9: Tab tip in the NameError chapter. **Crashes after the caret change** (badge(4,1) at line 328); the final is an old render with carets.
- Final passes spawned for all four.

### 1.4 final pass (a2e73d8bece8955eb)
- Fixed and accepted, 13:43. **1.4 done.**
  - Completion-list rows corrected to real Tk.
  - Hints segment cut to 90 s.
  - 8 Indicate calls removed.
- Engine note: idle_hints.completion_list's first list should start scrolled to the selected name (worked around in 1.4).

### 1.7 final pass (ad248fb432c34fe4e)
- Fixed and accepted, 11:00. **1.7 done.**
  - Newline-stripping wording made literal; '' shown as a code chip.
  - 6 Indicate calls removed; good-prompts spacing fixed.

### 1.9 final pass (a05f9dd45a47e77fb)
- Fixed and accepted, 12:21. **1.9 done.**
  - Caret teaching replaced with reading bottom up and finding the spot in the code line. The crash is fixed.
  - Tab beat verified; pacing outlines added.
  - Checked that IDLE 3.14's run.py also drops carets, so the r4b line holds for 3.12+.

## 1.6 Printing results the class way — final pass (2026-12-10)
- Final 11:33. f4 wording made literal; all Indicate calls removed; sep/end chapter tightened to ~96 s; narration/highlight sync fixed; IDLE calltip for print (sep/end) added; recap row added (instructor to confirm keeping it).

## 1.1 Your first program — ruling B pass (2026-12-10)
- Instructor ruling: every task switched off with ''' must be switched back on before submitting.
- tq7 (7:41) now ends "Before you submit a lab, do this for every task, so they all run." It is now a voiced beat with a picture: the two ''' lines are outlined in red, then the caption "Before you submit: remove every ''' so all tasks run" appears.
- rc4 (9:18) adds "Before you submit, switch every task back on."; new recap row with the same words (rows re-spaced to fit).
- layout_issues empty; edge scan clean; all 2 s sheets checked. Final 9:37 (was 9:28). Chapters: 0:00 Intro, 0:20 What is a program?, 1:06 Meet IDLE: the shell, 2:32 The editor: write, save, run, 4:35 Exactly as written, 5:55 Comments, 6:47 Switching code off with ''', 8:08 Predict the output, 8:55 Recap.

## 1.6 Printing results the class way — ruling A pass (2026-12-10)
- Instructor ruling: f-strings are never taught, so they are no longer named or shown.
- The f-string example (narration c3 and its shell line) is removed. The comma version stays, because the sep calltip refers back to it.
- c2/c4/c5 (5:32–5:52) reworded for one alternative.
- The c5 outline is now on the single output line. The c6 comparison now has two rows: the comma version (dimmed) and the class style.
- ph11 (7:24) now says "Commas and sep still lose marks."; its on-screen row reads "commas, sep:".
- rc4 (10:55) now says "commas, or any other way of building the line, only get one third". The recap chip reads "(commas, other styles: 1/3)".
- Module docstring updated. No "f-string", "f'" or "{" example is left in the file, the captions or the script.
- layout_issues empty; edge scan clean; all 2 s sheets checked. Final 11:26 (was 11:33). Chapters unchanged in name: 0:00 Intro, 0:25 str(): a number as text, 0:56 Joining a number onto a message, 1:47 Building a full message, 3:05 str() of a float keeps the .0, 4:00 Matching the lab's output exactly, 5:20 The class rule: + and str(), 6:00 print's hints: sep and end, 7:35 Bug hunt, 9:10 Predict the output, 10:28 Recap.

## L1a Lab 8 guide: rulings on f-strings and switching tasks back on (2026-12-10)
- Ruling A: narration no longer names f-strings. su6 now says "The sheet shows two other ways of printing. You haven't learned them, and you don't need them" (1:16). The on-screen ✗ chips (the two other styles, 1/3 marks) are kept and timed to the new wording. wr4 and its checklist row now say "no other print styles, no commas in print" (13:29).
- Ruling B: students switch every task back on themselves. su4 (1:05) explains ''' as "so it doesn't run while you work on the next one". off1 dropped "as the lab sheet shows" (5:47). off3 (6:09) now says "Before you submit, you'll take these quotes out again, so every task runs". The wrap-up has a new wr3 and checklist row "Every task switched back on (no ''' left)" (13:14). The wrap-up shows no final file, so nothing else changed. The PREFIX2 line numbers (Task 2 from line 17) are for the in-progress file and still hold.
- Checks: layout_issues empty, edge_scan clean, all 28 contact sheets looked at, sync spot-checked, programs re-run (the full file with both tasks on gives both outputs).
- Final 14:30, final/u1_La_lab8.mp4. Script re-exported.

## L1c S2 Lab 9A guide: ruling on switching problems back on (2026-12-10)
- lab5 (0:54): new narration ends "Before you submit, take all the quotes out again, so every problem runs." The picture now matches it. The demo file shows the header and two headings, then switches A2 off with ''' (the ''' lines are outlined). At "Before you submit" (1:09) the quotes go away again, and a note appears under the step tracker: "Before you submit: take out every ''', so every problem runs". The demo used to show no ''' at all.
- rc1 (21:46): new narration. The recap has a new second row "Before you submit: remove every ''', so every problem runs", shown at that phrase (21:56). Row spacing is tightened so all 8 rows and the Next line fit.
- The video has no wrap-up or checklist card, so nothing else changed. No f-string mentions anywhere (checked with grep).
- Checks: layout_issues empty, edge_scan clean, all 43 contact sheets looked at, sync checked against captions.srt, all four programs re-run.
- Final 22:50, final/u1_Lc_s2lab9a.mp4. Script re-exported.
