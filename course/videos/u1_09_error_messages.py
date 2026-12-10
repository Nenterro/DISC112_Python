"""Unit 1 · Video 9 — Reading error messages.  Builds on: 1.7 (and 1.8).

How to read a traceback (bottom up), NameError, TypeError, ValueError, ZeroDivisionError, and SyntaxError as
IDLE 3.12 really shows it for a file run with F5: no RESTART, no traceback, a 'SyntaxError' message box
(runscript.ScriptBinding.checksyntax -> errorbox) and the ERROR tag (#ff7777) on the offending character in
the editor (editor.colorize_syntax_error). Runtime errors come from the tracer, so they match IDLE exactly.

Render:  ..\\.venv\\Scripts\\manim -qh u1_09_error_messages.py ErrorMessages
"""
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent.parent))
from engine.idle import *          # noqa: E402,F403
from engine.tracer import trace    # noqa: E402
from engine.u1_08_helpers import *  # noqa: E402,F403
from engine.idle_hints import backspace_line, edit_line, key_cap, press, type_in_line   # noqa: E402

N = dict(
    # ---- intro
    intro="So far, when Python stopped with red text, we fixed the problem and moved on. "
          "In this video, you'll learn to read those messages properly.",
    intro2="An error message isn't Python telling you off. It tells you three useful things: what went wrong, "
           "on which line, and the code on that line. Once you can read it, most errors take seconds to fix.",
    # ---- when python stops
    s1="Here's a small order program. It asks for the price and the quantity, works out the total, and prints it. "
       "Let's run it, with a price of two hundred and fifty, and a quantity of four.",
    s2="Line one: the price prompt. The user types two fifty, and int stores it.",
    s3="Line two: the quantity, four.",
    s4="Line three: total gets price times quantity. One thousand.",
    s5="Line four. Python stops, and the shell fills with red text.",
    s6="Look at what's above the red. The two prompts, and what the user typed, are still there. "
       "Lines one to three ran, top to bottom, as usual. Python only stopped when it reached a line it couldn't carry out. "
       "If there were more lines after it, none of them would run.",
    # ---- reading a traceback
    r1="This whole red message is called a traceback. It has four parts, and the best way to read it is from the bottom up.",
    r2="Start with the last line. Before the colon is the type of error: TypeError. After the colon is the message: "
       "can only concatenate str, not int, to str.",
    r3="Concatenate means join. So the message says: you can only join text onto text. And here, Python was given an int.",
    r4="The line above shows the code that failed, copied from your file. IDLE doesn't mark the exact spot, "
       "so find it yourself. The message is about joining, so look for the plus: that's the join that failed. "
       "On its left is the text, Total, Rs. On its right is total, which holds the int one thousand.",
    r4b="If you run Python outside IDLE, you may see little marks under this line. IDLE leaves them out.",
    r5="Above that, the File line says which file, and which line number: line four. "
       "The words 'in module' just mean the main part of your file. You can ignore them for now.",
    r6="And the first line, Traceback, most recent call last, is just a heading. It says: here's the trail to the error.",
    r7="So read it from the bottom: what went wrong, then the code that failed, then the line number.",
    r8="IDLE can take you straight to the line. Right-click on the File line in the shell, and choose Go to file slash line.",
    r9="IDLE opens the file, and selects that line.",
    r10="By the way, IDLE doesn't show line numbers in the editor unless you ask. To get them, like in our pictures, "
        "open the Options menu, and choose Show Line Numbers.",
    r11="Now the fix for this TypeError: turn the number into text with str, the class way. Run it again, and it works.",
    # ---- NameError
    n1="You met NameError in video one point two. Here it is again. Let's run this.",
    n2="Bottom line first. NameError: name t o t l is not defined. Did you mean total?",
    n3="Python looked for a box labelled t o t l, and there isn't one. In the code line above, there it is, inside str. "
       "It's a typing slip. The box is called total.",
    n4="Remember, Did you mean is only a guess based on spelling. Here the guess is right. "
       "A NameError usually means a spelling or capital letter mismatch, or a variable used before it was stored.",
    n5="Here's a habit that prevents slips like this one: let IDLE spell long names for you. "
       "Delete the wrong name. Type the first few letters, t o t, and press Tab. "
       "Only one name fits, so IDLE writes total in full, spelled exactly the way it was stored.",
    n6="One catch: IDLE only knows your own names once the program has been run, "
       "or once you've typed them into the shell. We just ran this program, so total is there. "
       "If more than one name fits, Tab opens a list to choose from instead.",
    # ---- TypeError
    t1="TypeError means: this operation doesn't work with these types of values. You've seen one already: "
       "joining a number onto text without str. Here's the other common one.",
    t2="Line one: price gets twelve hundred.",
    t3="Line two: the user types a delivery charge of one fifty. There's no int around input this time.",
    t4="Line three: total gets price plus delivery. And Python stops.",
    t5="The last line: unsupported operand types for plus: int and str. An operand is a value on either side of the plus. "
       "So the message says: plus doesn't work between an int and a str.",
    t6="Now look at the Memory panel. delivery holds one five zero, in quotes, with a str tag. That's the clue. "
       "input always gives a string.",
    t7="So the error appears on line three, but the cause is on line two. The traceback shows where Python noticed the problem. "
       "The cause can be on an earlier line.",
    t8="The fix goes on line two: wrap the input in int. Now delivery holds the number one fifty, "
       "and the total is thirteen fifty.",
    # ---- ValueError
    v1="ValueError means: the type is fine, but this particular value can't be used. "
       "You'll see it most often with int and float.",
    v2="This line asks for a quantity, and the user types the word five, in letters.",
    v3="Bottom line first. ValueError: invalid literal for int, with base ten: five. A literal is the text it was given, "
       "and base ten just means ordinary digits. So: int was given text that isn't a whole number.",
    v4="The code line shows int and input, and the code is fine. The problem is what was typed. "
       "The message ends with it: five, in quotes. "
       "Typed as the digit five, it works.",
    v5="Here's a trickier one. A price, typed as forty nine point nine nine.",
    v6="ValueError again. int only accepts whole numbers. Text with a decimal point in it isn't a whole number, "
       "so int refuses.",
    v7="If prices can have paisa, use float instead of int. float accepts forty nine point nine nine.",
    # ---- ZeroDivisionError
    z1="One more error that happens while a program runs. This program splits a bill equally. "
       "Let's say the user types zero people.",
    z2="Bottom up again. ZeroDivisionError: division by zero. Then the code: share gets bill divided by people. "
       "Look at what is on the right of the slash: people. The Memory panel shows people holds zero, "
       "and you can't divide by zero.",
    z3="Later in the course, you'll learn to check a value with if, before you use it.",
    # ---- SyntaxError
    x1="Every error so far happened while the program was running. Lines before the error ran, "
       "and printed their output. SyntaxError is different.",
    x2="Before Python runs a file, it reads the whole thing, to check that it's valid Python. "
       "If anything breaks the rules of the language, like a missing bracket, a missing quote, or a missing plus, "
       "Python won't run any of it. Not even line one.",
    x3="Here's a program with a missing bracket. Watch what IDLE does when we press F5.",
    x4="There's no RESTART line, and no traceback in the shell. The program never started. Instead, IDLE pops up "
       "a box titled SyntaxError, with the message: bracket was never closed.",
    x5="And in the editor, IDLE marks a spot in red, and puts the cursor there. Here, it's the opening bracket after print. "
       "That bracket was opened, but never closed.",
    x6="Click OK, add the missing bracket at the end of the line, and press F5 again. "
       "Now the file is valid Python, so it runs.",
    x7="Here's another one. Can you see what's missing on line three?",
    x8="The message says: invalid syntax. Perhaps you forgot a comma? And the red mark is on the quote, "
       "at the start of the text.",
    x9="Python found two things side by side, the text, and str of total, with nothing joining them. "
       "Its guess is a comma. But that's only a guess. In our class style, the missing piece is a plus. "
       "Like Did you mean, read the hint, then think for yourself.",
    x10="One tip. The red mark shows where Python noticed the problem. If that spot looks fine, "
        "look just before it, including the end of the line above.",
    x11="And remember from video one point two: in the shell, a SyntaxError is shown as one red line, "
        "because there's only one line to check.",
    # ---- cheat sheet
    ch1="Here's a summary to keep. For each error: what it usually means, and where to look.",
    ch2="NameError: a spelling or capital letter mismatch, or a variable used before it was stored. "
        "Check the name in the message, and the line that stores it.",
    ch3="TypeError: two types that don't mix, usually text and a number. Check the type on each side of the plus. "
        "The cause is often an earlier line, like an input without int.",
    ch4="ValueError: int or float was given text it can't convert. Check what was typed, and whether you need float.",
    ch5="ZeroDivisionError: dividing by zero. Check the value on the right of the slash.",
    ch6="SyntaxError: a missing bracket, quote, or plus. Nothing runs. Check the red mark in the editor, "
        "and just before it.",
    # ---- bug hunt
    bh1="Bug hunt. This program should print an order line, like: Notebook, times three, equals Rs. three sixty. "
        "Before we run it: which line will fail, with which error? And how would you fix it? Pause the video.",
    bh2="Let's run it, with a quantity of three. Lines one to four run without a problem.",
    bh3="Line five stops. Bottom up: TypeError, can only concatenate str, not int, to str. "
        "Then the code. Look for a plus that joins something that isn't text: the second plus, "
        "where quantity is joined on. Then the File line: line five.",
    bh4="quantity holds the int three. To join it onto text, it needs str. So the fix is str of quantity. Run it again.",
    bh5="Notebook x 3 = Rs. 360. If you found it before we ran it, well done.",
    # ---- recap
    rc1="Let's recap. When Python stops, it prints a traceback. Lines before the error have already run, "
        "and their output stays in the shell.",
    rc2="Read it from the bottom up: the error type and message, then the code that failed, "
        "then the file and line number.",
    rc3="NameError: a name Python doesn't know. TypeError: types that don't mix. ValueError: text that int or float "
        "can't convert. ZeroDivisionError: dividing by zero.",
    rc4="A SyntaxError stops the whole file before it starts. IDLE shows a message box, and marks the spot in red in the editor.",
    rc5="The line in the message is where Python noticed the problem. The cause can be on an earlier line.",
    rc6="But some bugs give no error at all, just a wrong answer. In the next video, you'll learn to find those, with print.",
)
CAP = dict(
    n2="Bottom line first. NameError: name 'totl' is not defined. Did you mean: 'total'?",
    n3="Python looked for a box labelled totl, and there isn't one. In the code line above, there it is, inside str. "
       "It's a typing slip. The box is called total.",
    n5="Here's a habit that prevents slips like this one: let IDLE spell long names for you. "
       "Delete the wrong name. Type the first few letters, tot, and press Tab. "
       "Only one name fits, so IDLE writes total in full, spelled exactly the way it was stored.",
    x4="There's no RESTART line, and no traceback in the shell. The program never started. Instead, IDLE pops up "
       "a box titled SyntaxError, with the message: '(' was never closed.",
)

ORDER = """price = int(input('Item price:\\n'))
quantity = int(input('Quantity:\\n'))
total = price * quantity
print('Total: Rs. ' + total)
"""
ORDER_FIX = ORDER.replace("+ total)", "+ str(total))")
NAME = """price = 250
quantity = 4
total = price * quantity
print('Total: Rs. ' + str(totl))
"""
DELIVERY = """price = 1200
delivery = input('Delivery:\\n')
total = price + delivery
print('Total: Rs. ' + str(total))
"""
DELIVERY_FIX = DELIVERY.replace("delivery = input('Delivery:\\n')", "delivery = int(input('Delivery:\\n'))")
QTY = """quantity = int(input('Quantity:\\n'))
print('Quantity: ' + str(quantity))
"""
PRICE = """price = int(input('Item price:\\n'))
print('Price: Rs. ' + str(price))
"""
PRICE_FIX = PRICE.replace("int(input", "float(input")
SPLIT = """bill = 3000
people = int(input('People:\\n'))
share = bill / people
print('Each pays: Rs. ' + str(share))
"""
SYN1 = """price = 250
total = price * 4
print('Total: ' + str(total)
"""
SYN1_FIX = SYN1.replace("str(total)\n", "str(total))\n")
SYN2 = """price = 250
total = price * 4
print('Total: ' str(total))
"""
NOTEBOOK = """item = 'Notebook'
price = 120
quantity = int(input('Quantity:\\n'))
total = price * quantity
print(item + ' x ' + quantity + ' = Rs. ' + str(total))
"""
NOTEBOOK_FIX = NOTEBOOK.replace("+ quantity +", "+ str(quantity) +")


def keycap(text, fs=30):
    t = Text(text, font=UI, font_size=fs, color="#222222", weight=BOLD)
    bg = RoundedRectangle(corner_radius=0.1, width=max(0.9, t.width + 0.4), height=0.75, fill_color="#f3f3f6",
                          fill_opacity=1, stroke_color="#8a8fa3", stroke_width=2)
    t.move_to(bg)
    return VGroup(bg, t)


def traceback_panel(lines, fs=28):
    """The traceback lines, big, in IDLE's error red on white (for reading it slowly)."""
    lines = [l.rstrip("\n") for l in lines]
    cw = char_width(fs)
    lh = fs * 0.0185 * 1.25
    width = max(len(l) for l in lines) * cw + 0.7
    bg = RoundedRectangle(corner_radius=0.1, width=width, height=len(lines) * lh + 0.5, fill_color=WHITE,
                          fill_opacity=1, stroke_color="#8a8fa3", stroke_width=1.5)
    rows = VGroup()
    x0 = bg.get_left()[0] + 0.35
    for i, l in enumerate(lines):
        y = bg.get_top()[1] - 0.25 - lh / 2 - i * lh
        g = mono_markup([(l, IDLE["stderr"])], fs, np.array([x0, y, 0]))
        rows.add(g if len(g) else VGroup(Dot(radius=0.001).set_opacity(0).move_to([x0, y, 0])))
    panel = VGroup(bg, rows)
    panel.rows, panel.bg, panel.cw, panel.lh = rows, bg, cw, lh
    panel.x0 = x0
    return panel


def glyphs_of(piece, line, sub, occurrence=0):
    """The glyphs of `sub` inside a shell piece that shows `line` (spaces have no glyphs, so count only non-spaces)."""
    i = -1
    for _ in range(occurrence + 1):
        i = line.index(sub, i + 1)
    a = len(line[:i].replace(" ", "").replace("\n", ""))
    return piece[a:a + len(sub.replace(" ", ""))]


def at_frac(scene, t0, d, frac):
    """Wait until `frac` of a narration clip of length d (started at t0) has played, to sync a picture to a word."""
    scene.wait(max(0.1, t0 + frac * d - scene.renderer.time))


class ErrorMessages(NarratedScene):

    def construct(self):
        for title, part in [("Intro", self.intro), ("When Python stops", self.stops),
                            ("Reading a traceback", self.reading),
                            ("NameError", self.name_error), ("TypeError", self.type_error),
                            ("ValueError", self.value_error), ("ZeroDivisionError", self.zero_div),
                            ("SyntaxError: nothing runs", self.syntax_error),
                            ("Error cheat sheet", self.cheat_sheet), ("Bug hunt", self.bug_hunt),
                            ("Recap", self.recap)]:
            self.chapter(title)
            part()

    # editor top left, Memory top right, a full-width shell along the bottom (tracebacks never wrap)
    def layout(self, code, filename, rows=11, mem_h=2.4, min_lines=4, ed_w=7.2, fs=22, label_w=1.75, box_w=2.6,
               mem_fs=22):
        # left margin 0.4 (not 0.25) so the line pointer to the left of the editor stays inside the frame
        ed = IdleEditor(code, filename, width=ed_w - 0.15, font_size=fs, menu=True, min_lines=min_lines)
        ed.to_corner(UL, buff=0.25)
        ed.shift(RIGHT * (-7.1 + 0.4 - ed.frame.get_left()[0]))
        mem_w = 14.2 - 0.25 - ed_w - 0.3 - 0.25
        mem = SnugMemoryPanel(width=mem_w, height=mem_h, font_size=mem_fs, label_w=label_w, box_w=box_w).to_corner(UR, buff=0.25)
        sh = IdleShell(width=13.7, rows=rows, font_size=18, menu=True).to_edge(DOWN, buff=0.25)
        return ed, mem, sh, Walkthrough(self, ed, mem, sh)

    def clear_all(self):
        self.play(*[FadeOut(m) for m in self.mobjects])

    def run_fast(self, wt, steps, pause=0.15):
        for st in steps:
            wt.step(st, pause=pause)

    # ------------------------------------------------------------------ intro
    def intro(self):
        card = title_card("UNIT 1 · VIDEO 9", "Reading error messages", "what went wrong, and where")
        with self.voice(N["intro"]):
            self.play(FadeIn(card, shift=UP * 0.3), run_time=1.2)
        three = VGroup(*[caption(t, 28, INK) for t in ("what went wrong", "which line", "the code on that line")])
        three.arrange(RIGHT, buff=0.9).next_to(card, DOWN, buff=0.8)
        with self.voice(N["intro2"]) as d:
            t0 = self.renderer.time
            for frac, item in zip((0.3, 0.4, 0.5), three):
                at_frac(self, t0, d, frac)
                self.play(FadeIn(item, shift=UP * 0.15), run_time=0.6)
        self.play(FadeOut(card), FadeOut(three))

    # ------------------------------------------------------------------ when python stops
    def stops(self):
        ed, mem, sh, wt = self.layout(ORDER, "order.py")
        steps = trace(ORDER, inputs=["250", "4"], path="C:/DISC112 Labs/order.py")
        self.order_err = steps[-1].error_lines
        with self.voice(N["s1"]):
            self.play(FadeIn(ed), FadeIn(mem), FadeIn(sh))
        sh.restart(self, "order.py")
        wt.step(steps[0], say=N["s2"], pause=0.4)
        wt.step(steps[1], say=N["s3"], pause=0.4)
        wt.step(steps[2], say=N["s4"], lookup="price", pause=0.4)
        wt.step(steps[3], say=N["s5"])
        before = VGroup(*sh.content[1:5])
        with self.voice(N["s6"]):
            self.play(Circumscribe(before, color=ACCENT, buff=0.06), run_time=1.5)
            done = VGroup(*[tick(26).next_to(ed.code[i], RIGHT, buff=0.25).set_z_index(6) for i in range(3)])
            self.play(LaggedStart(*[FadeIn(d) for d in done], lag_ratio=0.4))
            stop = cross(26).next_to(ed.code[3], RIGHT, buff=0.25).set_z_index(6)
            self.play(FadeIn(stop))
        self.stops_mobs = (ed, mem, sh, wt)
        self.play(FadeOut(VGroup(done, stop)), ed.clear_pointer())
        self.clear_all()

    # ------------------------------------------------------------------ reading a traceback
    def reading(self):
        panel = traceback_panel(self.order_err, fs=26).move_to(UP * 1.6 + LEFT * 0.55)
        rows = panel.rows
        with self.voice(N["r1"]):
            self.play(FadeIn(panel, shift=UP * 0.2))
            arrow = Arrow(panel.bg.get_corner(DR) + RIGHT * 0.25 + UP * 0.1, panel.bg.get_corner(UR) + RIGHT * 0.25 + DOWN * 0.1,
                          color=ACCENT, buff=0)
            up = caption("read\nbottom\nup", 22, ACCENT).next_to(arrow, RIGHT, buff=0.1)
            if up.get_right()[0] > 7:
                VGroup(arrow, up).shift(LEFT * (up.get_right()[0] - 6.9))
            self.play(GrowArrow(arrow), FadeIn(up))

        def badge(i, n):
            c = Circle(radius=0.2, fill_color=ACCENT, fill_opacity=1, stroke_width=0)
            t = Text(str(n), font=UI, font_size=22, color=BG, weight=BOLD).move_to(c)
            return VGroup(c, t).next_to(panel.bg, LEFT, buff=0.12).set_y(rows[i].get_y() if len(rows[i]) else 0)

        legend = VGroup()

        def note(n, text, color=INK):
            row = VGroup(badge(0, n).copy(), caption(text, 26, color)).arrange(RIGHT, buff=0.25)
            return row

        notes = [note(1, "error type : message   (what went wrong)"),
                 note(2, "the code that failed: find the exact spot in it"),
                 note(3, "file name and line number"),
                 note(4, "just a heading")]
        legend = VGroup(*notes).arrange(DOWN, buff=0.22, aligned_edge=LEFT).next_to(panel, DOWN, buff=0.45)
        legend.set_x(0)
        # IDLE 3.12 traceback: 0 heading, 1 File line, 2 the code, 3 error type : message (no caret line)
        # the panel was moved after it was built, so measure the text's left edge now (panel.x0 is stale)
        col_x = lambda c: panel.bg.get_left()[0] + 0.35 + (c + 1) * panel.cw

        def col_box(row, c0, c1, color, sw=3):
            """An outline around columns c0..c1-1 of traceback row `row`."""
            return Rectangle(width=(c1 - c0) * panel.cw + 0.1, height=panel.lh * 0.95, stroke_color=color,
                             stroke_width=sw).move_to([col_x((c0 + c1 - 1) / 2), rows[row].get_y(), 0])

        b1 = badge(3, 1)
        with self.voice(N["r2"]):
            self.play(FadeIn(b1), FadeIn(notes[0]))
            colon = rows[3][:9]                               # TypeError
            self.play(Circumscribe(colon, color=ACCENT, buff=0.05))
            self.play(Circumscribe(rows[3][10:], color=ACCENT, buff=0.05))
        with self.voice(N["r3"]):
            gloss = caption("concatenate = join  →  you can only join text onto text", 26, ACCENT)
            gloss.next_to(legend, DOWN, buff=0.3)
            self.play(FadeIn(gloss))
            self.play(Circumscribe(rows[3][-15:], color=ACCENT, buff=0.05))
        b2 = badge(2, 2)
        src = self.order_err[2].rstrip("\n")                 # "    print('Total: Rs. ' + total)"
        pi = src.index("+")
        lq = src.index("'")
        plus_box = col_box(2, pi, pi + 1, ACCENT)
        left_box = col_box(2, lq, pi - 1, TYPE_COL["str"])
        right_box = col_box(2, pi + 2, pi + 7, TYPE_COL["int"])
        with self.voice(N["r4"]) as d:
            t0 = self.renderer.time
            at = lambda frac: self.wait(max(0.1, t0 + frac * d - self.renderer.time))   # sync to the words
            self.play(FadeOut(gloss), FadeIn(b2), FadeIn(notes[1]))
            self.play(Circumscribe(rows[2], color=ACCENT, buff=0.05), run_time=1.5)
            at(0.57)
            self.play(Create(plus_box))                       # "look for the plus"
            at(0.73)
            self.play(Create(left_box))                       # "On its left is the text"
            at(0.86)
            self.play(Create(right_box))                      # "On its right is total ... int"
        with self.voice(N["r4b"]):
            self.play(Circumscribe(rows[2], color=MUTED, buff=0.08, stroke_width=2), run_time=1.5)
        self.play(FadeOut(VGroup(plus_box, left_box, right_box)), run_time=0.5)
        b3 = badge(1, 3)
        with self.voice(N["r5"]):
            self.play(FadeIn(b3), FadeIn(notes[2]))
            line_txt = self.order_err[1].rstrip("\n")
            k = line_txt.index("line 4")
            ln = col_box(1, k, k + 6, ACCENT)
            self.play(Create(ln))
            m = line_txt.index("in <module>")
            mod = col_box(1, m, m + 11, MUTED)
            self.play(Create(mod))
            self.wait(1)
            self.play(FadeOut(mod))
        b4 = badge(0, 4)
        with self.voice(N["r6"]):
            self.play(FadeIn(b4), FadeIn(notes[3]))
        with self.voice(N["r7"]):
            for part in (rows[3], rows[2], rows[1]):          # bottom up: 1, 2, 3
                self.play(Circumscribe(part, color=ACCENT, buff=0.05), run_time=0.9)
                self.wait(0.6)
        self.play(FadeOut(VGroup(panel, arrow, up, legend, b1, b2, b3, b4, ln)))

        # going to the line: right-click the File line in the shell
        sh = IdleShell(width=13.7, rows=11, font_size=18, menu=True).to_edge(DOWN, buff=0.2)
        self.add(sh)
        self.play(FadeIn(sh))
        sh.restart(self, "order.py")
        for text, kind in (("Item price:\n", "out"), ("250\n", "in"), ("Quantity:\n", "out"), ("4\n", "in")):
            sh.write(self, text, kind, run_time=0.15)
        for l in self.order_err:
            sh.write(self, l, "err", run_time=0.15)
        file_line = sh.content[-3]                     # File "C:/DISC112 Labs/order.py", line 4
        ptr = mouse_pointer().move_to(UP * 2 + RIGHT * 3)
        menu = dropdown(file_line, [("Cut", ""), ("Copy", ""), ("Copy with prompts", ""), ("Paste", ""), "-",
                                    ("Go to file/line", ""), ("Squeeze", "")], hover="Go to file/line")[0]
        with self.voice(N["r8"]):
            self.play(FadeIn(ptr))
            self.play(point_at(ptr, file_line[20:30]), run_time=1)
            menu.next_to(ptr.get_vertices()[0], DR, buff=0.05)
            if menu.get_bottom()[1] < -3.9:
                menu.next_to(ptr.get_vertices()[0], UR, buff=0.05)
            self.play(FadeIn(menu), run_time=0.4)
            self.wait(1.2)
        ed = IdleEditor(ORDER, "order.py", width=7.2, font_size=22, menu=True).to_corner(UL, buff=0.3)
        ed.shift(RIGHT * (-7.1 + 0.4 - ed.frame.get_left()[0]))   # room for the line pointer
        sel = Rectangle(width=ed.highlight.width, height=ed.lh * 1.02, fill_color="#c0c0c0", fill_opacity=1,
                        stroke_width=0).move_to([ed.highlight.get_center()[0], ed.line_y(4), 0]).set_z_index(1.2)
        with self.voice(N["r9"]):
            self.play(FadeOut(menu), FadeOut(ptr))
            self.play(FadeIn(ed, shift=DOWN * 0.2))
            self.play(FadeIn(sel))
        opt = ed.menu["Options"]
        dd, named = dropdown(opt, [("Configure IDLE", ""), "-", ("Show Code Context", ""), ("Show Line Numbers", ""),
                                   ("Zoom Height", "Alt+2")], hover="Show Line Numbers")
        with self.voice(N["r10"]):
            self.play(Circumscribe(ed.numbers, color=ACCENT, buff=0.05))
            self.play(FadeIn(dd))
            self.wait(2)
            self.play(FadeOut(dd))
        with self.voice(N["r11"]):
            self.play(FadeOut(sel), sh.reset())
            ed.replace_line(self, 4, "print('Total: Rs. ' + str(total))")
            wt = Walkthrough(self, ed, None, sh)
            sh.restart(self, "order.py")
            self.run_fast(wt, trace(ORDER_FIX, inputs=["250", "4"]))
            self.play(ed.clear_pointer())
            self.play(FadeIn(tick(30).next_to(sh.content[-1], RIGHT, buff=0.2).set_z_index(6)))
        self.clear_all()

    # ------------------------------------------------------------------ NameError
    def name_error(self):
        ed, mem, sh, wt = self.layout(NAME, "order.py", rows=8)
        steps = trace(NAME, path="C:/DISC112 Labs/order.py")
        with self.voice(N["n1"]):
            self.play(FadeIn(ed), FadeIn(mem), FadeIn(sh))
            sh.restart(self, "order.py")
            self.run_fast(wt, steps)
        err = sh.content[-1]
        with self.voice(N["n2"], caption=CAP["n2"]):
            self.play(Circumscribe(err, color=ACCENT, buff=0.05), run_time=1.5)
        code_ln = sh.content[-2]                               # "    print('Total: Rs. ' + str(totl))"
        totl_box = SurroundingRectangle(glyphs_of(code_ln, steps[-1].error_lines[2], "totl"), color=ACCENT,
                                        buff=0.05, stroke_width=3)
        with self.voice(N["n3"], caption=CAP["n3"]) as d:
            t0 = self.renderer.time
            at_frac(self, t0, d, 0.33)
            self.play(Circumscribe(code_ln, color=ACCENT, buff=0.05), run_time=1.2)
            self.play(Create(totl_box))
            at_frac(self, t0, d, 0.8)
            self.play(Circumscribe(mem.row("total"), color=ACCENT, buff=0.06))
        self.play(FadeOut(totl_box), run_time=0.4)
        with self.voice(N["n4"]) as d:
            t0 = self.renderer.time
            self.play(Circumscribe(err[-19:], color=ACCENT, buff=0.05))     # Did you mean: 'total'?
            at_frac(self, t0, d, 0.45)                         # "Here the guess is right"
            self.play(Circumscribe(mem.row("total"), color=ACCENT, buff=0.06))
            at_frac(self, t0, d, 0.62)                         # "a spelling or capital letter mismatch"
            self.play(Circumscribe(ed.code[3], color=ACCENT, buff=0.05))
        self.play(ed.clear_pointer())
        # Tab completion in the editor: the list comes from the shell's running program (price, quantity, total
        # exist after this run), and 'tot' matches only total, so IDLE completes it without opening a list.
        src = ed.lines_src[3]                                  # print('Total: Rs. ' + str(totl))
        c = src.index("totl")
        # in the gap above the shell, under the word being typed (well away from the Memory panel's tags)
        tab = key_cap("Tab", 24).next_to(ed, DOWN, buff=0.1).set_x(ed.col_x(4, c + 1))
        with self.voice(N["n5"], caption=CAP["n5"]) as d:
            t0 = self.renderer.time
            cur = text_cursor(ed, 4, c + 4)
            at_frac(self, t0, d, 0.15)
            self.add(cur)
            self.play(Circumscribe(ed.code[3], color=ACCENT, buff=0.05), run_time=1.0)
            at_frac(self, t0, d, 0.39)                         # "Delete the wrong name"
            tail = src[c + 4:]                                 # "))"
            for i in range(1, 5):
                edit_line(self, ed, 4, src[:c + 4 - i] + tail)
                cur.move_to([ed.col_x(4, c + 4 - i) - ed.cw * ed.k / 2, ed.line_y(4), 0])
                self.wait(0.12)
            at_frac(self, t0, d, 0.5)                          # "Type the first few letters, t o t"
            for i, ch in enumerate("tot", start=1):
                edit_line(self, ed, 4, src[:c] + "tot"[:i] + tail)
                cur.move_to([ed.col_x(4, c + i) - ed.cw * ed.k / 2, ed.line_y(4), 0])
                self.wait(0.3)
            self.play(FadeIn(tab, shift=UP * 0.2), run_time=0.4)
            at_frac(self, t0, d, 0.63)                         # "and press Tab"
            press(self, tab)
            edit_line(self, ed, 4, src[:c] + "total" + tail)
            cur.move_to([ed.col_x(4, c + 5) - ed.cw * ed.k / 2, ed.line_y(4), 0])
            sp = ed.span(4, c, c + 5, color=TYPE_COL["str"])
            self.play(Create(sp))
        with self.voice(N["n6"]) as d:
            t0 = self.renderer.time
            self.play(Circumscribe(sh.content[0], color=ACCENT, buff=0.05), run_time=1.5)   # the RESTART: it was run
            at_frac(self, t0, d, 0.5)                          # "so total is there"
            self.play(Circumscribe(mem.row("total"), color=ACCENT, buff=0.06), run_time=1.5)
            at_frac(self, t0, d, 0.75)                         # "If more than one name fits, Tab opens a list"
            self.play(Circumscribe(tab, color=ACCENT, buff=0.06))
        self.remove(cur)
        self.clear_all()

    # ------------------------------------------------------------------ TypeError
    def type_error(self):
        ed, mem, sh, wt = self.layout(DELIVERY, "delivery.py", rows=9)
        steps = trace(DELIVERY, inputs=["150"], path="C:/DISC112 Labs/delivery.py")
        with self.voice(N["t1"]):
            self.play(FadeIn(ed), FadeIn(mem), FadeIn(sh))
        sh.restart(self, "delivery.py")
        wt.step(steps[0], say=N["t2"], pause=0.4)
        wt.step(steps[1], say=N["t3"], pause=0.4)
        wt.step(steps[2], say=N["t4"])
        tline = steps[-1].error_lines[-1]
        with self.voice(N["t5"]) as d:
            t0 = self.renderer.time
            self.play(Circumscribe(sh.content[-1], color=ACCENT, buff=0.05), run_time=1.5)
            at_frac(self, t0, d, 0.42)                         # "An operand is a value on either side of the plus"
            self.play(Circumscribe(sh.content[-2], color=ACCENT, buff=0.05))
            at_frac(self, t0, d, 0.72)                         # "between an int and a str"
            self.play(Circumscribe(glyphs_of(sh.content[-1], tline, "'int' and 'str'"), color=ACCENT, buff=0.05))
        with self.voice(N["t6"]):
            self.play(Circumscribe(mem.row("delivery"), color=ACCENT, buff=0.06), run_time=1.5)
            self.play(Circumscribe(mem.tag("delivery"), color=ACCENT, buff=0.05))
        with self.voice(N["t7"]):
            noticed = caption("noticed here", 24, RED).next_to(ed.code[2], RIGHT, buff=0.3).set_z_index(6)
            cause = caption("caused here", 24, ACCENT).next_to(ed.code[1], RIGHT, buff=0.3).set_z_index(6)
            if cause.get_right()[0] > ed.frame.get_right()[0] - 0.1:
                cause.next_to(ed.frame, DOWN, buff=0.15).align_to(ed.frame, RIGHT)
            self.play(FadeIn(noticed))
            self.play(FadeIn(cause), Create(ed.span_of(2, "input('Delivery:\\n')")))
        with self.voice(N["t8"]):
            self.play(*[FadeOut(m) for m in self.mobjects if isinstance(m, RoundedRectangle) and m.z_index == 3],
                      FadeOut(noticed), FadeOut(cause), ed.clear_pointer())
            ed.replace_line(self, 2, "delivery = int(input('Delivery:\\n'))")
            self.play(sh.reset(), mem.reset())
            sh.restart(self, "delivery.py")
            self.run_fast(wt, trace(DELIVERY_FIX, inputs=["150"]))
            self.play(ed.clear_pointer())
        self.clear_all()

    # ------------------------------------------------------------------ ValueError
    def value_error(self):
        ed, mem, sh, wt = self.layout(QTY, "order.py", rows=9, min_lines=2, mem_h=1.6)
        steps = trace(QTY, inputs=["five"], path="C:/DISC112 Labs/order.py")
        with self.voice(N["v1"]):
            self.play(FadeIn(ed), FadeIn(mem), FadeIn(sh))
        with self.voice(N["v2"]):
            sh.restart(self, "order.py")
            wt.step(steps[0])
        vline = steps[-1].error_lines[-1]
        with self.voice(N["v3"]) as d:
            t0 = self.renderer.time
            self.play(Circumscribe(sh.content[-1], color=ACCENT, buff=0.05), run_time=1.5)
            at_frac(self, t0, d, 0.42)                         # "A literal is the text it was given"
            self.play(Circumscribe(glyphs_of(sh.content[-1], vline, "'five'"), color=ACCENT, buff=0.05))
            at_frac(self, t0, d, 0.6)                          # "base ten just means ordinary digits"
            self.play(Circumscribe(glyphs_of(sh.content[-1], vline, "base 10"), color=ACCENT, buff=0.05))
        five = SurroundingRectangle(glyphs_of(sh.content[-1], steps[-1].error_lines[-1], "'five'"), color=ACCENT,
                                    buff=0.05, stroke_width=3)
        with self.voice(N["v4"]) as d:
            t0 = self.renderer.time
            self.play(Circumscribe(sh.content[-2], color=ACCENT, buff=0.05), run_time=1.5)
            at_frac(self, t0, d, 0.5)                          # "The message ends with it: five"
            self.play(Create(five))
            self.wait(1.0)
            self.play(FadeOut(five), sh.reset())
            sh.restart(self, "order.py")
            self.run_fast(wt, trace(QTY, inputs=["5"]))
            self.play(ed.clear_pointer())
        self.clear_all()

        ed, mem, sh, wt = self.layout(PRICE, "price.py", rows=9, min_lines=2, mem_h=1.6)
        steps = trace(PRICE, inputs=["49.99"], path="C:/DISC112 Labs/price.py")
        with self.voice(N["v5"]):
            self.play(FadeIn(ed), FadeIn(mem), FadeIn(sh))
            sh.restart(self, "price.py")
            wt.step(steps[0])
        pline = steps[-1].error_lines[-1]
        with self.voice(N["v6"]) as d:
            t0 = self.renderer.time
            self.play(Circumscribe(sh.content[-1], color=ACCENT, buff=0.05), run_time=1.5)
            at_frac(self, t0, d, 0.25)                         # "int only accepts whole numbers"
            self.play(Circumscribe(ed.span_of(1, "int"), color=ACCENT, buff=0.03))
            at_frac(self, t0, d, 0.5)                          # "Text with a decimal point in it"
            self.play(Circumscribe(glyphs_of(sh.content[-1], pline, "'49.99'"), color=ACCENT, buff=0.05))
        with self.voice(N["v7"]):
            self.play(ed.clear_pointer())
            ed.replace_line(self, 1, "price = float(input('Item price:\\n'))")
            self.play(sh.reset())
            sh.restart(self, "price.py")
            self.run_fast(wt, trace(PRICE_FIX, inputs=["49.99"]))
            self.play(ed.clear_pointer())
        self.clear_all()

    # ------------------------------------------------------------------ ZeroDivisionError
    def zero_div(self):
        ed, mem, sh, wt = self.layout(SPLIT, "split.py", rows=9)
        steps = trace(SPLIT, inputs=["0"], path="C:/DISC112 Labs/split.py")
        with self.voice(N["z1"]):
            self.play(FadeIn(ed), FadeIn(mem), FadeIn(sh))
            sh.restart(self, "split.py")
            self.run_fast(wt, steps)
        ppl = SurroundingRectangle(glyphs_of(sh.content[-2], steps[-1].error_lines[2], "people"), color=ACCENT,
                                   buff=0.05, stroke_width=3)
        with self.voice(N["z2"]) as d:
            t0 = self.renderer.time
            self.play(Circumscribe(sh.content[-1], color=ACCENT, buff=0.05))
            at_frac(self, t0, d, 0.3)                          # "Then the code"
            self.play(Circumscribe(sh.content[-2], color=ACCENT, buff=0.05))
            at_frac(self, t0, d, 0.52)                         # "on the right of the slash: people"
            self.play(Create(ppl))
            at_frac(self, t0, d, 0.7)                          # "The Memory panel shows people holds zero"
            self.play(Circumscribe(mem.row("people"), color=ACCENT, buff=0.06))
        with self.voice(N["z3"]):
            self.play(ed.clear_pointer(), FadeOut(ppl))
        self.clear_all()

    # ------------------------------------------------------------------ SyntaxError
    def syntax_error(self):
        head = caption("SyntaxError: nothing runs", 40, ACCENT).to_edge(UP, buff=0.5)
        a = VGroup(caption("Runtime errors", 30, INK),
                   caption("the program starts; lines before the error run", 24, MUTED)).arrange(DOWN, buff=0.15)
        b = VGroup(caption("SyntaxError", 30, RED),
                   caption("Python checks the whole file first; nothing runs", 24, MUTED)).arrange(DOWN, buff=0.15)
        VGroup(a, b).arrange(DOWN, buff=0.8).shift(UP * 0.2)
        with self.voice(N["x1"]) as d:
            t0 = self.renderer.time
            self.play(FadeIn(head), FadeIn(a))
            at_frac(self, t0, d, 0.3)                          # "Lines before the error ran"
            self.play(Circumscribe(a[1], color=ACCENT, buff=0.06))
        with self.voice(N["x2"]) as d:
            t0 = self.renderer.time
            self.play(FadeIn(b))
            at_frac(self, t0, d, 0.78)                         # "Python won't run any of it"
            self.play(Circumscribe(b[1], color=RED, buff=0.06))
        self.play(FadeOut(VGroup(head, a, b)))

        ed = IdleEditor(SYN1, "total.py", width=7.0, font_size=26, menu=True).to_corner(UL, buff=0.4).shift(DOWN * 0.3)
        sh = IdleShell(width=6.0, rows=6, font_size=20, menu=True).to_corner(UR, buff=0.4).shift(DOWN * 0.3)
        with self.voice(N["x3"]):
            self.play(FadeIn(ed), FadeIn(sh))
            sh.prompt(self)
            f5 = keycap("F5").next_to(ed, DOWN, buff=0.4)
            self.play(FadeIn(f5, scale=1.3))
            self.play(f5.animate.scale(0.85), run_time=0.15)
            self.play(f5.animate.scale(1 / 0.85), run_time=0.15)
        mark = error_mark(ed, 3, 5)
        cur = text_cursor(ed, 3, 6)
        dlg = error_dialog("SyntaxError", "'(' was never closed").move_to(DOWN * 1.9 + RIGHT * 1.0)
        with self.voice(N["x4"], caption=CAP["x4"]) as d:
            t0 = self.renderer.time
            self.play(FadeOut(f5), FadeIn(mark), FadeIn(cur))
            self.play(FadeIn(dlg, scale=0.9))
            self.wait(0.4)
            self.play(Circumscribe(sh.body, color=ACCENT, buff=0.04), run_time=1.5)   # "no traceback in the shell"
            at_frac(self, t0, d, 0.52)                         # "IDLE pops up a box titled SyntaxError"
            self.play(Circumscribe(dlg, color=ACCENT, buff=0.04))
            at_frac(self, t0, d, 0.8)                          # "with the message"
            self.play(Circumscribe(dlg.msg, color=ACCENT, buff=0.06))
        with self.voice(N["x5"]) as d:
            t0 = self.renderer.time
            self.play(Circumscribe(mark, color=ACCENT, buff=0.08))
            at_frac(self, t0, d, 0.3)                          # "and puts the cursor there"
            self.play(Circumscribe(cur, color=ACCENT, buff=0.06))
            at_frac(self, t0, d, 0.5)                          # "the opening bracket after print"
            self.play(Circumscribe(ed.code[2][5], color=RED, buff=0.06))
            at_frac(self, t0, d, 0.8)                          # "opened, but never closed"
            self.play(Circumscribe(ed.code[2][5:], color=RED, buff=0.06))
        ptr = mouse_pointer().move_to(RIGHT * 4 + DOWN * 3)
        with self.voice(N["x6"]):
            self.play(FadeIn(ptr))
            self.play(point_at(ptr, dlg.ok), run_time=0.8)
            self.play(FadeOut(dlg), FadeOut(ptr))
            self.play(FadeOut(mark), FadeOut(cur))
            ed.replace_line(self, 3, "print('Total: ' + str(total))")
            f5 = keycap("F5").next_to(ed, DOWN, buff=0.4)
            self.play(FadeIn(f5, scale=1.3))
            self.play(FadeOut(f5))
            wt = Walkthrough(self, ed, None, sh)
            sh.write(self, "\n")
            sh.restart(self, "total.py")
            self.run_fast(wt, trace(SYN1_FIX))
            self.play(ed.clear_pointer())
        self.play(FadeOut(VGroup(ed, sh, sh.content)))

        ed = IdleEditor(SYN2, "total.py", width=7.0, font_size=26, menu=True).to_corner(UL, buff=0.4).shift(DOWN * 0.3)
        sh = IdleShell(width=6.0, rows=6, font_size=20, menu=True).to_corner(UR, buff=0.4).shift(DOWN * 0.3)
        with self.voice(N["x7"]):
            self.play(FadeIn(ed), FadeIn(sh))
            sh.prompt(self)
            self.wait(1.5)
        mark = error_mark(ed, 3, 6)
        cur = text_cursor(ed, 3, 7)
        dlg = error_dialog("SyntaxError", "invalid syntax. Perhaps you forgot a comma?").move_to(DOWN * 1.9 + RIGHT * 1.0)
        with self.voice(N["x8"]):
            f5 = keycap("F5").next_to(ed, DOWN, buff=0.4)
            self.play(FadeIn(f5, scale=1.3))
            self.play(FadeOut(f5), FadeIn(mark), FadeIn(cur))
            self.play(FadeIn(dlg, scale=0.9))
            self.play(Circumscribe(dlg.msg, color=ACCENT, buff=0.06))
            self.play(Circumscribe(mark, color=ACCENT, buff=0.08))
        with self.voice(N["x9"]):
            self.play(dlg.animate.shift(DOWN * 0.5).set_opacity(0.0))
            self.remove(dlg)
            gap = ed.span(3, 15, 16, color=RED)
            self.play(Create(ed.span_of(3, "'Total: '")), Create(ed.span_of(3, "str(total)")))
            self.play(Create(gap))
            plus = caption("missing:  +", 28, ACCENT).next_to(ed, DOWN, buff=0.4).align_to(ed, LEFT)
            self.play(FadeIn(plus))
        with self.voice(N["x10"]) as d:
            t0 = self.renderer.time
            at_frac(self, t0, d, 0.1)                          # "The red mark shows where Python noticed"
            self.play(Circumscribe(mark, color=ACCENT, buff=0.08))
            at_frac(self, t0, d, 0.55)                         # "look just before it"
            self.play(Circumscribe(ed.code[2][:6], color=ACCENT, buff=0.06))
            at_frac(self, t0, d, 0.78)                         # "including the end of the line above"
            self.play(Circumscribe(ed.code[1], color=ACCENT, buff=0.06))
        self.play(*[FadeOut(m) for m in self.mobjects])
        sh2 = IdleShell(width=9, rows=4, font_size=28, menu=True)
        with self.voice(N["x11"]):
            self.play(FadeIn(sh2))
            sh2.ask(self, "2nd_item = 5", "SyntaxError: invalid decimal literal", kind="err")
        self.clear_all()

    # ------------------------------------------------------------------ cheat sheet
    def cheat_sheet(self):
        head = caption("Error cheat sheet", 40, ACCENT).to_edge(UP, buff=0.4)
        data = [("NameError", "spelling or capitals don't match;\nused before it was stored", "the name, and where it's stored"),
                ("TypeError", "text and a number mixed\n(no str(), or input without int())", "the type on each side of +;\nearlier lines"),
                ("ValueError", "int() / float() given text\nit can't convert ('five', '49.99')", "what was typed;\nint or float?"),
                ("ZeroDivisionError", "dividing by 0", "the value right of the /"),
                ("SyntaxError", "missing bracket, quote or +\n(nothing runs)", "the red mark in the editor,\nand just before it")]
        hdr = VGroup(caption("error", 24, MUTED), caption("usual cause", 24, MUTED), caption("where to look", 24, MUTED))
        col_x = [-6.6, -2.6, 2.4]
        rows = VGroup()
        y = 2.6
        hdr_g = VGroup()
        for t, x in zip(hdr, col_x):
            t.move_to([x, y, 0], aligned_edge=LEFT)
            hdr_g.add(t)
        y -= 0.55
        for name, cause, where in data:
            a = Text(name, font=MONO, font_size=24, color=RED)
            bcap = caption(cause, 22, INK)
            ccap = caption(where, 22, ACCENT)
            h = max(bcap.height, ccap.height, a.height)
            for t, x in zip((a, bcap, ccap), col_x):
                t.move_to([x, y - h / 2, 0], aligned_edge=LEFT)
            line = Line([-6.8, y + 0.15, 0], [6.8, y + 0.15, 0], color=PANEL_EDGE, stroke_width=1.5)
            rows.add(VGroup(line, a, bcap, ccap))
            y -= h + 0.45
        with self.voice(N["ch1"]):
            self.play(FadeIn(head), FadeIn(hdr_g))
        for key, r in zip(("ch2", "ch3", "ch4", "ch5", "ch6"), rows):
            with self.voice(N[key]) as d:
                t0 = self.renderer.time
                self.play(FadeIn(r, shift=RIGHT * 0.2))
                at_frac(self, t0, d, 0.5)                      # "Check ..." (where to look)
                self.play(Circumscribe(r[3], color=ACCENT, buff=0.08))
        self.wait(1)
        self.play(FadeOut(VGroup(head, hdr_g, rows)))

    # ------------------------------------------------------------------ bug hunt
    def bug_hunt(self):
        head = caption("Bug hunt", 40, ACCENT).to_edge(UP, buff=0.45)
        ed0 = IdleEditor(NOTEBOOK, "notebook.py", width=12.8, font_size=24, menu=True).move_to(UP * 0.1)
        with self.voice(N["bh1"]):
            self.play(FadeIn(head), FadeIn(ed0))
            bar = pause_bar().next_to(ed0, DOWN, buff=0.4)
            self.play(FadeIn(bar))
        self.wait(3)
        self.play(FadeOut(bar), FadeOut(head))
        ed, mem, sh, wt = self.layout(NOTEBOOK, "notebook.py", rows=9, min_lines=5, ed_w=9.4, fs=18,
                                      mem_h=3.0, label_w=1.55, box_w=1.6, mem_fs=19)
        self.play(ReplacementTransform(ed0, ed), FadeIn(mem), FadeIn(sh))
        steps = trace(NOTEBOOK, inputs=["3"], path="C:/DISC112 Labs/notebook.py")
        with self.voice(N["bh2"]):
            sh.restart(self, "notebook.py")
            self.run_fast(wt, steps[:4], pause=0.3)
        with self.voice(N["bh3"]) as d:
            t0 = self.renderer.time
            wt.step(steps[4])
            at_frac(self, t0, d, 0.12)                         # "TypeError, can only concatenate ..."
            self.play(Circumscribe(sh.content[-1], color=ACCENT, buff=0.05))
            at_frac(self, t0, d, 0.45)                         # "Then the code"
            self.play(Circumscribe(sh.content[-2], color=ACCENT, buff=0.05))
            line = steps[-1].error_lines[2]
            plus2 = SurroundingRectangle(glyphs_of(sh.content[-2], line, "+", occurrence=1), color=ACCENT, buff=0.05,
                                         stroke_width=3)
            qty = SurroundingRectangle(glyphs_of(sh.content[-2], line, "quantity"), color=TYPE_COL["int"], buff=0.05,
                                       stroke_width=3)
            at_frac(self, t0, d, 0.66)                         # "the second plus, where quantity is joined on"
            self.play(Create(plus2))
            self.play(Create(qty))
            at_frac(self, t0, d, 0.86)                         # "Then the File line: line five"
            self.play(Circumscribe(sh.content[-3], color=ACCENT, buff=0.05))
        with self.voice(N["bh4"]):
            self.play(FadeOut(plus2), FadeOut(qty), Circumscribe(mem.row("quantity"), color=ACCENT, buff=0.06))
            self.play(ed.clear_pointer())
            ed.replace_line(self, 5, "print(item + ' x ' + str(quantity) + ' = Rs. ' + str(total))")
            self.play(sh.reset(), mem.reset())
            sh.restart(self, "notebook.py")
        steps = trace(NOTEBOOK_FIX, inputs=["3"])
        with self.voice(N["bh5"]):
            self.run_fast(wt, steps, pause=0.2)
            self.play(ed.clear_pointer())
            self.play(FadeIn(tick(30).next_to(sh.content[-1], RIGHT, buff=0.2).set_z_index(6)))
        self.clear_all()

    # ------------------------------------------------------------------ recap
    def recap(self):
        head = caption("Recap", 40, ACCENT).to_edge(UP, buff=0.5)
        rows = [
            caption("Python stops at the first line it can't run; output before it stays", 28),
            caption("Read the traceback bottom up:  error : message  →  the code  →  line number", 28),
            VGroup(*[Text(t, font=MONO, font_size=24, color=RED) for t in
                     ("NameError", "TypeError", "ValueError", "ZeroDivisionError")]).arrange(RIGHT, buff=0.45),
            caption("SyntaxError: nothing runs; a message box, and a red mark in the editor", 28),
            caption("The line in the message is where Python noticed. The cause can be earlier.", 28),
        ]
        rows = VGroup(*rows).arrange(DOWN, buff=0.45, aligned_edge=LEFT).next_to(head, DOWN, buff=0.5)
        for r in rows:
            if r.width > 13.2:
                r.scale_to_fit_width(13.2)
        rows.arrange(DOWN, buff=0.45, aligned_edge=LEFT).next_to(head, DOWN, buff=0.5).set_x(0)
        self.play(FadeIn(head))
        for key, i in (("rc1", 0), ("rc2", 1), ("rc3", 2), ("rc4", 3), ("rc5", 4)):
            with self.voice(N[key]) as d:
                t0 = self.renderer.time
                self.play(FadeIn(rows[i], shift=RIGHT * 0.3), run_time=0.7)
                if key == "rc3":                               # each error as it is named
                    for frac, err_name in zip((0.02, 0.27, 0.5, 0.78), rows[i]):
                        at_frac(self, t0, d, frac)
                        self.play(Circumscribe(err_name, color=ACCENT, buff=0.06), run_time=0.9)
        nxt = caption("Next:  Debugging wrong answers with print", 30, MUTED).to_edge(DOWN, buff=0.5)
        with self.voice(N["rc6"]):
            self.play(FadeIn(nxt))
        self.wait(1.5)
        self.play(FadeOut(VGroup(head, rows, nxt)))


if __name__ == "__main__":   # print the narration as a readable script
    for k, v in N.items():
        print(f"[{k}] {v}\n")
