"""IDLE-look components for Manim: editor window, shell window, memory panel, and the Walkthrough that ties
them to a recorded trace (see tracer.py)."""
from contextlib import contextmanager
from html import escape

from manim import *
from pygments import lex
from pygments.lexers import PythonLexer
from pygments.token import Token

from .voice import tts

MONO = "Consolas"
UI = "Segoe UI"

# IDLE "Classic" highlighting
IDLE = dict(normal="#000000", keyword="#ff7700", builtin="#900090", string="#00aa00",
            comment="#dd0000", definition="#0000ff", stdout="#0000ff", stdin="#000000",
            stderr="#e00000", prompt="#770000")
BG = "#1b1d27"          # video background
PANEL = "#262a37"
PANEL_EDGE = "#3a3f52"
INK = "#e8e8f0"         # text on dark
MUTED = "#9aa0b4"
ACCENT = "#ffc94d"      # the walkthrough's "you are here" colour
TYPE_COL = {"str": "#4fd17f", "int": "#5aa9ff", "float": "#c58cff", "bool": "#ff9e4d",
            "list": "#ffd35a", "NoneType": "#aaaaaa"}

_cw_cache = {}


def char_width(fs):
    """Width of one monospace column at font size fs (measured, so alignment is exact)."""
    if fs not in _cw_cache:
        t = Text("|" + "M" * 40 + "|", font=MONO, font_size=fs)
        _cw_cache[fs] = (t[-1].get_center()[0] - t[0].get_center()[0]) / 41
    return _cw_cache[fs]


def mono_markup(segments, fs, anchor, col=0):
    """Render [(text, colour)] in the monospace font so that column `col` is centred on anchor + col*cw.

    A '|' sentinel is rendered first and removed, so leading spaces, quotes and narrow glyphs all land on the grid.
    """
    body = "".join(f'<span foreground="{c}">{escape(t, quote=False)}</span>' for t, c in segments if t)
    if not body.strip():
        return VGroup()
    m = MarkupText(f'<span foreground="#000000">|{" " * col}</span>{body}', font=MONO, font_size=fs)
    m.shift(np.array(anchor) - m[0].get_center())
    m.remove(m[0])
    return VGroup(*m.submobjects)


def _tok_color(tok, prev_def):
    if tok in Token.Keyword:
        return IDLE["keyword"]
    if tok in Token.Name.Builtin:
        return IDLE["builtin"]
    if tok in Token.Literal.String:
        return IDLE["string"]
    if tok in Token.Comment:
        return IDLE["comment"]
    if tok in Token.Name.Function or tok in Token.Name.Class or (prev_def and tok in Token.Name):
        return IDLE["definition"]
    return IDLE["normal"]


def highlight_code(code):
    """IDLE colours for a whole program, one segment list per line (so triple-quote blocks colour correctly)."""
    lines = [[]]
    prev_def = False
    for tok, val in lex(code, PythonLexer()):
        c = _tok_color(tok, prev_def)
        for i, part in enumerate(val.split("\n")):
            if i:
                lines.append([])
            if part:
                lines[-1].append((part, c))
        if val.strip():
            prev_def = val.strip() in ("def", "class")
    return lines


def highlight_python(line):
    return highlight_code(line)[0]


EDITOR_MENU = ("File", "Edit", "Format", "Run", "Options", "Window", "Help")
SHELL_MENU = ("File", "Edit", "Shell", "Debug", "Options", "Window", "Help")


def fit_title(t, bar, dots):
    """Shrink a title-bar text so it never runs into the window buttons."""
    avail = dots.get_left()[0] - bar.get_left()[0] - 0.45
    if t.width > avail:
        t.scale_to_fit_width(avail)
    t.move_to(bar).align_to(bar, LEFT).shift(RIGHT * 0.2)
    return t


def _window(width, height, title, title_fs=16, menu=None):
    body = Rectangle(width=width, height=height, fill_color=WHITE, fill_opacity=1, stroke_width=0)
    labels = {}
    top = body
    extra = VGroup()
    if menu:
        strip = Rectangle(width=width, height=0.32, fill_color="#f7f7f9", fill_opacity=1, stroke_width=0)
        strip.next_to(body, UP, buff=0)
        line = Line(strip.get_corner(DL), strip.get_corner(DR), stroke_color="#d8d8e0", stroke_width=1)
        x = strip.get_left()[0] + 0.15
        for name in menu:
            t = Text(name, font=UI, font_size=15, color="#222222")
            t.move_to([x, strip.get_center()[1], 0], aligned_edge=LEFT)
            if t.get_right()[0] > strip.get_right()[0] - 0.1:
                break   # narrow window: drop menu labels that would stick out
            labels[name] = t
            x += t.width + 0.28
        extra = VGroup(strip, line, *labels.values())
        top = strip
    bar = Rectangle(width=width, height=0.38, fill_color="#e9e9ee", fill_opacity=1, stroke_width=0)
    bar.next_to(top, UP, buff=0)
    t = Text(title, font=UI, font_size=title_fs, color="#333333").move_to(bar).align_to(bar, LEFT).shift(RIGHT * 0.2)
    dots = VGroup(*[Text(s, font=UI, font_size=title_fs, color="#555555") for s in ("—", "☐", "✕")]).arrange(RIGHT, buff=0.3)
    dots.move_to(bar).align_to(bar, RIGHT).shift(LEFT * 0.15)
    fit_title(t, bar, dots)
    frame = SurroundingRectangle(VGroup(bar, body), buff=0, stroke_color="#8a8fa3", stroke_width=1.5)
    return body, VGroup(bar, t, dots, extra), frame, labels


class IdleEditor(VGroup):
    """An IDLE editor window showing `code`, with a current-line highlight and arrow."""

    def __init__(self, code, filename="lab.py", width=7.2, font_size=20, line_h=None, min_lines=0,
                 menu=False, hidden=False, title=None, **kw):
        super().__init__(**kw)
        self.filename = filename
        self.lines_src = code.rstrip("\n").split("\n")
        self.fs = font_size
        self.cw = char_width(font_size)
        self.lh = line_h or font_size * 0.0185
        n = max(len(self.lines_src), min_lines)
        height = n * self.lh + 0.4
        self._w0 = width
        title = title or f"{filename} - C:/DISC112 Labs/{filename} (3.12.7)"
        self.body, self.titlebar, self.frame, self.menu = _window(width, height, title,
                                                                  menu=EDITOR_MENU if menu else None)
        self.gutter_w = 0.55
        self.gutter = Rectangle(width=self.gutter_w, height=height, fill_color="#f3f3f6", fill_opacity=1, stroke_width=0)
        self.gutter.align_to(self.body, LEFT).align_to(self.body, UP)
        self.highlight = Rectangle(width=width - self.gutter_w, height=self.lh * 1.02, fill_color="#fff3b0",
                                   fill_opacity=0, stroke_width=0)
        self.highlight.align_to(self.body, RIGHT)
        self.code = VGroup()
        self.numbers = VGroup()
        colours = highlight_code("\n".join(self.lines_src))
        for i, src in enumerate(self.lines_src, start=1):
            self.code.add(mono_markup(colours[i - 1] if i - 1 < len(colours) else [], font_size, self.anchor(i)))
            num = Text(str(i), font=MONO, font_size=font_size * 0.8, color="#9a9aa8")
            num.move_to([self.gutter.get_right()[0] - 0.12, self.line_y(i), 0], aligned_edge=RIGHT)
            self.numbers.add(num)
        self.arrow = Triangle(fill_color=ACCENT, fill_opacity=1, stroke_width=0).rotate(-PI / 2).scale(0.12)
        self.arrow.set_opacity(0)
        self.highlight.set_z_index(1)
        for m in (self.numbers, self.code, self.arrow):
            m.set_z_index(2)
        self.add(self.frame, self.body, self.gutter, self.titlebar, self.highlight, self.numbers, self.code, self.arrow)
        self.current = None
        if hidden:
            self.code.set_opacity(0)
            self.numbers.set_opacity(0)

    def type_line(self, scene, n, cps=14):
        """Type line n in, one character at a time (for an editor made with hidden=True)."""
        glyphs = self.code[n - 1]
        self.numbers[n - 1].set_opacity(1)
        if len(glyphs):
            scene.play(LaggedStart(*[ch.animate.set_opacity(1) for ch in glyphs], lag_ratio=1,
                                   run_time=max(0.4, len(self.lines_src[n - 1]) / cps)))
        else:
            scene.wait(0.2)

    def type_lines(self, scene, first, last, cps=14, gap=0.15):
        for n in range(first, last + 1):
            self.type_line(scene, n, cps)
            scene.wait(gap)

    def show_lines(self, first, last):
        for n in range(first, last + 1):
            self.code[n - 1].set_opacity(1)
            self.numbers[n - 1].set_opacity(1)

    @property
    def k(self):
        """Current scale of the window relative to how it was built (so positions survive .scale())."""
        return self.body.width / self._w0

    def line_y(self, n):
        return self.body.get_top()[1] - (0.2 + self.lh / 2 + (n - 1) * self.lh) * self.k

    def anchor(self, n):
        return np.array([self.body.get_left()[0] + (self.gutter_w + 0.18) * self.k, self.line_y(n), 0])

    def col_x(self, n, c):
        return self.anchor(n)[0] + (c + 1) * self.cw * self.k

    def span(self, n, c0, c1, color=ACCENT, buff=0.04):
        """Rectangle around columns [c0, c1) of line n."""
        cw, lh = self.cw * self.k, self.lh * self.k
        w = (c1 - c0) * cw + 2 * buff
        r = RoundedRectangle(corner_radius=0.05, width=w, height=lh * 0.95, stroke_color=color, stroke_width=3)
        r.move_to([self.col_x(n, c0) - cw / 2 + (c1 - c0) * cw / 2, self.line_y(n), 0])
        r.set_z_index(3)
        return r

    def span_of(self, n, text, color=ACCENT, occurrence=0):
        src = self.lines_src[n - 1]
        start = -1
        for _ in range(occurrence + 1):
            start = src.index(text, start + 1)
        return self.span(n, start, start + len(text), color)

    def point_to(self, n):
        """Animation: move the yellow highlight and arrow to line n."""
        y = self.line_y(n)
        target_arrow = self.arrow.copy().set_opacity(1).move_to([self.frame.get_left()[0] - 0.18, y, 0])
        target_hl = self.highlight.copy().set_fill(opacity=1).set_y(y)
        self.current = n
        return AnimationGroup(self.arrow.animate.become(target_arrow), self.highlight.animate.become(target_hl))

    def clear_pointer(self):
        return AnimationGroup(self.arrow.animate.set_opacity(0), self.highlight.animate.set_fill(opacity=0))

    def replace_line(self, scene, n, new_src):
        """Retype line n as new_src (keeps lines_src in sync for span_of)."""
        old = self.code[n - 1]
        new = mono_markup(highlight_python(new_src), self.fs, self.anchor(n)).set_z_index(2)
        new.scale(self.k, about_point=self.anchor(n))
        self.lines_src[n - 1] = new_src
        self.code.submobjects[n - 1] = new
        scene.play(FadeOut(old), run_time=0.5)
        scene.remove(old)
        scene.play(LaggedStart(*[FadeIn(ch, run_time=0.01) for ch in new], lag_ratio=1,
                               run_time=max(0.8, 0.06 * len(new))))

    def flash_line(self, n, color=RED):
        bar = Rectangle(width=self.highlight.width, height=self.lh * self.k, fill_color=color, fill_opacity=0.25, stroke_width=0)
        bar.set_z_index(1.5)
        bar.move_to([self.highlight.get_center()[0], self.line_y(n), 0])
        return bar


class IdleShell(VGroup):
    """An IDLE shell window. write() returns an animation and keeps track of the cursor."""

    def __init__(self, width=6.2, rows=7, font_size=19, title="IDLE Shell 3.12.7", line_h=None, menu=False, **kw):
        super().__init__(**kw)
        self.fs = font_size
        self.cw = char_width(font_size)
        self.lh = line_h or font_size * 0.0185
        self.rows = rows
        height = rows * self.lh + 0.35
        self._w0 = width
        self.body, self.titlebar, self.frame, self.menu = _window(width, height, title,
                                                                  menu=SHELL_MENU if menu else None)
        self.add(self.frame, self.body, self.titlebar)
        self.cols = int((width - 0.3) / self.cw)
        self.row, self.col = 0, 0
        self.line_groups = [VGroup()]   # one VGroup per visible row, used for scrolling
        self.content = VGroup()

    @property
    def k(self):
        return self.body.width / self._w0

    def anchor(self, row):
        k = self.k
        return np.array([self.body.get_left()[0] + 0.12 * k,
                         self.body.get_top()[1] - (0.17 + self.lh / 2 + row * self.lh) * k, 0])

    def _scroll(self, scene):
        top = self.line_groups.pop(0)
        others = VGroup(*self.line_groups)
        self.row -= 1
        step = UP * self.lh * self.k
        anims = [FadeOut(top, shift=step)] if len(top) else []
        if len(others):
            anims.append(others.animate.shift(step))
        if anims:
            scene.play(*anims, run_time=0.25)
        # lines scrolled out of view are gone: drop them, so fading the shell's content later can't bring them back
        self.content.remove(*top.submobjects)

    def write(self, scene, text, kind="out", type_speed=0.14, run_time=0.6):
        """Play `text` appearing in the shell (typed if kind == 'in')."""
        color = {"out": IDLE["stdout"], "in": IDLE["stdin"], "err": IDLE["stderr"], "prompt": IDLE["prompt"]}[kind]
        # hard-wrap at the window width, like the real shell
        wrapped, col = [], self.col
        for ch in text:
            if ch != "\n" and col >= self.cols:
                wrapped.append("\n")
                col = 0
            wrapped.append(ch)
            col = 0 if ch == "\n" else col + 1
        parts = "".join(wrapped).split("\n")
        for i, part in enumerate(parts):
            if part:
                g = mono_markup([(part, color)], self.fs, self.anchor(self.row), col=self.col)
                g.scale(self.k, about_point=self.anchor(self.row))
                self.col += len(part)
                self.line_groups[-1].add(g)
                self.content.add(g)
                if len(g):
                    if kind == "in" and type_speed > 0:
                        scene.play(LaggedStart(*[FadeIn(ch, run_time=0.01) for ch in g],
                                               lag_ratio=1, run_time=max(0.2, type_speed * len(g))))
                    else:
                        scene.play(FadeIn(g), run_time=run_time)
            if i < len(parts) - 1:
                self.row += 1
                self.col = 0
                self.line_groups.append(VGroup())
                if self.row >= self.rows:
                    self._scroll(scene)

    def prompt(self, scene):
        """The >>> prompt: Python is waiting for an instruction."""
        self.write(scene, ">>> ", "prompt", run_time=0.3)

    def ask(self, scene, code, result=None, kind="out"):
        """Type `code` at the >>> prompt and show `result` (if any) on the next line."""
        self.prompt(scene)
        self.write(scene, code + "\n", "in")
        if result is not None:
            self.write(scene, result + "\n", kind, run_time=0.5)

    def restart(self, scene, filename):
        """The line IDLE prints when you run a file with F5."""
        # Same text as idlelib.pyshell.restart_line, for a shell `self.cols` characters wide.
        # IDLE prints it all at once (it is not typed), so it appears in one quick fade.
        tag = f"= RESTART: C:/DISC112 Labs/{filename} ="
        if self.cols >= len(tag):
            div, mod = divmod(self.cols - len(tag), 2)
            line = f"{(div + mod) * '='}{tag}{div * '='}"
        else:
            line = tag[:-2]
        self.write(scene, line + "\n", "in", type_speed=0, run_time=0.15)

    def last_written(self):
        """The most recent non-empty glyph group (e.g. the value the user just typed)."""
        for g in reversed(self.content.submobjects):
            if len(g):
                return g
        return VGroup()

    def reset(self):
        anim = FadeOut(self.content) if len(self.content) else Wait(0.01)
        self.row, self.col = 0, 0
        self.line_groups = [VGroup()]
        self.content = VGroup()
        return anim


def type_name(v):
    return type(v).__name__


def value_text(v, fs):
    r = repr(v)
    if len(r) > 22:
        r = r[:20] + "…"
    return Text(r, font=MONO, font_size=fs, color=TYPE_COL.get(type_name(v), INK))


class MemoryPanel(VGroup):
    """Variables drawn as labelled boxes with a type tag. set_var() returns an animation."""

    def __init__(self, width=6.2, height=3.2, font_size=22, title="Memory", show_tags=True, label_w=1.75, box_w=2.9, **kw):
        super().__init__(**kw)
        self.fs = font_size
        self.box_w = box_w
        self.label_w = label_w          # room for the names, left of the boxes
        self.show_tags = show_tags      # type tags are first taught in 1.3; hide them before that
        self.bg = RoundedRectangle(corner_radius=0.15, width=width, height=height, fill_color=PANEL, fill_opacity=1,
                                   stroke_color=PANEL_EDGE, stroke_width=1.5)
        self.title = Text(title, font=UI, font_size=18, color=MUTED, weight=BOLD)
        self.title.align_to(self.bg, UL).shift(DR * 0.18)
        self.add(self.bg, self.title)
        self.rows = {}   # name -> dict(group, box, value, tag)
        self.row_h = 0.62

    def _row_pos(self, i):
        tl = self.bg.get_corner(UL)
        return np.array([tl[0] + 0.3, tl[1] - 0.75 - i * self.row_h, 0])

    def _make_tag(self, v):
        if not self.show_tags:
            return VGroup(Dot(radius=0.001).set_opacity(0))
        t = type_name(v)
        txt = Text(t, font=MONO, font_size=self.fs * 0.62, color=BG)
        pill = RoundedRectangle(corner_radius=0.1, width=txt.width + 0.2, height=0.28,
                                fill_color=TYPE_COL.get(t, INK), fill_opacity=1, stroke_width=0)
        txt.move_to(pill)
        return VGroup(pill, txt)

    def set_var(self, name, v):
        if name not in self.rows:
            i = len(self.rows)
            pos = self._row_pos(i)
            label = Text(name, font=MONO, font_size=self.fs, color=INK).move_to(pos, aligned_edge=LEFT)
            box = RoundedRectangle(corner_radius=0.08, width=self.box_w, height=0.48, stroke_color=MUTED, stroke_width=2,
                                   fill_color=BG, fill_opacity=1)
            box.move_to([self.bg.get_left()[0] + self.label_w, pos[1], 0], aligned_edge=LEFT)
            val = self._fit(value_text(v, self.fs), box)
            tag = self._make_tag(v).next_to(box, RIGHT, buff=0.15)
            self.rows[name] = dict(label=label, box=box, value=val, tag=tag, v=v)
            # Pop in only when the enlarged value still fits inside the box (long values fade in plainly).
            pop = 1.4 if val.width * 1.4 <= box.width - 0.1 else 1.0
            return LaggedStart(FadeIn(label, shift=RIGHT * 0.2), Create(box), FadeIn(val, scale=pop), FadeIn(tag),
                               lag_ratio=0.25, run_time=1.5)
        r = self.rows[name]
        old_t = type_name(r["v"])
        new_val = self._fit(value_text(v, self.fs), r["box"])
        new_tag = self._make_tag(v).move_to(r["tag"], aligned_edge=LEFT)
        anims = [FadeOut(r["value"], shift=UP * 0.3), FadeIn(new_val, shift=UP * 0.3),
                 ShowPassingFlash(SurroundingRectangle(r["box"], color=ACCENT, buff=0.04, stroke_width=5),
                                  time_width=0.6)]
        if type_name(v) != old_t:
            anims += [FadeOut(r["tag"], scale=0.5), FadeIn(new_tag, scale=1.6)]
            r["tag"] = new_tag
        r["value"], r["v"] = new_val, v
        return AnimationGroup(*anims, run_time=1.3)

    @staticmethod
    def _fit(val, box):
        """Centre a value in its box, shrinking it only if it would not fit."""
        if val.width > box.width - 0.16:
            val.scale_to_fit_width(box.width - 0.16)
        return val.move_to(box)

    def value_mob(self, name):
        return self.rows[name]["value"]

    def box(self, name):
        return self.rows[name]["box"]

    def tag(self, name):
        return self.rows[name]["tag"]

    def row(self, name):
        r = self.rows[name]
        return VGroup(r["label"], r["box"], r["value"], r["tag"])

    def contents(self):
        return VGroup(*[self.row(n) for n in self.rows])

    def reset(self):
        anim = FadeOut(self.contents()) if self.rows else Wait(0.01)
        self.rows = {}
        return anim


class Walkthrough:
    """Plays recorded Steps on an editor + memory + shell."""

    def __init__(self, scene, editor, memory=None, shell=None):
        self.s, self.ed, self.mem, self.sh = scene, editor, memory, shell

    def step(self, st, say=None, fly_inputs=True, pause=1.2, lookup=None):
        """Play one executed line. With `say`, the line gets its own narration beat (the default way to dry run).
        `lookup` names a variable the line reads: its value is outlined in memory and flies to where it is used
        (into the shell for a print, or into the box being stored)."""
        if say:
            with self.s.voice(say):
                self.step(st, None, fly_inputs, pause, lookup)
            return
        s = self.s
        s.play(self.ed.point_to(st.line), run_time=0.8)
        s.wait(0.4)
        typed, look_box = None, None
        if lookup and self.mem is not None and lookup in self.mem.rows:
            look_box = SurroundingRectangle(self.mem.box(lookup), color=ACCENT, buff=0.05).set_z_index(5)
            s.play(Create(look_box), run_time=0.6)
            typed = self.mem.value_mob(lookup).copy().set_z_index(6)
        for kind, text in st.output:
            if typed is not None and look_box is not None and kind == "out" and text.strip():
                k = self.sh.k
                target = self.sh.anchor(self.sh.row) + RIGHT * self.sh.col * self.sh.cw * k
                s.add(typed)
                s.play(typed.animate.scale(self.sh.fs / self.mem.fs * k).move_to(target, aligned_edge=LEFT),
                       run_time=1.0)
                s.remove(typed)
                typed = None
            self.sh.write(s, text, kind)
            if kind == "in":
                typed = self.sh.last_written()
        if st.error:
            bar = self.ed.flash_line(st.line)
            s.add(bar)
            for line in st.error_lines or ["Traceback (most recent call last):\n", st.error + "\n"]:
                self.sh.write(s, line, "err", run_time=0.4)
            s.play(FadeOut(bar))
            return
        if self.mem is None:
            s.wait(pause)
            return
        if look_box is not None:
            s.add(look_box)
        changed = [k for k, v in st.after.items() if k not in st.before or st.before[k] != v
                   or type(st.before[k]) is not type(v)]
        for name in changed:
            v = st.after[name]
            if fly_inputs and typed is not None and len(typed):
                ghost = typed.copy()
                s.add(ghost)
                new = name not in self.mem.rows
                anim = self.mem.set_var(name, v)
                target = self.mem.box(name).get_center()
                s.play(ghost.animate.move_to(target).set_opacity(0), anim, run_time=1.5)
                s.remove(ghost)
                typed = None
            else:
                s.play(self.mem.set_var(name, v))
        if look_box is not None:
            s.play(FadeOut(look_box), run_time=0.4)
        s.wait(pause)

    def run(self, steps, **kw):
        for st in steps:
            self.step(st, **kw)


class NarratedScene(Scene):
    """Scene with `with self.voice("..."):` — animations inside play under the narration; the block
    then waits until the narration has finished.

    self.chapter("Task 2: Calculator") marks a chapter. When the render finishes, output/<Scene>/ gets
    chapters.txt (YouTube description format), chapters.vtt (web player chapters), captions.vtt and
    captions.srt (subtitles), all timed from the render itself.
    """

    def setup(self):
        self.camera.background_color = BG
        self._chapters = []
        self._captions = []
        self._layout_issues = {}     # (kind, what) -> first time seen
        self._last_sample = -1.0
        self.add_updater(self._sample_layout)     # also catches problems in the middle of animations

    def _sample_layout(self, dt):
        if self.renderer.time - self._last_sample >= 0.25:
            self._last_sample = self.renderer.time
            self._check_layout()

    # ---- automatic layout check: anything visible outside the frame is logged with its time
    def play(self, *args, **kwargs):
        super().play(*args, **kwargs)
        self._check_layout()

    def wait(self, *args, **kwargs):
        super().wait(*args, **kwargs)
        self._check_layout()

    def _check_layout(self, margin=0.03):
        fw, fh = config.frame_width / 2, config.frame_height / 2

        def visible(m):
            try:
                return m.has_points() and (max(m.get_fill_opacity(), m.get_stroke_opacity()) > 0.05)
            except Exception:
                return False

        def walk(m, label):
            if isinstance(m, (Text, MarkupText)):
                label = "text " + repr(getattr(m, "original_text", getattr(m, "text", ""))[:60])
            if visible(m) and m.width > 0:
                x0, x1 = m.get_left()[0], m.get_right()[0]
                y0, y1 = m.get_bottom()[1], m.get_top()[1]
                if x0 < -fw - margin or x1 > fw + margin or y0 < -fh - margin or y1 > fh + margin:
                    key = label or type(m).__name__
                    if key not in self._layout_issues:
                        self._layout_issues[key] = (self.renderer.time,
                                                    f"x {x0:.2f}..{x1:.2f}  y {y0:.2f}..{y1:.2f}")
                    return
            for sub in m.submobjects:
                walk(sub, label)

        for m in self.mobjects:
            walk(m, None)
            self._check_containers(m)

    def _note(self, key, where):
        if key not in self._layout_issues:
            self._layout_issues[key] = (self.renderer.time, where)

    def _check_containers(self, top, tol=0.04):
        """Text that spills out of the window or box it belongs to (still on screen, but visibly wrong)."""
        def vis(m):
            try:
                return m.has_points() and max(m.get_fill_opacity(), m.get_stroke_opacity()) > 0.05
            except Exception:
                return False

        def spill(glyphs, box, what):
            if not vis(box):
                return
            bx0, bx1 = box.get_left()[0], box.get_right()[0]
            for g in glyphs.family_members_with_points():
                if vis(g) and (g.get_right()[0] > bx1 + tol or g.get_left()[0] < bx0 - tol):
                    self._note(what, f"glyph x {g.get_left()[0]:.2f}..{g.get_right()[0]:.2f} vs box {bx0:.2f}..{bx1:.2f}")
                    return

        for m in top.get_family():
            if isinstance(m, IdleEditor):
                for i, line in enumerate(m.code):
                    spill(line, m.body, f"OVERFLOWS EDITOR {m.filename!r}: line {i + 1}")
            elif isinstance(m, IdleShell):
                spill(m.content, m.body, f"OVERFLOWS SHELL {m.titlebar[1].text!r}")
            elif isinstance(m, MemoryPanel):
                for name, r in m.rows.items():
                    spill(r["value"], r["box"], f"OVERFLOWS MEMORY BOX {name!r}")
                    if vis(r["label"]) and r["label"].get_right()[0] > r["box"].get_left()[0] - 0.02:
                        self._note(f"MEMORY LABEL {name!r} TOUCHES ITS BOX", "widen label_w")
                spill(m.contents(), m.bg, f"OVERFLOWS MEMORY PANEL {m.title.text!r}")

    def chapter(self, title):
        self._chapters.append((self.renderer.time, title))

    @contextmanager
    def voice(self, text, tail=0.25, caption=None):
        """`caption` overrides the subtitle text when the spoken text is spelled for the voice (e.g. 's t r')."""
        path, dur = tts(text)
        self.add_sound(path)
        t0 = self.renderer.time
        self._captions.append((t0, t0 + dur, caption or text))
        yield dur
        left = dur - (self.renderer.time - t0)
        if left > 0:
            self.wait(left)
        if tail:
            self.wait(tail)

    def say(self, text, tail=0.25, caption=None):
        with self.voice(text, tail, caption):
            pass

    def tear_down(self):
        write_timing_files(type(self).__name__, self._chapters, self._captions, self.renderer.time)
        write_layout_report(type(self).__name__, self._layout_issues)


def write_layout_report(name, issues):
    """output/<Scene>/layout_issues.txt: every object that went outside the frame (empty file = clean)."""
    from pathlib import Path
    out = Path(__file__).resolve().parent.parent / "output" / name
    out.mkdir(parents=True, exist_ok=True)
    lines = [f"{_yt(t)}  {'' if what.startswith(('OVERFLOWS', 'MEMORY')) else 'OFF-FRAME  '}{what}  ({where})" for what, (t, where) in sorted(issues.items(), key=lambda kv: kv[1][0])]
    (out / "layout_issues.txt").write_text("\n".join(lines) + ("\n" if lines else ""), encoding="utf-8")
    if lines:
        print(f"LAYOUT: {len(lines)} object(s) went outside the frame; see {out / 'layout_issues.txt'}")


def _ts(t, ms_sep="."):
    h, rem = divmod(t, 3600)
    m, s = divmod(rem, 60)
    return f"{int(h):02d}:{int(m):02d}:{s:06.3f}".replace(".", ms_sep)


def _yt(t):
    m, s = divmod(int(t), 60)
    h, m = divmod(m, 60)
    return f"{h}:{m:02d}:{s:02d}" if h else f"{m}:{s:02d}"


def _sentences(start, end, text):
    """Split one narration beat into sentence-sized subtitle cues, timed by length."""
    import re
    # Don't split after abbreviations such as "Rs." ("Total: Rs. 120" is one cue).
    parts = [p for p in re.split(
        r"(?<=[.?!])(?<!\bRs\.)(?<!\bMr\.)(?<!\bDr\.)(?<!\bvs\.)(?<!e\.g\.)(?<!i\.e\.)\s+",
        text.strip()) if p]
    total = sum(len(p) for p in parts) or 1
    t, out = start, []
    for p in parts:
        d = (end - start) * len(p) / total
        out.append((t, t + d, p))
        t += d
    return out


def write_timing_files(name, chapters, captions, end):
    from pathlib import Path
    out = Path(__file__).resolve().parent.parent / "output" / name
    out.mkdir(parents=True, exist_ok=True)
    if chapters:
        if chapters[0][0] > 1:          # YouTube needs the first chapter at 0:00
            chapters = [(0.0, "Intro")] + chapters
        chapters = [(0.0, chapters[0][1])] + chapters[1:]
        (out / "chapters.txt").write_text("\n".join(f"{_yt(t)} {title}" for t, title in chapters) + "\n", encoding="utf8")
        cues = ["WEBVTT", ""]
        for i, (t, title) in enumerate(chapters):
            nxt = chapters[i + 1][0] if i + 1 < len(chapters) else end
            cues += [f"{_ts(t)} --> {_ts(nxt)}", title, ""]
        (out / "chapters.vtt").write_text("\n".join(cues), encoding="utf8")
    cues_v, cues_s = ["WEBVTT", ""], []
    n = 0
    for a, b, text in captions:
        for s0, s1, line in _sentences(a, b, text):
            n += 1
            cues_v += [f"{_ts(s0)} --> {_ts(s1)}", line, ""]
            cues_s += [str(n), f"{_ts(s0, ',')} --> {_ts(s1, ',')}", line, ""]
    (out / "captions.vtt").write_text("\n".join(cues_v), encoding="utf8")
    (out / "captions.srt").write_text("\n".join(cues_s), encoding="utf8")


def dropdown(label, items, hover=None):
    """An open IDLE menu under `label` (a menu-bar Text). items: [(name, shortcut)] or "-" for a separator.
    Returns (group, {name: row}); the hovered row is highlighted."""
    rows = VGroup()
    named = {}
    for it in items:
        if it == "-":
            rows.add(Line(LEFT * 1.4, RIGHT * 1.4, stroke_color="#d0d0d8", stroke_width=1))
            continue
        name, key = it
        a = Text(name, font=UI, font_size=15, color="#222222")
        b = Text(key, font=UI, font_size=15, color="#666666")
        row = VGroup(a, b)
        named[name] = row
        rows.add(row)
    for r in named.values():
        r.arrange(RIGHT, buff=0.5)
    rows.arrange(DOWN, buff=0.16, aligned_edge=LEFT)
    width = max(r[0].width + r[1].width for r in named.values()) + 1.2
    for r in named.values():
        r[1].move_to([rows.get_left()[0] + width - 0.4, r[0].get_center()[1], 0], aligned_edge=RIGHT)
    box = Rectangle(width=width, height=rows.height + 0.3, fill_color=WHITE, fill_opacity=1,
                    stroke_color="#9a9aa8", stroke_width=1)
    box.move_to(rows).align_to(rows, LEFT).shift(LEFT * 0.2)
    group = VGroup(box, rows)
    group.next_to(label, DOWN, buff=0.08).align_to(label, LEFT).shift(LEFT * 0.1)
    if hover:
        r = named[hover]
        hl = Rectangle(width=width - 0.1, height=0.3, fill_color="#cce4ff", fill_opacity=1, stroke_width=0)
        hl.move_to([box.get_center()[0], r.get_center()[1], 0])
        group.insert(1, hl)
    group.set_z_index(8)
    return group, named


def mouse_pointer():
    pts = [[0, 0, 0], [0, -0.42, 0], [0.1, -0.32, 0], [0.18, -0.48, 0], [0.24, -0.45, 0], [0.16, -0.3, 0],
           [0.3, -0.3, 0]]
    p = Polygon(*pts, fill_color=WHITE, fill_opacity=1, stroke_color=BLACK, stroke_width=2)
    p.set_z_index(10)
    return p


def point_at(pointer, mob):
    """Animation: move the pointer so its tip touches the middle of `mob`."""
    return pointer.animate.shift(mob.get_center() - pointer.get_vertices()[0])


def save_dialog(folder="This PC  >  Local Disk (C:)  >  DISC112 Labs"):
    """A simplified Windows 'Save As' dialog. Returns (group, name_field, save_button)."""
    body = Rectangle(width=7, height=2.6, fill_color="#f3f3f6", fill_opacity=1, stroke_color="#8a8fa3", stroke_width=1.5)
    bar = Rectangle(width=7, height=0.38, fill_color="#e9e9ee", fill_opacity=1, stroke_width=0).next_to(body, UP, buff=0)
    title = Text("Save As", font=UI, font_size=16, color="#333333").move_to(bar).align_to(bar, LEFT).shift(RIGHT * 0.2)
    path = Text(folder, font=UI, font_size=17, color="#333333").align_to(body, UL).shift(DR * 0.3)
    lab1 = Text("File name:", font=UI, font_size=17, color="#333333")
    field = Rectangle(width=4.6, height=0.4, fill_color=WHITE, fill_opacity=1, stroke_color="#7a7a88", stroke_width=1)
    row1 = VGroup(lab1, field).arrange(RIGHT, buff=0.3)
    lab2 = Text("Save as type:", font=UI, font_size=17, color="#333333")
    kind = Text("Python files (*.py, *.pyw)", font=UI, font_size=17, color="#333333")
    row2 = VGroup(lab2, kind).arrange(RIGHT, buff=0.3)
    rows = VGroup(row1, row2).arrange(DOWN, buff=0.3, aligned_edge=LEFT).move_to(body).shift(UP * 0.05 + LEFT * 0.4)
    btn_t = Text("Save", font=UI, font_size=17, color=WHITE)
    btn = VGroup(RoundedRectangle(corner_radius=0.06, width=1.2, height=0.42, fill_color="#2f6fd6", fill_opacity=1,
                                  stroke_width=0), btn_t)
    btn_t.move_to(btn[0])
    btn.align_to(body, DR).shift(UL * 0.25)
    g = VGroup(body, bar, title, path, rows, btn)
    g.set_z_index(8)
    return g, field, btn


def title_card(kicker, title, sub=None):
    k = Text(kicker, font=UI, font_size=24, color=ACCENT, weight=BOLD)
    t = Text(title, font=UI, font_size=54, color=INK, weight=BOLD)
    g = VGroup(k, t)
    if sub:
        g.add(Text(sub, font=UI, font_size=26, color=MUTED))
    return g.arrange(DOWN, buff=0.3)


def caption(text, fs=26, color=INK):
    return Text(text, font=UI, font_size=fs, color=color)


def code_chip(text, fs=26, color=None):
    """Inline code in IDLE colours on a white chip."""
    g = mono_markup(highlight_python(text), fs, ORIGIN)
    bg = SurroundingRectangle(g, buff=0.12, corner_radius=0.08, fill_color=WHITE, fill_opacity=1, stroke_width=0)
    return VGroup(bg, g)


def pattern_card(name, idea, skeleton, used_in=None, width=8.4, code_fs=26):
    """A pattern card: the pattern's name, a one-line idea, and a code skeleton (blanks written as ___).

    First shown and explained in 1.4. Returns a VGroup with .name, .idea, .code (list of line groups), .used_in.
    """
    kicker = Text("PATTERN", font=UI, font_size=18, color=ACCENT, weight=BOLD)
    title = Text(name, font=UI, font_size=40, color=INK, weight=BOLD)
    if title.width > width - 0.8:
        title.scale_to_fit_width(width - 0.8)
    sub = Text(idea, font=UI, font_size=24, color=MUTED)
    if sub.width > width - 0.8:
        sub.scale_to_fit_width(width - 0.8)
    lines = skeleton.strip("\n").split("\n")
    lh = code_fs * 0.0185
    code = VGroup()
    for i, src in enumerate(lines):
        g = mono_markup(highlight_python(src), code_fs, np.array([0, -i * lh, 0]))
        code.add(g if len(g) else VGroup(Dot(radius=0.001).set_opacity(0).move_to([0, -i * lh, 0])))
    code_bg = SurroundingRectangle(code, buff=0.22, corner_radius=0.08, fill_color=WHITE, fill_opacity=1,
                                   stroke_width=0)
    code_block = VGroup(code_bg, code)
    parts = [kicker, title, sub, code_block]
    foot = None
    if used_in:
        foot = Text("Used in: " + used_in, font=UI, font_size=20, color=MUTED)
        parts.append(foot)
    body = VGroup(*parts).arrange(DOWN, buff=0.22, aligned_edge=LEFT)
    if code_block.width > width - 0.8:
        code_block.scale_to_fit_width(width - 0.8).align_to(body, LEFT)
    h = body.height + 0.7
    panel = RoundedRectangle(corner_radius=0.18, width=width, height=h, fill_color=PANEL, fill_opacity=1,
                             stroke_color=ACCENT, stroke_width=2)
    stripe = Rectangle(width=0.12, height=h - 0.36, fill_color=ACCENT, fill_opacity=1, stroke_width=0)
    body.move_to(panel).align_to(panel, LEFT).shift(RIGHT * 0.45)
    stripe.move_to(panel).align_to(panel, LEFT).shift(RIGHT * 0.12)
    card = VGroup(panel, stripe, body)
    card.name, card.idea, card.code, card.used_in = title, sub, code, foot
    return card
