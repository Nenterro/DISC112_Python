"""Unit 1 · Video 1 — Your first program, IDLE & comments.  Builds on: nothing.

Introduces (first appearance in the course): the IDLE shell, the IDLE editor, the yellow line highlight,
the predict-the-output pause.

Render:  ..\\.venv\\Scripts\\manim -qh u1_01_first_program.py FirstProgram
"""
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent.parent))
from engine.idle import *          # noqa: E402,F403
from engine.tracer import trace    # noqa: E402

N = dict(
    # ---- intro
    intro="Welcome to the course. In this first video, you'll write and run your very first Python program.",
    intro2="You'll meet IDLE, the program we use in every lab. You'll learn your first instruction, print. "
           "And at the end, you'll learn how to leave notes in your code, and how to set up a lab file "
           "the way your lab sheets ask.",
    # ---- what is a program
    prog1="So, what is a program? A program is a list of instructions for the computer.",
    prog2="It's a lot like a recipe. A cook follows the steps in order. First this, then this, then this.",
    prog3="The computer does the same. It carries out your instructions one at a time, starting at the top, "
          "and working its way down.",
    prog4="But there's one big difference. If a recipe has a mistake, a human cook can guess what you meant. "
          "A computer never guesses. It does exactly what is written. Nothing more, and nothing less.",
    prog5="We write the instructions in a programming language. Ours is called Python. "
          "It's one of the most popular languages in the world, and it was designed to be easy to read.",
    # ---- the shell
    idle1="To write Python, we need somewhere to type it. In this course, and in every lab, we use a program called IDLE. "
          "IDLE comes with Python when you install it from python dot org.",
    idle2="When you open IDLE, this is the first window you see. It's called the shell.",
    idle3="These three arrows are called the prompt. They mean Python is ready, and waiting for you to type an instruction.",
    idle4="Let's give it one. We type the word print, an open bracket, a quote, the word Hello, another quote, "
          "and a close bracket. Then we press Enter.",
    idle5="Python carried out the instruction straight away, and showed the word Hello. "
          "In the shell, blue text is output: it's what the program shows.",
    parts1="Let's look closely at what we typed. print is the instruction. It means: show this on the screen.",
    parts2="The brackets hold whatever we're giving to print.",
    parts3="And the quotes mark where our text starts, and where it ends. Everything between them is shown exactly "
           "as we typed it. Notice that the quotes themselves don't appear in the output.",
    parts4="You can use single quotes or double quotes. Both work. In this course we'll use single quotes, "
           "the same as your lab sheets.",
    idle6="Let's try one more. Any text works, including spaces and numbers, as long as it's inside the quotes.",
    # ---- the editor
    ed1="The shell is great for trying out one instruction at a time. But a real program has many lines, "
        "and the shell forgets everything when you close it. For a program, we use IDLE's second window: the editor.",
    ed2="To open it, click the File menu, then New File.",
    ed3="This is the editor. Think of it as a blank page for your program. Let's type three lines.",
    ed4="Notice that nothing has happened. Typing in the editor doesn't run anything. "
        "The editor just holds your instructions, the way a recipe card holds the steps, "
        "until you tell Python to carry them out.",
    save1="Before we can run it, we have to save it. Click File, then Save. Or press Control S.",
    save2="Your lab sheets ask you to keep your work in its own folder, inside Documents. "
          "Give the file a name, and make sure it ends in dot p y. That ending tells the computer it's a Python file.",
    save3="In a lab, use exactly the file name your lab sheet gives you. It's usually the lab number and your roll number.",
    run1="Now we run it. Click the Run menu, then Run Module. Or just press F5. You'll be pressing F5 a lot.",
    run2="IDLE switches back to the shell. The first thing it shows is RESTART, and the name of your file. "
         "That just means Python is starting a fresh run of your program.",
    hl1="In real life, the whole program runs in the blink of an eye. So let's slow it right down. "
        "The yellow bar on the left shows the line Python is running at that moment. Python starts at line one.",
    hl2="Line one. print shows: Welcome to the shop.",
    hl3="Then Python moves down to line two, and shows the second message.",
    hl4="Then line three.",
    hl5="There are no more lines, so the program is finished. The prompt comes back, ready for the next instruction.",
    # ---- exactly as written
    ex0="Remember, the computer does exactly what is written. Let's prove it with three small experiments.",
    ex1="Experiment one. We move the last line to the top, and run the program again.",
    ex1b="Now Thank you for visiting comes first. Python has no idea that a goodbye belongs at the end. "
         "It just follows the order you wrote.",
    ex2="Experiment two, in the shell. Whatever is inside the quotes comes out exactly as typed.",
    ex2b="The extra spaces stay. Small letters stay small, and capitals stay capitals. Python doesn't tidy anything up. "
         "This matters in the labs, where your output often has to match the lab sheet exactly.",
    ex3="Experiment three. We type print with a capital P.",
    ex3b="Python stops, and shows a message in red. To Python, Print with a capital P is a completely different word, "
         "and it doesn't know that word. It even suggests what you might have meant, on the last line. "
         "But it still won't run it for you.",
    ex3c="Red text like this is called an error message. We'll learn to read these properly in a later video. "
         "For now, when you see red, check your spelling, your capitals, your brackets, and your quotes.",
    # ---- comments
    com1="So far, every line has been an instruction. But sometimes you want to write a note: for yourself, "
         "or for whoever marks your work. That's what comments are for.",
    com2="A comment starts with a hash sign. When Python sees a hash, it ignores everything after it on that line. "
         "In the editor, IDLE colours comments red, so they're easy to spot.",
    com3="Your lab sheets ask for this at the very top of every file: comments with your name, and your ID. "
         "And before each task, a comment with the task number, as a heading.",
    com4="Watch the yellow bar when we run it.",
    com5="It goes straight to line six. The comment lines, and the empty line, are skipped completely, "
         "because Python ignores them.",
    com6="Then line seven. Two lines of output, and none of the comments appear.",
    # ---- triple quotes
    tq1="One more trick from your lab sheets. In a lab you'll often write several tasks in the same file. "
        "Here, Task 1 is finished, and we've started Task 2.",
    tq2="Every time we press F5, Task 1 runs again too. That gets in the way while we work on Task 2. "
        "But we don't want to delete Task 1 either.",
    tq3="The answer: put three single quotes on a line before the task, and three more after it.",
    tq4="Look at the colours. Everything between the two sets of quotes has turned green. "
        "Python now treats the whole block as one piece of text, instead of as instructions. So none of it runs.",
    tq5="Let's run it. Python reaches the block on line five, sees that it's just text, and moves on without doing anything.",
    tq6="The next instruction it runs is on line eleven. Only Task 2's output appears.",
    tq7="When you want Task 1 back, delete the two sets of quotes. Your code is still there, unchanged. "
        "Before you submit a lab, do this for every task, so they all run.",
    tq8="Two warnings. Use exactly three quotes, not one or two. And always use a pair: one set before the block, "
        "and one after it. If you forget the closing set, everything below it turns green, and none of it runs.",
    # ---- predict
    pr1="Now it's your turn. Throughout this course, you'll see this screen: predict the output. When it appears, "
        "pause the video. Read the code, and work out exactly what the shell will show. Then press play, and check.",
    pr2="Guessing first and then checking sticks far better than just watching. Pause now.",
    pr3="Let's check. Line one is a comment, so it's skipped. Line two prints Order received.",
    pr4="Lines three to five are a block inside triple quotes, so Packing your order never runs.",
    pr5="Line six starts with a hash. It's a comment, even though it looks like code. So that's skipped too. "
        "And line seven prints Thank you. Two lines of output.",
    # ---- recap
    rc1="Let's recap. A program is a list of instructions. Python runs them from the top down, exactly as written.",
    rc2="The shell is for trying one instruction. The editor is for writing a whole program. "
        "Save with Control S, and run with F5.",
    rc3="print, with your text inside brackets and quotes, shows that text on the screen.",
    rc4="A hash starts a comment, which Python ignores. And three quotes before and after a block switch it off. "
        "Before you submit, switch every task back on.",
    rc5="In the next video, you'll learn how a program can remember things, using variables.",
)

SHOP = """print('Welcome to the shop')
print('Today we have tea and coffee')
print('Thank you for visiting')
"""
COMMENTS = """# Name: Ali Khan
# ID: 2029-11-001
# Lab 8

# Task 1
print('Welcome to the shop')
print('Today we have tea and coffee')
"""
TASKS = """# Name: Ali Khan
# ID: 2029-11-001

# Task 1
print('Welcome to the shop')
print('Today we have tea and coffee')

# Task 2
print('Your order is ready')
"""
TASKS_OFF = """# Name: Ali Khan
# ID: 2029-11-001

# Task 1
'''
print('Welcome to the shop')
print('Today we have tea and coffee')
'''

# Task 2
print('Your order is ready')
"""
TASKS_BROKEN = """# Name: Ali Khan
# ID: 2029-11-001

# Task 1
'''
print('Welcome to the shop')
print('Today we have tea and coffee')


# Task 2
print('Your order is ready')
"""
PREDICT = """# Lab 8 practice
print('Order received')
'''
print('Packing your order')
'''
# print('Out for delivery')
print('Thank you')
"""


def recipe_card():
    card = RoundedRectangle(corner_radius=0.15, width=4.6, height=3.2, fill_color="#fbf6e6", fill_opacity=1,
                            stroke_color="#c9bf9f", stroke_width=2)
    title = Text("Making tea", font=UI, font_size=30, color="#5a4a2a", weight=BOLD)
    steps = VGroup(*[Text(t, font=UI, font_size=26, color="#3a3020")
                     for t in ("1.  Boil water", "2.  Add tea leaves", "3.  Pour into a cup")])
    steps.arrange(DOWN, buff=0.35, aligned_edge=LEFT)
    VGroup(title, steps).arrange(DOWN, buff=0.45).move_to(card)
    return VGroup(card, title, steps), steps


class FirstProgram(NarratedScene):
    def construct(self):
        for title, part in [("Intro", self.intro), ("What is a program?", self.what_is_a_program),
                            ("Meet IDLE: the shell", self.shell), ("The editor: write, save, run", self.editor),
                            ("Exactly as written", self.exactly), ("Comments", self.comments),
                            ("Switching code off with '''", self.triple_quotes),
                            ("Predict the output", self.predict), ("Recap", self.recap)]:
            self.chapter(title)
            part()

    # ------------------------------------------------------------------ intro
    def intro(self):
        card = title_card("UNIT 1 · VIDEO 1", "Your first program", "IDLE, print() and comments")
        with self.voice(N["intro"]):
            self.play(FadeIn(card, shift=UP * 0.3), run_time=1.2)
        self.say(N["intro2"])
        self.play(FadeOut(card))

    # ------------------------------------------------------------------ what is a program
    def what_is_a_program(self):
        head = caption("What is a program?", 40, ACCENT).to_edge(UP, buff=0.6)
        with self.voice(N["prog1"]):
            self.play(FadeIn(head))
        card, steps = recipe_card()
        card.move_to(ORIGIN + DOWN * 0.3)
        with self.voice(N["prog2"]):
            self.play(FadeIn(card, shift=UP * 0.2))
            marker = SurroundingRectangle(steps[0], color=ACCENT, buff=0.12, corner_radius=0.06)
            self.play(Create(marker))
            for st in steps[1:]:
                self.wait(0.6)
                self.play(marker.animate.become(SurroundingRectangle(st, color=ACCENT, buff=0.12, corner_radius=0.06)))
        with self.voice(N["prog3"]):
            arrow = Arrow(card.get_corner(UR) + RIGHT * 0.4, card.get_corner(DR) + RIGHT * 0.4, color=ACCENT, buff=0)
            lab = caption("top to bottom", 26, ACCENT).next_to(arrow, RIGHT)
            self.play(FadeOut(marker), GrowArrow(arrow), FadeIn(lab))
        self.play(FadeOut(VGroup(card, arrow, lab)))
        cook = VGroup(caption("A human cook", 30, INK), caption("guesses what you meant", 26, MUTED)).arrange(DOWN)
        comp = VGroup(caption("A computer", 30, ACCENT), caption("does exactly what is written", 26, ACCENT)).arrange(DOWN)
        VGroup(cook, comp).arrange(RIGHT, buff=2.2).shift(DOWN * 0.2)
        with self.voice(N["prog4"]):
            self.play(FadeIn(cook))
            self.wait(1.5)
            self.play(FadeIn(comp))
            self.play(Circumscribe(comp, color=ACCENT))
        self.play(FadeOut(VGroup(cook, comp)))
        py = caption("Python", 60, TYPE_COL["int"]).shift(UP * 0.2)
        sub = caption("a programming language, designed to be easy to read", 28, MUTED).next_to(py, DOWN)
        with self.voice(N["prog5"]):
            self.play(FadeIn(py, scale=0.8))
            self.play(FadeIn(sub))
        self.play(FadeOut(VGroup(head, py, sub)))

    # ------------------------------------------------------------------ the shell
    def shell(self):
        where = VGroup(caption("IDLE", 54, INK), caption("comes with Python  ·  python.org", 28, MUTED)).arrange(DOWN)
        with self.voice(N["idle1"]):
            self.play(FadeIn(where))
        self.play(FadeOut(where))
        sh = IdleShell(width=10, rows=8, font_size=28, menu=True).move_to(DOWN * 0.2)
        with self.voice(N["idle2"]):
            self.play(FadeIn(sh, shift=UP * 0.2))
            self.play(Circumscribe(sh.titlebar[1], color=ACCENT, buff=0.06), run_time=1.2)
        with self.voice(N["idle3"]):
            sh.prompt(self)
            self.play(Circumscribe(sh.content[-1], color=ACCENT, buff=0.08))
        with self.voice(N["idle4"]):
            self.wait(1.0)
            sh.write(self, "print('Hello')", "in", type_speed=0.25)
            self.wait(0.5)
            enter = caption("Enter ↵", 26, ACCENT).next_to(sh, DOWN, buff=0.3)
            self.play(FadeIn(enter, shift=UP * 0.1))
            sh.write(self, "\n", "in")
        with self.voice(N["idle5"]):
            sh.write(self, "Hello\n", "out", run_time=0.6)
            self.play(Circumscribe(sh.content[-1], color=IDLE["stdout"], buff=0.08), FadeOut(enter))
        self.wait(0.5)

        # anatomy of print('Hello')
        # fade the text out first: shell.content is not part of the window, so shrinking the window
        # while the text fades would leave the text sticking out past the window's left edge
        self.play(FadeOut(sh.content), run_time=0.5)
        sh.reset()
        self.play(sh.animate.shift(UP * 1.75).scale(0.65))
        big = code_chip("print('Hello')", 60).move_to(DOWN * 1.2)
        self.play(FadeIn(big, shift=UP * 0.2))
        g = big[1]   # glyphs: p r i n t ( ' H e l l o ' )
        word, open_b, q1, text, q2, close_b = g[0:5], g[5], g[6], g[7:12], g[12], g[13]

        def label_under(mobs, words, color):
            br = Brace(VGroup(*mobs), DOWN, color=color)
            t = caption(words, 26, color).next_to(br, DOWN, buff=0.12)
            return VGroup(br, t)

        with self.voice(N["parts1"]):
            l1 = label_under([word], "the instruction: show this on screen", ACCENT)
            self.play(FadeIn(l1))
        with self.voice(N["parts2"]):
            self.play(FadeOut(l1))
            boxes = VGroup(SurroundingRectangle(open_b, color=TYPE_COL["int"], buff=0.06),
                           SurroundingRectangle(close_b, color=TYPE_COL["int"], buff=0.06))
            l2 = caption("brackets hold what we give to print", 26, TYPE_COL["int"]).next_to(big, DOWN, buff=0.45)
            self.play(Create(boxes), FadeIn(l2))
        with self.voice(N["parts3"]):
            self.play(FadeOut(boxes), FadeOut(l2))
            qb = VGroup(SurroundingRectangle(q1, color=TYPE_COL["str"], buff=0.06),
                        SurroundingRectangle(q2, color=TYPE_COL["str"], buff=0.06))
            l3 = caption("quotes mark where the text starts and ends", 26, TYPE_COL["str"]).next_to(big, DOWN, buff=0.45)
            self.play(Create(qb), FadeIn(l3))
            self.wait(1.5)
            out = Text("Hello", font=MONO, font_size=60, color=IDLE["stdout"])
            out_bg = SurroundingRectangle(out, buff=0.15, fill_color=WHITE, fill_opacity=1, stroke_width=0, corner_radius=0.08)
            shown = VGroup(out_bg, out).next_to(l3, DOWN, buff=0.4)
            note = caption("output: no quotes", 24, MUTED).next_to(shown, RIGHT, buff=0.3)
            self.play(FadeIn(shown), FadeIn(note))
        with self.voice(N["parts4"]):
            alt = code_chip('print("Hello")', 40)
            alt_note = caption("double quotes work too", 24, MUTED)
            alt_row = VGroup(alt, alt_note).arrange(RIGHT, buff=0.3).next_to(big, DOWN, buff=0.45)
            self.play(FadeOut(VGroup(qb, l3, shown, note)))
            self.play(FadeIn(alt_row))
            self.wait(1.5)
            self.play(alt_row.animate.set_opacity(0.35))
        self.play(FadeOut(VGroup(big, alt_row)))
        self.play(sh.animate.scale(1 / 0.65).move_to(DOWN * 0.2))
        with self.voice(N["idle6"]):
            sh.ask(self, "print('Welcome to DISC 112')", "Welcome to DISC 112")
            sh.ask(self, "print('Shop opens at 9')", "Shop opens at 9")
        self.wait(0.8)
        self.play(FadeOut(VGroup(sh, sh.content)))

    # ------------------------------------------------------------------ the editor
    def editor(self):
        sh = IdleShell(width=9, rows=6, font_size=24, menu=True).move_to(UP * 0.3)
        with self.voice(N["ed1"]):       # show the shell while the narration talks about it
            self.play(FadeIn(sh))
            sh.prompt(self)
        ptr = mouse_pointer().move_to(RIGHT * 3 + DOWN * 2)
        self.add(ptr)
        with self.voice(N["ed2"]):
            self.play(point_at(ptr, sh.menu["File"]), run_time=1)
            menu, items = dropdown(sh.menu["File"], [("New File", "Ctrl+N"), ("Open...", "Ctrl+O"), "-",
                                                     ("Save", "Ctrl+S"), ("Save As...", "Ctrl+Shift+S"), "-",
                                                     ("Exit IDLE", "Ctrl+Q")], hover="New File")
            self.play(FadeIn(menu), run_time=0.3)
            self.play(point_at(ptr, items["New File"][0]), run_time=0.8)
            self.wait(0.4)
        self.play(FadeOut(menu), FadeOut(VGroup(sh, sh.content)), run_time=0.4)

        ed = IdleEditor(SHOP, "first_program.py", width=10, font_size=28, menu=True, hidden=True, min_lines=5,
                        title="untitled").move_to(UP * 0.2)
        with self.voice(N["ed3"]):
            self.play(FadeIn(ed))
            self.play(ptr.animate.move_to(RIGHT * 5.5 + DOWN * 3))
        ed.type_lines(self, 1, 3, cps=12)
        with self.voice(N["ed4"]):
            self.wait(1)

        with self.voice(N["save1"]):
            self.play(point_at(ptr, ed.menu["File"]), run_time=1)
            menu, items = dropdown(ed.menu["File"], [("New File", "Ctrl+N"), ("Open...", "Ctrl+O"), "-",
                                                     ("Save", "Ctrl+S"), ("Save As...", "Ctrl+Shift+S"), "-",
                                                     ("Close Window", "Alt+F4")], hover="Save")
            self.play(FadeIn(menu), run_time=0.3)
            self.play(point_at(ptr, items["Save"][0]), run_time=0.8)
            self.wait(0.4)
            self.play(FadeOut(menu), run_time=0.3)
        dlg, field, btn = save_dialog()
        dlg.move_to(DOWN * 0.2)
        with self.voice(N["save2"]):
            self.play(FadeIn(dlg), run_time=0.6)
            path_box = SurroundingRectangle(dlg[3], color=ACCENT, buff=0.08)
            self.play(Create(path_box))
            self.wait(1.2)
            fname = Text("first_program.py", font=UI, font_size=18, color="#111111")
            fname.move_to(field).align_to(field, LEFT).shift(RIGHT * 0.12).set_z_index(9)
            self.play(FadeOut(path_box), AddTextLetterByLetter(fname, run_time=1.4))
            py_box = SurroundingRectangle(fname[-3:], color=ACCENT, buff=0.06).set_z_index(9)
            self.play(Create(py_box))
        with self.voice(N["save3"]):
            lab_name = caption("in a lab:  L8-2029-11-001.py", 26, ACCENT).next_to(dlg, DOWN, buff=0.35)
            self.play(FadeIn(lab_name))
            self.play(point_at(ptr, btn), run_time=0.8)
        self.play(FadeOut(VGroup(dlg, fname, py_box, lab_name)), run_time=0.4)
        new_title = fit_title(Text("first_program.py - C:/DISC112 Labs/first_program.py (3.12.7)", font=UI,
                                   font_size=16, color="#333333"), ed.titlebar[0], ed.titlebar[2])
        self.play(Transform(ed.titlebar[1], new_title))
        self.wait(0.5)

        with self.voice(N["run1"]):
            self.play(point_at(ptr, ed.menu["Run"]), run_time=1)
            menu, items = dropdown(ed.menu["Run"], [("Run Module", "F5"), ("Run... Customized", "Shift+F5"),
                                                    ("Check Module", "Alt+X"), ("Python Shell", "")], hover="Run Module")
            self.play(FadeIn(menu), run_time=0.3)
            self.play(point_at(ptr, items["Run Module"][0]), run_time=0.8)
            self.wait(0.4)
            self.play(FadeOut(menu), FadeOut(ptr), run_time=0.3)

        # side-by-side: editor left, shell right
        self.play(ed.animate.scale(0.62).to_edge(LEFT, buff=0.35).shift(UP * 0.6), run_time=1)
        sh = IdleShell(width=6.3, rows=8, font_size=17, menu=True).to_edge(RIGHT, buff=0.35).shift(UP * 0.4)
        self.play(FadeIn(sh, shift=LEFT * 0.3))
        with self.voice(N["run2"]):
            sh.restart(self, "first_program.py")
            self.play(Circumscribe(sh.content[-1], color=ACCENT, buff=0.06))
        wt = Walkthrough(self, ed, None, sh)
        steps = trace(SHOP)
        with self.voice(N["hl1"]):
            self.play(ed.point_to(1), run_time=0.8)
            self.play(Circumscribe(ed.highlight, color=ACCENT, buff=0.04), run_time=1.2)
        wt.step(steps[0], say=N["hl2"])
        wt.step(steps[1], say=N["hl3"])
        wt.step(steps[2], say=N["hl4"])
        with self.voice(N["hl5"]):
            self.play(ed.clear_pointer())
            sh.prompt(self)
        self.wait(0.6)
        self.ed, self.sh, self.wt = ed, sh, wt

    # ------------------------------------------------------------------ exactly as written
    def exactly(self):
        ed, sh, wt = self.ed, self.sh, self.wt
        self.say(N["ex0"])
        with self.voice(N["ex1"]):
            l1, l2, l3 = ed.code[0], ed.code[1], ed.code[2]
            y1, y2, y3 = ed.line_y(1), ed.line_y(2), ed.line_y(3)
            self.play(l3.animate.shift(RIGHT * 0.6), run_time=0.4)
            self.play(l3.animate.shift(UP * (y1 - y3) + LEFT * 0.6), l1.animate.shift(DOWN * (y1 - y2)),
                      l2.animate.shift(DOWN * (y2 - y3)), run_time=1.2)
            ed.code.submobjects = [l3, l1, l2]
            src = SHOP.split("\n")
            ed.lines_src[:3] = [src[2], src[0], src[1]]
            self.play(sh.reset())
            sh.restart(self, "first_program.py")
            swapped = "\n".join(ed.lines_src) + "\n"
            for st in trace(swapped):
                wt.step(st, pause=0.3)
            self.play(ed.clear_pointer())
        with self.voice(N["ex1b"]):
            self.play(Circumscribe(sh.content[-3], color=ACCENT, buff=0.06))
        self.wait(0.5)
        self.play(FadeOut(VGroup(ed, sh, sh.content)))

        # 63 columns, so the 62-character NameError line fits on one row; 9 rows, so nothing scrolls
        big = IdleShell(width=12, rows=9, font_size=24, menu=True).move_to(DOWN * 0.1)
        self.play(FadeIn(big))
        with self.voice(N["ex2"]):
            big.ask(self, "print('hello     WORLD')")
        with self.voice(N["ex2b"]):
            big.write(self, "hello     WORLD\n", "out", run_time=0.6)
            self.play(Circumscribe(big.content[-1], color=ACCENT, buff=0.06))
        with self.voice(N["ex3"]):
            big.ask(self, "Print('Hello')")
        with self.voice(N["ex3b"]):
            # pyshell#4: IDLE numbers every command typed in this shell session from 0 (a restart does not reset it):
            # print('Hello') #0, the two in "Meet IDLE" #1-#2, print('hello     WORLD') #3, so this one is #4
            for line in ("Traceback (most recent call last):\n", '  File "<pyshell#4>", line 1, in <module>\n',
                         "    Print('Hello')\n", "NameError: name 'Print' is not defined. Did you mean: 'print'?\n"):
                big.write(self, line, "err", run_time=0.35)
            self.wait(7.0)      # outline the hint as the narration reaches "on the last line"
            self.play(Circumscribe(big.content[-1], color=ACCENT, buff=0.06), run_time=1.5)
        with self.voice(N["ex3c"]):
            checks = VGroup(*[caption(t, 26, ACCENT) for t in ("spelling", "capitals", "brackets", "quotes")])
            checks.arrange(RIGHT, buff=0.8).next_to(big, DOWN, buff=0.35)
            self.play(LaggedStart(*[FadeIn(c, shift=UP * 0.2) for c in checks], lag_ratio=0.5), run_time=2)
        self.wait(0.8)
        self.play(FadeOut(VGroup(big, big.content, checks)))

    # ------------------------------------------------------------------ comments
    def comments(self):
        note = VGroup(caption("A note in your code", 44, INK),
                      caption("for you, or for whoever marks your work", 28, MUTED)).arrange(DOWN, buff=0.3)
        with self.voice(N["com1"]):
            self.play(FadeIn(note, shift=UP * 0.2))
        self.play(FadeOut(note), run_time=0.5)
        ed = IdleEditor(COMMENTS, "L8-2029-11-001.py", width=8.5, font_size=26, menu=True).move_to(UP * 0.3)
        with self.voice(N["com2"]):
            self.play(FadeIn(ed))
            hashes = VGroup(*[ed.span(n, 0, 1) for n in (1, 2, 3, 5)])
            self.play(Create(hashes))
            self.wait(1)
            self.play(FadeOut(hashes))
        with self.voice(N["com3"]):
            header = SurroundingRectangle(VGroup(ed.code[0], ed.code[2]), color=ACCENT, buff=0.1)
            hl = caption("name and ID: at the top of every file", 26, ACCENT).next_to(ed, DOWN, buff=0.35)
            self.play(Create(header), FadeIn(hl))
            self.wait(1.5)
            task = SurroundingRectangle(ed.code[4], color=ACCENT, buff=0.1)
            tl = caption("a heading before each task", 26, ACCENT).next_to(ed, DOWN, buff=0.35)
            self.play(ReplacementTransform(header, task), FadeOut(hl), FadeIn(tl))
            self.wait(1)
            self.play(FadeOut(task), FadeOut(tl))
        self.play(ed.animate.scale(0.75).to_edge(LEFT, buff=0.35).shift(UP * 0.4))
        sh = IdleShell(width=6.3, rows=7, font_size=17, menu=True).to_edge(RIGHT, buff=0.35).shift(UP * 0.4)
        self.play(FadeIn(sh))
        wt = Walkthrough(self, ed, None, sh)
        steps = trace(COMMENTS)
        with self.voice(N["com4"]):
            sh.restart(self, "L8-2029-11-001.py")
        wt.step(steps[0], say=N["com5"])
        wt.step(steps[1], say=N["com6"])
        self.play(ed.clear_pointer())
        sh.prompt(self)
        self.wait(0.6)
        self.play(FadeOut(VGroup(ed, sh, sh.content)))

    # ------------------------------------------------------------------ triple quotes
    def triple_quotes(self):
        ed = IdleEditor(TASKS, "L8-2029-11-001.py", width=7.0, font_size=21, menu=True, min_lines=11)
        ed.to_edge(LEFT, buff=0.35).shift(UP * 0.2)
        sh = IdleShell(width=6.3, rows=8, font_size=17, menu=True).to_edge(RIGHT, buff=0.35).shift(UP * 0.4)
        with self.voice(N["tq1"]):
            self.play(FadeIn(ed))
            t1 = SurroundingRectangle(VGroup(ed.code[3], ed.code[5]), color=MUTED, buff=0.08)
            t2 = SurroundingRectangle(VGroup(ed.code[7], ed.code[8]), color=ACCENT, buff=0.08)
            self.play(Create(t1))
            self.play(Create(t2))
        with self.voice(N["tq2"]):
            self.play(FadeIn(sh))
            sh.restart(self, "L8-2029-11-001.py")
            for st in trace(TASKS):
                for kind, text in st.output:
                    sh.write(self, text, kind, run_time=0.4)
            self.play(Circumscribe(VGroup(sh.content[-3], sh.content[-2]), color=RED, buff=0.06))
        self.play(FadeOut(VGroup(t1, t2)))

        ed2 = IdleEditor(TASKS_OFF, "L8-2029-11-001.py", width=7.0, font_size=21, menu=True, min_lines=11)
        ed2.move_to(ed, aligned_edge=UL)
        with self.voice(N["tq3"]):
            # the lines shift down, so a cross-fade of the whole editor would smear old and new text
            # together: fade the old code out, swap in the identical window, fade the new code in
            # (fade by opacity, not FadeOut: FadeOut of a submobject splits `ed` into loose parts in the scene,
            # so remove(ed) then left ed's empty window behind ed2, and it stayed on screen until the end)
            self.play(ed.code.animate.set_opacity(0), run_time=0.5)
            ed2.code.set_opacity(0)
            self.remove(ed)
            self.add(ed2)
            self.play(ed2.code.animate.set_opacity(1), run_time=0.7)
            quotes = VGroup(ed2.span(5, 0, 3), ed2.span(8, 0, 3))
            self.play(Create(quotes))
        with self.voice(N["tq4"]):
            block = SurroundingRectangle(VGroup(*ed2.code[4:8]), color=TYPE_COL["str"], buff=0.08)
            self.play(FadeOut(quotes), Create(block))
            self.wait(1)
        self.play(FadeOut(block), sh.reset())
        wt = Walkthrough(self, ed2, None, sh)
        steps = trace(TASKS_OFF)
        with self.voice(N["tq5"]):
            sh.restart(self, "L8-2029-11-001.py")
            wt.step(steps[0], pause=0.5)
        wt.step(steps[1], say=N["tq6"])
        self.play(ed2.clear_pointer())
        sh.prompt(self)
        with self.voice(N["tq7"]):
            dels = VGroup(ed2.span(5, 0, 3, color=RED), ed2.span(8, 0, 3, color=RED))
            self.play(Create(dels))
            self.wait(2.2)
            submit = caption("Before you submit: remove every ''' so all tasks run", 24, ACCENT)
            submit.next_to(ed2, DOWN, buff=0.25).to_edge(LEFT, buff=0.35)
            self.play(FadeIn(submit))
        self.play(FadeOut(VGroup(dels, submit)))
        ed3 = IdleEditor(TASKS_BROKEN, "L8-2029-11-001.py", width=7.0, font_size=21, menu=True, min_lines=11)
        # place it like ed (not aligned to ed2: ed2's bounding box now includes its moved pointer arrow,
        # which pushed ed3 to the very left edge of the frame)
        ed3.to_edge(LEFT, buff=0.35).shift(UP * 0.2)
        with self.voice(N["tq8"]):
            self.wait(4)
            self.play(FadeTransform(ed2, ed3), run_time=1.2)
            missing = caption("closing ''' missing", 24, RED).next_to(ed3, DOWN, buff=0.25)
            self.play(FadeIn(missing))
            green = SurroundingRectangle(VGroup(*[ed3.code[i] for i in range(4, 11) if ed3.lines_src[i].strip()]), color=RED, buff=0.08)
            self.play(Create(green))
        self.wait(0.8)
        self.play(FadeOut(VGroup(ed3, sh, sh.content, missing, green)))

    # ------------------------------------------------------------------ predict the output
    def predict(self):
        head = caption("Predict the output", 40, ACCENT).to_edge(UP, buff=0.45)
        ed = IdleEditor(PREDICT, "predict.py", width=7.4, font_size=26, menu=True).move_to(UP * 0.1)
        with self.voice(N["pr1"]):
            self.play(FadeIn(head))
            self.play(FadeIn(ed))
        pause = VGroup(Rectangle(width=0.18, height=0.6, fill_color=ACCENT, fill_opacity=1, stroke_width=0),
                       Rectangle(width=0.18, height=0.6, fill_color=ACCENT, fill_opacity=1, stroke_width=0)
                       ).arrange(RIGHT, buff=0.15)
        ptxt = caption("Pause the video now", 30, ACCENT)
        pbar = VGroup(pause, ptxt).arrange(RIGHT, buff=0.3).next_to(ed, DOWN, buff=0.4)
        with self.voice(N["pr2"]):
            self.play(FadeIn(pbar))
        self.wait(3)
        self.play(FadeOut(pbar))
        self.play(ed.animate.scale(0.8).to_edge(LEFT, buff=0.4))
        sh = IdleShell(width=6.0, rows=5, font_size=19, menu=True).to_edge(RIGHT, buff=0.4)
        self.play(FadeIn(sh))
        sh.restart(self, "predict.py")
        wt = Walkthrough(self, ed, None, sh)
        steps = trace(PREDICT)        # lines 2, 3 (the text block), 7
        wt.step(steps[0], say=N["pr3"])
        wt.step(steps[1], say=N["pr4"])
        with self.voice(N["pr5"]):
            skip = ed.flash_line(6, color=MUTED)
            self.add(skip)
            self.wait(2.5)
            self.remove(skip)
            wt.step(steps[2], pause=0.3)
            self.play(ed.clear_pointer())
            self.play(Circumscribe(VGroup(sh.content[-2], sh.content[-1]), color=ACCENT, buff=0.08))
        self.wait(0.6)
        self.play(FadeOut(VGroup(head, ed, sh, sh.content)))

    # ------------------------------------------------------------------ recap
    def recap(self):
        head = caption("Recap", 40, ACCENT).to_edge(UP, buff=0.55)
        rows = [
            VGroup(caption("A program runs top to bottom, exactly as written", 28)),
            VGroup(caption("Shell: try one instruction   ·   Editor: write, save (Ctrl+S), run (F5)", 28)),
            VGroup(code_chip("print('text')", 26), caption("shows text on the screen", 28)),
            VGroup(code_chip("# comment", 26), caption("Python ignores it", 28)),
            VGroup(code_chip("'''", 26), caption("before and after a block switches it off", 28)),
            VGroup(caption("Before you submit: switch every task back on", 28, ACCENT)),
        ]
        for r in rows:
            r.arrange(RIGHT, buff=0.3)
        rows = VGroup(*rows).arrange(DOWN, buff=0.36, aligned_edge=LEFT).next_to(head, DOWN, buff=0.6)
        self.play(FadeIn(head))
        for key, idx in (("rc1", [0]), ("rc2", [1]), ("rc3", [2]), ("rc4", [3, 4, 5])):
            with self.voice(N[key]):
                for i in idx:
                    self.play(FadeIn(rows[i], shift=RIGHT * 0.3), run_time=0.7)
        nxt = caption("Next:  Variables & the dry run", 30, MUTED).to_edge(DOWN, buff=0.6)
        with self.voice(N["rc5"]):
            self.play(FadeIn(nxt))
        self.wait(1.5)
        self.play(FadeOut(VGroup(head, rows, nxt)))


if __name__ == "__main__":   # print the narration as a readable script
    for k, v in N.items():
        print(f"[{k}] {v}\n")
