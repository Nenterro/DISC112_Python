# Final pass for a Unit 1 video (make it fully ready)

You are doing the final review-and-polish pass on one finished video. Read `REVIEW_BRIEF.md` and `AGENT_BRIEF.md` (including the gotchas, the ambiguity rule and "Rendering alongside other agents") and follow them. Then:

1. **Engine changes since this video was last rendered.** All of these take effect on re-render:
   - Memory-box values shrink to fit their box and only pop in when they fit.
   - Pattern-card titles shrink to fit.
   - Window menu labels that would stick out of narrow windows are dropped.
   - Subtitles no longer split after "Rs.".
   - The RESTART line now matches IDLE's exactly (`idlelib.pyshell.restart_line`): padded with `=` to the shell's width, and shown at once instead of typed.

   Re-render, and check every shell RESTART line, memory panel, pattern card and window still looks right. If the video has its own local `restart()` workaround, switch back to `IdleShell.restart` unless there is a reason not to.
2. **Remove every remaining `Indicate`** on text, values, tags or chips. Use `Circumscribe`, a `SurroundingRectangle` or a `ShowPassingFlash` outline instead, timed to the narration. `Indicate` on a plain non-text shape (e.g. a dot or a sweet) may stay if it hides nothing.
3. **Fix the open items listed for this video** in your prompt.
4. **Full review.** Look at every 2-second contact sheet of the new 1080p render, not just the changed parts. Run `tools/edge_scan.py`. Check `output/<Scene>/layout_issues.txt` is empty; renders write it, so skip `--dry_run`, which is slow on this machine. Check narration/picture sync against `captions.srt`, and accuracy: re-run every program in `.venv/Scripts/python`.
5. **Finish.**
   - Copy the accepted render over `final/<file_stem>.mp4`.
   - Re-export the script with the title and blurb that are already in `scripts/<file_stem>.md`.
   - Report: verdict, issues fixed (with timestamps), anything still open, duration, chapters.
