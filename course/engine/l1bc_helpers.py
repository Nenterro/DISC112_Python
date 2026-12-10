"""Helpers for the Unit 1 lab guides L1b (S2 Lab 9) and L1c (S2 Lab 9A).

- PagedEditor: an IdleEditor that shows only lines first..last of a file, numbered with the file's real
  line numbers. All public methods (point_to, span_of, flash_line, replace_line, type_line, show_lines)
  take REAL line numbers, so a Walkthrough driven by a trace of the whole file works unchanged.
- FitMemory: a MemoryPanel whose values are shrunk to fit their box (long strings stay inside).
- lab_layout(): the three-window walkthrough screen in a few arrangements that suit long lab lines.
- only_vars(): restrict a trace's memory snapshots to some variables (when the panel can't hold them all).
- expected_window(): a static white IDLE-like window showing the sample run from the lab sheet.
- Pattern cards used by these guides (same name / idea / skeleton as the cards first shown in 1.4, 1.7, 1.8).
"""
from dataclasses import replace as _replace

from engine.idle import *            # noqa: F401,F403
from engine.idle import _window      # noqa: F401
from engine.l1_helpers import CompactMemory, step_tracker, rewrite_editor, TOP_SAFE   # noqa: F401

FRAME_W, FRAME_H = 14.222, 8.0
ROLL = "2029-11-001"


class PagedEditor(IdleEditor):
    def __init__(self, code, filename="lab.py", first=1, last=None, **kw):
        lines = code.rstrip("\n").split("\n")
        last = last or len(lines)
        self.off = first - 1
        self.first, self.last = first, last
        super().__init__("\n".join(lines[first - 1:last]), filename, **kw)
        if self.off:
            for i, num in enumerate(self.numbers):
                new = Text(str(i + 1 + self.off), font=MONO, font_size=self.fs * 0.8, color="#9a9aa8")
                new.move_to(num, aligned_edge=RIGHT)
                op = num.get_fill_opacity()
                num.become(new)
                num.set_fill(opacity=op).set_z_index(2)
        # line-number column may need more room for 2-digit numbers: numbers are right-aligned already

    def _d(self, n):
        return n - self.off

    def point_to(self, n):
        return super().point_to(self._d(n))

    def flash_line(self, n, color=RED):
        return super().flash_line(self._d(n), color)

    def span(self, n, c0, c1, color=ACCENT, buff=0.04):
        return super().span(self._d(n), c0, c1, color, buff)

    def span_of(self, n, text, color=ACCENT, occurrence=0):
        src = self.lines_src[self._d(n) - 1]
        start = -1
        for _ in range(occurrence + 1):
            start = src.index(text, start + 1)
        return self.span(n, start, start + len(text), color)

    def replace_line(self, scene, n, new_src):
        super().replace_line(scene, self._d(n), new_src)

    def type_line(self, scene, n, cps=14):
        super().type_line(scene, self._d(n), cps)

    def show_lines(self, first, last):
        super().show_lines(self._d(first), self._d(last))

    def line(self, n):
        """The glyph group of real line n."""
        return self.code[self._d(n) - 1]

    def lines(self, first, last):
        return VGroup(*[self.line(n) for n in range(first, last + 1)])


class FitMemory(CompactMemory):
    """Compact rows (l1_helpers.CompactMemory); long values are scaled down so they stay inside their box."""

    def set_var(self, name, v):
        new = name not in self.rows
        anim = super().set_var(name, v)
        r = self.rows[name]
        val = r["value"]
        room = self.box_w - 0.2
        if val.width > room:
            val.scale_to_fit_width(room).move_to(r["box"])
            if new:      # the default FadeIn(scale=1.4) would briefly push a long value out of its box
                anim = LaggedStart(FadeIn(r["label"], shift=RIGHT * 0.2), Create(r["box"]), FadeIn(val),
                                   FadeIn(r["tag"]), lag_ratio=0.25, run_time=1.5)
        return anim


def editor_height(n_lines, fs, menu=True):
    return n_lines * fs * 0.0185 + 0.4 + 0.38 + (0.32 if menu else 0)


def shell_height(rows, fs, menu=True):
    return rows * fs * 0.0185 + 0.35 + 0.38 + (0.32 if menu else 0)


def lab_layout(scene, code, filename, first=1, last=None, mode="C", ed_w=9.3, ed_fs=15, mem_fs=18,
               label_w=1.6, box_w=2.2, sh_fs=17, sh_rows=None, mem_w=None, mem_h=None, sh_w=None, min_lines=0,
               top=None, hidden=False, compact=True):
    """Build editor, memory, shell and a Walkthrough.

    mode "C": editor top-left, memory top-right (same height), shell along the bottom, full width.
    mode "T": editor across the top (full width), memory bottom-left, shell bottom-right.
    mode "B": editor down the left (full height), memory top-right, shell bottom-right.
    """
    m = 0.4                       # outer margin (room for the editor's arrow on the left)
    gap = 0.2
    W = FRAME_W - 2 * m
    top = top if top is not None else FRAME_H / 2 - 0.3
    bottom = -FRAME_H / 2 + 0.3
    left = -FRAME_W / 2 + m
    n = max((last or len(code.rstrip("\n").split("\n"))) - first + 1, min_lines)
    ed = PagedEditor(code, filename, first, last, width=ed_w if mode != "T" else W, font_size=ed_fs, menu=True,
                     min_lines=min_lines, hidden=hidden)
    ed._kw = dict(filename=filename, width=ed.body.width, font_size=ed_fs, min_lines=min_lines, first_line=first,
                  menu=True)     # so l1_helpers.rewrite_editor can rebuild it
    ed.move_to([left, top, 0], aligned_edge=UL)
    eh = ed.height
    if mode == "C":
        mw = mem_w or (W - ed_w - gap)
        mem = FitMemory(width=mw, height=mem_h or (eh - 0.04), font_size=mem_fs, label_w=label_w, box_w=box_w)
        mem.move_to([left + W, top, 0], aligned_edge=UR)
        sh_hgt = (top - eh - gap) - bottom
        rows = sh_rows or int((sh_hgt - 1.05) / (sh_fs * 0.0185))
        sh = IdleShell(width=W, rows=rows, font_size=sh_fs, menu=True)
        sh.move_to([left, bottom, 0], aligned_edge=DL)
    elif mode == "T":
        avail = (top - eh - gap) - bottom
        sw = sh_w or 7.2
        mw = mem_w or (W - sw - gap)
        mem = FitMemory(width=mw, height=mem_h or avail, font_size=mem_fs, label_w=label_w, box_w=box_w)
        mem.move_to([left, bottom, 0], aligned_edge=DL)
        rows = sh_rows or int((avail - 1.05) / (sh_fs * 0.0185))
        sh = IdleShell(width=sw, rows=rows, font_size=sh_fs, menu=True)
        sh.move_to([left + W, bottom, 0], aligned_edge=DR)
    else:  # "B"
        rw = W - ed_w - gap
        mh = mem_h or 3.4
        mem = FitMemory(width=rw, height=mh, font_size=mem_fs, label_w=label_w, box_w=box_w)
        mem.move_to([left + W, top, 0], aligned_edge=UR)
        avail = (top - mh - gap) - bottom
        rows = sh_rows or int((avail - 1.05) / (sh_fs * 0.0185))
        sh = IdleShell(width=rw, rows=rows, font_size=sh_fs, menu=True)
        sh.move_to([left + W, bottom, 0], aligned_edge=DR)
    trim_menu(ed)
    trim_menu(sh)
    return ed, mem, sh, Walkthrough(scene, ed, mem, sh)


def trim_menu(win):
    """Drop menu-bar labels that would stick out past a narrow window's right edge (IDLE would hide them)."""
    right = win.body.get_right()[0] - 0.05
    for key, lab in list(win.menu.items()):
        if lab.get_right()[0] > right:
            for grp in win.titlebar.submobjects:
                if lab in grp.submobjects:
                    grp.remove(lab)
            win.menu.pop(key)
    return win


def only_vars(steps, names):
    """Copies of steps whose memory snapshots keep only `names` (the panel draws just those boxes)."""
    keep = lambda d: {k: v for k, v in d.items() if k in names}
    return [_replace(s, before=keep(s.before), after=keep(s.after)) for s in steps]


def outline_vars(mem, names, color=ACCENT):
    return VGroup(*[SurroundingRectangle(mem.box(n), color=color, buff=0.05).set_z_index(5) for n in names])


def expected_window(lines, title="Sample run (from the lab sheet)", width=5.6, fs=18):
    """Static IDLE-shell-look window. lines: [(text, kind)] with kind in out | in."""
    lh = fs * 0.0185
    body_h = len(lines) * lh + 0.35
    body, bar, frame, _ = _window(width, body_h, title)
    g = VGroup(frame, body, bar)
    txt = VGroup()
    for i, (t, kind) in enumerate(lines):
        col = IDLE["stdout"] if kind == "out" else IDLE["stdin"]
        anchor = np.array([body.get_left()[0] + 0.15, body.get_top()[1] - 0.17 - lh / 2 - i * lh, 0])
        txt.add(mono_markup([(t, col)], fs, anchor) if t else VGroup())
    g.add(txt)
    g.lines = txt
    return g


def task_points(points, fs=26, width=6.4):
    rows = VGroup()
    for p in points:
        dot = Text("•", font=UI, font_size=fs, color=ACCENT)
        t = Text(p, font=UI, font_size=fs, color=INK)
        if t.width > width - 0.4:
            t.scale_to_fit_width(width - 0.4)
        rows.add(VGroup(dot, t).arrange(RIGHT, buff=0.2, aligned_edge=UP))
    return rows.arrange(DOWN, buff=0.28, aligned_edge=LEFT)


def pause_bar(fs=30):
    bars = VGroup(*[Rectangle(width=0.18, height=0.6, fill_color=ACCENT, fill_opacity=1, stroke_width=0)
                    for _ in range(2)]).arrange(RIGHT, buff=0.15)
    return VGroup(bars, caption("Pause the video now", fs, ACCENT)).arrange(RIGHT, buff=0.3)


def flow_boxes(labels, fs=26, color=INK):
    """Sub-tasks drawn as boxes joined by arrows, left to right."""
    boxes = VGroup()
    for lab in labels:
        t = Text(lab, font=UI, font_size=fs, color=color)
        r = RoundedRectangle(corner_radius=0.12, width=t.width + 0.5, height=t.height + 0.45, stroke_color=ACCENT,
                             stroke_width=2, fill_color=PANEL, fill_opacity=1)
        t.move_to(r)
        boxes.add(VGroup(r, t))
    boxes.arrange(RIGHT, buff=0.7)
    if boxes.width > FRAME_W - 0.8:
        boxes.scale_to_fit_width(FRAME_W - 0.8)
    arrows = VGroup(*[Arrow(boxes[i].get_right(), boxes[i + 1].get_left(), buff=0.08, color=MUTED,
                            stroke_width=4, max_tip_length_to_length_ratio=0.35) for i in range(len(boxes) - 1)])
    return VGroup(boxes, arrows)


def play_outputs(scene, sh, steps, run_time=0.4):
    """Write what a traced program shows in the shell, without the walkthrough (a quick run)."""
    for st in steps:
        for kind, text in st.output:
            sh.write(scene, text, kind, run_time=run_time)
        if st.error:
            for line in st.error_lines:
                sh.write(scene, line, "err", run_time=0.3)


# ---------------------------------------------------------------- pattern cards
def _fit_card(card):
    """pattern_card doesn't shrink the 40-pt name; on a narrow card it would run past the panel's right edge."""
    room = card[0].get_right()[0] - 0.3 - card.name.get_left()[0]
    if card.name.width > room:
        left = card.name.get_left()[0]
        card.name.scale_to_fit_width(room)
        card.name.shift(RIGHT * (left - card.name.get_left()[0]))
    return card


# Same name / idea / skeleton as where each card was first taught: 1.7 (as reused in L1.0), 1.4 and 1.8.
def card_ipo(used_in=None, **kw):
    return _fit_card(pattern_card("Input → process → output", "Get the values, calculate, show the result",
                        "___ = int(input('___'))\n___ = ___ + ___\nprint('___' + str(___))", used_in=used_in, **kw))


def card_remainder(used_in=None, **kw):
    return _fit_card(pattern_card("Remainder tricks", "// counts the full groups;  % gives what's left over",
                        "boxes = ___ // ___       # full groups\n"
                        "left_over = ___ % ___    # what's left over\n"
                        "day = (___ + ___) % 7    # wrap round the week\n"
                        "odd_even = ___ % 2       # 0: even, 1: odd", used_in=used_in, **kw))


def card_formula(used_in=None, **kw):
    return _fit_card(pattern_card("Formula from words", "Turn the words into a line of code, and check it by hand",
                        "# 1. by hand:  ___\n# 2. in code:\n___ = ___ * ___\n# 3. run it: same answer?",
                        used_in=used_in, **kw))
