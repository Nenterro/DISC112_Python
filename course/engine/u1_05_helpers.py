"""Shared helpers for videos 1.5 (strings), 1.6 (printing the class way) and 1.7 (input()).

Nothing here changes the engine: it only builds on engine/idle.py.
"""
from engine.idle import *          # noqa: F401,F403

# words the voice spells out, and how the subtitles should show them
SPELLED = {"s t r": "str", "i n t": "int", "S t r": "str", "I n t": "int"}


def pause_bar(fs=30):
    bars = VGroup(*[Rectangle(width=0.18, height=0.6, fill_color=ACCENT, fill_opacity=1, stroke_width=0)
                    for _ in range(2)]).arrange(RIGHT, buff=0.15)
    return VGroup(bars, caption("Pause the video now", fs, ACCENT)).arrange(RIGHT, buff=0.3)


def type_pill(kind, scale=1.6):
    """The Memory panel's type tag on its own (str / int / float)."""
    sample = {"str": "x", "int": 1, "float": 1.0, "bool": True}[kind]
    return MemoryPanel()._make_tag(sample).scale(scale)


class Ladder(VGroup):
    """How Python works out an expression, one step per row: code chips joined by down arrows,
    each arrow with a short note ("look in the boxes", "join")."""

    def __init__(self, rows, notes=(), fs=30, buff=0.62, note_fs=22, **kw):
        super().__init__(**kw)
        self.chips = VGroup(*[code_chip(r, fs) for r in rows])
        for i, c in enumerate(self.chips):
            c.move_to(DOWN * i * (c.height + buff))
        self.chips.arrange(DOWN, buff=buff)
        self.arrows, self.notes = VGroup(), VGroup()
        for i in range(len(rows) - 1):
            a = Arrow(self.chips[i].get_bottom(), self.chips[i + 1].get_top(), buff=0.06, color=MUTED,
                      stroke_width=3, max_tip_length_to_length_ratio=0.35)
            self.arrows.add(a)
            n = caption(notes[i] if i < len(notes) else "", note_fs, MUTED).next_to(a, RIGHT, buff=0.15)
            self.notes.add(n)
        self.add(self.chips, self.arrows, self.notes)

    def first(self):
        return FadeIn(self.chips[0], shift=DOWN * 0.15)

    def reveal(self, scene, i, run_time=0.9):
        """Show row i (i >= 1): arrow, note, then the new chip."""
        scene.play(GrowArrow(self.arrows[i - 1]), FadeIn(self.notes[i - 1]), run_time=0.6)
        scene.play(TransformFromCopy(self.chips[i - 1], self.chips[i]), run_time=run_time)

    def play_all(self, scene, gap=0.6):
        scene.play(self.first())
        for i in range(1, len(self.chips)):
            scene.wait(gap)
            self.reveal(scene, i)


def out_line(text, fs=28, width=None, color=None, label=None, label_fs=24, label_w=1.7):
    """One line of shell output on a white strip (for sample-vs-yours comparisons).
    Returns a VGroup(label, strip, glyphs) with .col_center(c) giving the x of column c."""
    color = color or IDLE["stdout"]
    cw = char_width(fs)
    width = width or (len(text) + 3) * cw
    strip = Rectangle(width=width, height=fs * 0.0185 + 0.22, fill_color=WHITE, fill_opacity=1, stroke_width=0)
    anchor = strip.get_left() + RIGHT * (0.15 + cw / 2)
    glyphs = mono_markup([(text, color)], fs, anchor)
    g = VGroup(strip, glyphs)
    lab = None
    if label:
        lab = caption(label, label_fs, MUTED)
        lab.next_to(strip, LEFT, buff=0.3)
        lab.shift(LEFT * (label_w - lab.width - 0.3) if lab.width < label_w - 0.3 else 0)
        g.add(lab)
    g.text, g.fs, g.cw, g.strip, g.glyphs = text, fs, cw, strip, glyphs
    g.anchor_dx = anchor - strip.get_left()   # glyph column 0 relative to the strip's left edge

    def col_center(c, g=g):      # (out_lines are never scaled)
        return g.strip.get_left() + g.anchor_dx + RIGHT * (c + 1) * g.cw   # mono_markup puts column 0 one cell right of its anchor
    g.col_center = col_center
    return g


def col_box(line, c0, c1, color=RED):
    """Rectangle around columns [c0, c1) of an out_line (works for spaces too)."""
    cw = line.cw
    w = max(1, c1 - c0) * cw + 0.06
    r = Rectangle(width=w, height=line.strip.height * 0.9, stroke_color=color, stroke_width=3)
    left = line.col_center(c0) + LEFT * cw / 2
    r.move_to(left + RIGHT * w / 2 + LEFT * 0.03)
    r.set_z_index(3)
    return r


def shell_cursor(sh):
    """A text cursor at the shell's current typing position."""
    k = sh.k
    pos = sh.anchor(sh.row) + RIGHT * (sh.col - 0.5) * sh.cw * k
    cur = Rectangle(width=0.035 * k, height=sh.lh * 0.8 * k, fill_color=BLACK, fill_opacity=1, stroke_width=0)
    cur.move_to(pos + RIGHT * 0.02).set_z_index(4)
    return cur


class CourseScene(NarratedScene):
    """NarratedScene plus the layouts and small habits used in videos 1.5 – 1.7."""
    tags_on = True

    def voice(self, text, tail=0.25, caption=None):
        if caption is None:
            c = text
            for a, b in SPELLED.items():
                c = c.replace(a, b)
            caption = c if c != text else None
        return super().voice(text, tail, caption)

    def clear(self, *mobs):
        self.play(FadeOut(VGroup(*mobs)))

    def layout(self, code, filename, kind="side", rows=5, mem_h=2.5, ed_fs=26, ed_w=6.6, min_lines=7,
               label_w=2.15, box_w=2.9, sh_fs=18, mem_fs=24, mem_w=6.3):
        """side:  editor top-left, Memory top-right, Shell bottom-right (as in 1.2).
        stack: a full-width editor on top (for long lines), Memory bottom-left, Shell bottom-right.
        wide:  editor top-left, Memory top-right, a full-width Shell below (for tracebacks)."""
        if kind == "stack":
            ed = IdleEditor(code, filename, width=13.3, font_size=ed_fs, menu=True, min_lines=min_lines)
            ed.to_edge(UP, buff=0.3)
            mem = MemoryPanel(width=mem_w, height=mem_h, font_size=mem_fs, show_tags=self.tags_on,
                              label_w=label_w, box_w=box_w).to_corner(DL, buff=0.35)
            sh = IdleShell(width=13.3 - mem_w - 0.3, rows=rows, font_size=sh_fs, menu=True).to_corner(DR, buff=0.35)
        elif kind == "wide":
            ed = IdleEditor(code, filename, width=ed_w, font_size=ed_fs, menu=True, min_lines=min_lines)
            ed.to_corner(UL, buff=0.4)
            mem = MemoryPanel(width=min(6.3, 13.4 - ed_w - 0.35), height=mem_h, font_size=mem_fs, show_tags=self.tags_on,
                              label_w=label_w, box_w=box_w).to_corner(UR, buff=0.4)
            sh = IdleShell(width=13.3, rows=rows, font_size=20, menu=True).to_edge(DOWN, buff=0.35)
        else:
            ed = IdleEditor(code, filename, width=ed_w, font_size=ed_fs, menu=True, min_lines=min_lines)
            ed.to_corner(UL, buff=0.4).shift(DOWN * 0.3)
            side_w = 13.4 - ed_w - 0.35
            mem = MemoryPanel(width=side_w, height=mem_h, font_size=mem_fs, show_tags=self.tags_on,
                              label_w=label_w, box_w=box_w).to_corner(UR, buff=0.4)
            sh = IdleShell(width=side_w, rows=rows, font_size=sh_fs, menu=True).to_corner(DR, buff=0.4)
        return ed, mem, sh, Walkthrough(self, ed, mem, sh)

    def predict_pause(self, below, key_say, secs=3):
        bar = pause_bar().next_to(below, DOWN, buff=0.4)
        with self.voice(key_say):
            self.play(FadeIn(bar))
        self.wait(secs)
        self.play(FadeOut(bar))

    def shell_error(self, sh, code_line, lines, pyshell=0):
        """Type code_line at >>> and print IDLE's traceback lines (already verified in Python 3.12)."""
        sh.prompt(self)
        sh.write(self, code_line + "\n", "in")
        for ln in lines:
            sh.write(self, ln + "\n", "err", run_time=0.35)
