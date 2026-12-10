"""Unit 1 · L1a — Lab 8 guide: Tasks 1 and 2 (Section 1).  Builds on: all of Unit 1 and L1.0.

The six-step routine (step tracker from L1.0) on Lab 8 Task 1 (name and ID) and Task 2 (three numbers),
with the lab sheet's setup rules, a dry run for each task, and a bug hunt for each task
(missing spaces in concatenation; the 532 bug from forgetting int()).
Where the sheet is ambiguous (Task 2's prompt style; the space in 'The sum of the numbers is : '), the video shows
both options and what each prints, then says to ask the TA or instructor; it builds option A for both.

Render:  ..\\.venv\\Scripts\\manim -qh u1_La_lab8.py Lab8Guide
"""
import sys
from contextlib import contextmanager
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent.parent))
from engine.idle import *          # noqa: E402,F403
from engine.tracer import trace    # noqa: E402
from engine.l1_helpers import (step_tracker, editor, rewrite_editor, quick_run, view_steps, CompactMemory,  # noqa: E402
                               TOP_SAFE, fade_out_all)

N = dict(
    # ---- intro
    intro="This is the guide for Lab eight, tasks one and two. Try the tasks yourself first. "
          "Then watch this to check your work, or if you get stuck.",
    intro2="We'll set up the lab file the way the lab sheet asks. Then we'll solve each task with the six-step routine "
           "from the last video, and finish each task with a bug hunt.",
    # ---- setup
    su1="First, the file. The lab sheet asks for one Python file for the whole lab, saved in your DISC112 Labs folder.",
    su2="Name it L eight, a dash, then your roll number. With the roll number from the lab sheet's example, "
        "that's L eight, dash, twenty twenty nine, dash, eleven, dash, zero zero one, dot p y.",
    su3="At the top go your name and ID, as comments. Then a heading comment before each task, like hash Task 1.",
    su4="All the tasks go in this one file. When you finish a task, you switch it off with three single quotes, "
        "so it doesn't run while you work on the next one. We'll do that after Task 1.",
    su5="Two rules on the lab sheet cost marks if you miss them. First, use proper prompts and messages, "
        "and give your variables sensible names.",
    su6="Second, write your code the way it was taught in class. Output is built with plus and str. "
        "The sheet shows two other ways of printing. You haven't learned them, and you don't need them: "
        "they only get one third of the marks, even if the output looks right.",
    su7="And for every task, we'll follow the six steps.",
    # ---- task 1: understand
    t1a="Task one. Step one: understand. Here's what the task asks, in short.",
    t1b="Ask the user for their name, and their LUMS ID. Use print to ask each question. "
        "Then use input to get the answer, and store it in a variable with a sensible name.",
    t1c="Then join the two into one message, and display it: Your name is X, and your ID is Y.",
    t1d="There's no sample run for this task, so this sentence is our exact wording. "
        "X is replaced by the name, and Y by the ID. Notice the spaces: one before the name, one after it, "
        "and one before the ID.",
    t1e="What goes in? Two pieces of text: a name, and an ID. What comes out? One line. "
        "Let's draw it as a picture.",
    t1f="The user types a name, Ali Khan, and then an ID. The program puts both into the sentence.",
    t1g="Step two: break it down. Three pieces. Ask for the name, and store it. Ask for the ID, and store it. "
        "Then join them into the message, and show it.",
    t1h="Step three: spot the patterns. This is Input, process, output again. "
        "Here, the process isn't a calculation. It's joining text with plus.",
    t1i="Video one point seven showed two ways to ask. You can put the question inside input's brackets. "
        "Or you can print the question first, and then call input, with empty brackets. "
        "Both work. This lab sheet asks for the second way, and the marks are for print, then input, "
        "so do it the sheet's way.",
    t1k="And keep the ID as text. No int here. You never do maths with an ID, and it has dashes in it. "
        "int of this ID stops with a ValueError.",
    t1l="Step four: plan. The header is on lines one to four, just above. Under the Task 1 heading, "
        "write one comment for each piece.",
    t1m="Step five: build. Piece one: print the question, then input into a box called student name. "
        "Not just name: student name says exactly what it holds. "
        "The sheet doesn't give the words for the question, so any clear question is fine. "
        "We'll use Enter your name, colon. If you're unsure, ask your TA.",
    t1n="Run it. print shows the question, and moves to a new line. input, with nothing in its brackets, "
        "shows nothing. It just waits, and the user types on the line below the question.",
    t1o="Piece two has the same shape: print the question, then input into student id.",
    t1p="Run it. Two questions, two answers.",
    t1q="Piece three: the message. Text, plus student name, plus more text, plus student id. "
        "Look at the spaces inside the quotes: one after is, one before and, and one after the second is.",
    t1r="Run it. Your name is Ali Khan and your ID is twenty twenty nine, dash, eleven, dash, zero zero one.",
    # ---- task 1: check
    t1s="Step six: check. Let's dry run it, line by line, with Ali Khan and his ID.",
    w11="Line seven prints the question: Enter your name, colon.",
    w12="Line eight: input waits. The user types Ali Khan, and it's stored in student name, as a string.",
    w13="Line ten prints the second question.",
    w14="Line eleven: the user types the ID, and it goes into student id. Also a string, which is just what we want.",
    w15="Line thirteen joins four pieces of text, and prints the result.",
    t1t="Now compare it with the sheet's sentence. X became Ali Khan, Y became the ID, "
        "and every space is where it should be. Task one is done.",
    # ---- task 1: bug hunt
    bg1="Bug hunt. Here's a version with a small difference on line thirteen. Can you spot it before we run it?",
    bg2="Here's the output. No error message, just a wrong answer. The name is glued straight onto the word is, "
        "and the word and is glued onto Khan.",
    bg3="Compare the strings in the code. Plus joins exactly what you give it. It never adds a space for you. "
        "There's no space at the end of Your name is, so the name sticks straight onto it.",
    bg4="The fix: put the spaces inside the quotes. One after is, and one on each side of the second piece of text.",
    bg5="Run it again, and the message matches the sheet.",
    # ---- switching task 1 off
    off1="Task one is finished, so let's switch it off for now. "
         "Three single quotes on a line above the Task 1 heading, and three more after its last line.",
    off2="Everything in between turns green. It's now just a block of text, so none of it runs. "
         "Below it, we add the heading for Task 2.",
    off3="Run it now, and nothing from Task 1 appears. Before you submit, you'll take these quotes out again, "
         "so every task runs.",
    # ---- task 2: understand
    t2a="Task two. Step one: understand. Take three numbers from the user, and print their total.",
    t2b="The sheet is specific. Make three variables, named sensibly, and start each one at zero. That's three marks.",
    t2c="Ask for each number with input, and a clear prompt, like Enter first number, colon, space. Three more marks.",
    t2d="The sheet reminds you that input gives back a string. So turn each one into a whole number with int, "
        "before adding.",
    t2e="Print the sum with a message, like The sum of the numbers is. "
        "And at the end, print the three numbers in one message, joined with spaces.",
    op1="Two details on this sheet can be read in more than one way. Let's see the options, "
        "and what each one really does.",
    op2="First, how to ask. Task one said: print, then input. Task two only says input, with a prompt. "
        "Option A puts the prompt inside input's brackets, so the user types on the same line, after the space. "
        "Option B prints the question first, then calls input with empty brackets, like task one. "
        "The user types on the next line. Both store the same number.",
    op3="Second, the sum message. The sheet's example has a space before the colon. "
        "Option A copies it exactly, space and all. Option B writes it the usual way, with no space before the colon. "
        "The sum is the same. Only that one space is different.",
    op4="The sheet doesn't say which one it wants. So ask your TA or instructor in the lab. "
        "In this video, we use option A for both. If you're told otherwise, it's a small change.",
    t2f="What goes in? Three whole numbers, typed by the user. What comes out? Two messages. "
        "Let's work out an example by hand, with five, three and two.",
    t2g="Five plus three plus two is ten. That's the sum.",
    t2h="And the three numbers in one message, with a space between each one: five, three, two.",
    t2i="Now, about starting each box at zero. Python doesn't need it here. The input lines would create the boxes "
        "anyway, and they replace the zeros straight away. You'll see that happen in the dry run.",
    t2j="So why does the sheet ask for it? Because it's the lab's rule, and it's worth three marks, so do it. "
        "It's also a good habit: in unit three, a running total really does have to start at zero.",
    t2k="Step two: break it down. Four pieces. Three boxes, starting at zero. Ask for each number, as an int. "
        "Add them up, and show the sum. Then show the three numbers, with spaces.",
    t2l="Step three: spot the patterns. Input, process, output, once more. This time, the process is adding.",
    t2m="Step four: plan. We're now below Task 1, which is switched off, so the lines start at seventeen. "
        "Under the Task 2 heading, one comment for each piece.",
    # ---- task 2: build
    t2n="Step five: build. Piece one: three boxes, each starting at zero. Running this would show nothing, "
        "so let's add the next piece first.",
    t2o="Piece two: each box gets int of input, with its own prompt. That's option A from earlier. "
        "Notice the space after each colon, so the typed number doesn't touch it.",
    t2p="Run it. Three prompts. We type five, three and two.",
    t2q="Piece three: total gets the three numbers added together. Then print the message, plus str of total. "
        "total holds an int, so it needs str before it can be joined onto text.",
    t2r="If you forget str, Python stops with a TypeError. Plus can only join a string to a string, "
        "as you saw in video one point nine.",
    t2s="Run it. The sum of the numbers is ten. That matches our hand-worked answer.",
    t2t="Piece four: the three numbers in one message. The sheet doesn't give the words for this message, "
        "so any clear message is fine. We chose You entered, colon. If you're unsure, ask your TA. "
        "Each number goes through str, and between them we join a space: quote, space, quote.",
    t2u="It's a long line, but it's the same idea, repeated. Run it. You entered: five, three, two.",
    # ---- task 2: check
    t2v="Step six: check. A dry run, with five, three and two.",
    w21="Line nineteen: first number gets zero.",
    w22="Line twenty: second number gets zero.",
    w23="Line twenty one: third number gets zero. Three boxes, all holding the int zero.",
    w24="Line twenty three: input shows the prompt, and the user types five. input gives the string five. "
        "int turns it into the whole number five, and it replaces the zero in first number.",
    w25="Line twenty four: three replaces the zero in second number.",
    w26="Line twenty five: and two goes into third number. The zeros are gone, as promised.",
    w27="Line twenty seven: five plus three plus two. All three are ints, so plus adds them. total gets ten.",
    w28="Line twenty eight: str turns ten into text, and it's joined onto the message.",
    w29="Line thirty: each number becomes text, with a space joined between them. You entered: five, three, two.",
    t2w="Both messages match our hand-worked answers. Task two works.",
    # ---- task 2: bug hunt
    bh1="Bug hunt. Here's a version many students write first. Look at lines twenty three to twenty five.",
    bh2="We type five, three and two. And the sum is, five three two. No error. Just a wrong answer.",
    bh3="We know it should be ten. So let's dry run it, and watch the Memory panel. Lines nineteen to twenty one "
        "store the zeros, as before.",
    bh4="Line twenty three: the user types five. There's no int, so the box gets the string five. "
        "Look at the type tag. The zero was an int, and now it's a str.",
    bh5="Line twenty four: the string three.",
    bh6="Line twenty five: the string two.",
    bh7="Line twenty seven. For strings, plus doesn't add. It joins. Five, three and two, joined together, "
        "make the string five three two.",
    bh8="Line twenty eight prints it.",
    bh9="And line thirty still looks right, because str of a string is the same string. "
        "That's why this bug is easy to miss: only the sum is wrong.",
    bh10="The fix: wrap each input in int, as the sheet reminds you.",
    bh11="Run it again: ten.",
    # ---- wrap-up
    wr1="That's tasks one and two. Before you submit, check this list.",
    wr2="The file is named L eight, dash, your roll number, and saved in your DISC112 Labs folder. "
        "Your name and ID are at the top, with a heading for each task.",
    wr3="Every task is switched back on: delete all the three-quote lines, then run the whole file once to check. "
        "Prompts and messages make sense, "
        "and variable names say what they hold.",
    wr4="Output is built the class way, with plus and str. No other print styles, and no commas in print.",
    wr5="Then submit your dot p y file on LMS, in the folder for this lab.",
    wr6="Tasks three, four and five need decisions: if, elif and else. That's unit two. "
        "Once you've watched it, come back for the guide to those tasks.",
    rc1="Let's recap. Task one: print to ask, input to store, and plus to join, with the spaces inside the quotes.",
    rc2="Task two: boxes start at zero because the lab asks, int turns typed text into numbers, "
        "and str turns numbers back into text for the message.",
    rc3="And when the answer is wrong with no error, work it out by hand, then dry run and watch the types.",
    rc3b="When the lab sheet can be read in more than one way, know the options, "
         "then ask your TA or instructor which one they expect.",
    rc4="Next up: unit two, where your programs start making decisions.",
)

CAP = dict(
    su1="First, the file. The lab sheet asks for one Python file for the whole lab, saved in your DISC112 Labs folder.",
    su2="Name it L8, a dash, then your roll number. With the roll number from the lab sheet's example, "
        "that's L8-2029-11-001.py.",
    t1r="Run it. Your name is Ali Khan and your ID is 2029-11-001.",
    t1m="Step five: build. Piece one: print the question, then input into a box called student name. "
        "Not just name: student name says exactly what it holds. "
        "The sheet doesn't give the words for the question, so any clear question is fine. "
        "We'll use 'Enter your name:'. If you're unsure, ask your TA.",
    t2t="Piece four: the three numbers in one message. The sheet doesn't give the words for this message, "
        "so any clear message is fine. We chose 'You entered: '. If you're unsure, ask your TA. "
        "Each number goes through str, and between them we join a space: quote, space, quote.",
    wr2="The file is named L8-<your roll number>, and saved in your DISC112 Labs folder. "
        "Your name and ID are at the top, with a heading for each task.",
    wr5="Then submit your .py file on LMS, in the folder for this lab.",
)

FILE = "L8-2029-11-001.py"
HEADER = "# Name: Ali Khan\n# ID: 2029-11-001\n# Lab 8\n\n"
T1_PLAN = """# Task 1
# 1. Ask for the name and store it
# 2. Ask for the ID and store it
# 3. Join them into one message and show it
"""
T1_B1 = """# Task 1
# 1. Ask for the name and store it
print('Enter your name:')
student_name = input()
# 2. Ask for the ID and store it
# 3. Join them into one message and show it
"""
T1_B2 = """# Task 1
# 1. Ask for the name and store it
print('Enter your name:')
student_name = input()
# 2. Ask for the ID and store it
print('Enter your LUMS ID:')
student_id = input()
# 3. Join them into one message and show it
"""
T1 = T1_B2 + "print('Your name is ' + student_name + ' and your ID is ' + student_id)\n"
T1_BUG_LINE = "print('Your name is' + student_name + 'and your ID is' + student_id)"
T1_BUG = T1_B2 + T1_BUG_LINE + "\n"
T1_INPUTS = ["Ali Khan", "2029-11-001"]

T1_OFF = HEADER + "'''\n" + T1 + "'''\n\n# Task 2\n"
PREFIX2 = HEADER + "'''\n" + T1 + "'''\n\n"          # Task 2 starts on line 17
T2_FIRST = 17
T2_PLAN = """# Task 2
# 1. Three boxes for the numbers, starting at 0
# 2. Ask for each number and turn it into an int
# 3. Add them up and show the sum
# 4. Show the three numbers, joined with spaces
"""
T2_B1 = """# Task 2
# 1. Three boxes for the numbers, starting at 0
first_number = 0
second_number = 0
third_number = 0
# 2. Ask for each number and turn it into an int
# 3. Add them up and show the sum
# 4. Show the three numbers, joined with spaces
"""
T2_B2 = """# Task 2
# 1. Three boxes for the numbers, starting at 0
first_number = 0
second_number = 0
third_number = 0
# 2. Ask for each number and turn it into an int
first_number = int(input('Enter first number: '))
second_number = int(input('Enter second number: '))
third_number = int(input('Enter third number: '))
# 3. Add them up and show the sum
# 4. Show the three numbers, joined with spaces
"""
T2_B3 = T2_B2.replace("# 3. Add them up and show the sum\n", """# 3. Add them up and show the sum
total = first_number + second_number + third_number
print('The sum of the numbers is : ' + str(total))
""")
T2 = T2_B3 + "print('You entered: ' + str(first_number) + ' ' + str(second_number) + ' ' + str(third_number))\n"
T2_BUG = (T2.replace("int(input('Enter first number: '))", "input('Enter first number: ')")
          .replace("int(input('Enter second number: '))", "input('Enter second number: ')")
          .replace("int(input('Enter third number: '))", "input('Enter third number: ')"))
T2_INPUTS = ["5", "3", "2"]

PAPER = "#fbf6e6"
PAPER_EDGE = "#c9bf9f"
PAPER_INK = "#3a3020"


def paper(width, height):
    return RoundedRectangle(corner_radius=0.12, width=width, height=height, fill_color=PAPER, fill_opacity=1,
                            stroke_color=PAPER_EDGE, stroke_width=2)


def ink(text, fs=24, color=PAPER_INK, weight=NORMAL, mono=False):
    return Text(text, font=MONO if mono else UI, font_size=fs, color=color, weight=weight, disable_ligatures=True)


def glyphs_of(tm, s, sub):
    """The glyphs of `sub` inside Text `tm` built from string s (Text has no glyphs for spaces)."""
    a = len(s[:s.index(sub)].replace(" ", ""))
    return tm[a:a + len(sub.replace(" ", ""))]


def snip_cols(snip, line, c0, c1, color=ACCENT):
    """Outline columns [c0, c1) of one line of a shell_snip."""
    bg, txt = snip
    fs = 18
    cw = char_width(fs)
    x0 = bg.get_left()[0] + 0.2 + c0 * cw
    w = (c1 - c0) * cw
    return RoundedRectangle(corner_radius=0.04, width=w + 0.06, height=fs * 0.0185 * 0.95, stroke_color=color,
                            stroke_width=3).move_to([x0 + w / 2, txt[line].get_y(), 0]).set_z_index(5)


def task_sheet(title, lines, width=12.8):
    head = ink(title, 28, weight=BOLD)
    body = VGroup(*[ink(t, 23) for t in lines]).arrange(DOWN, buff=0.16, aligned_edge=LEFT)
    g = VGroup(head, body).arrange(DOWN, buff=0.25, aligned_edge=LEFT)
    if g.width > width - 0.6:
        g.scale_to_fit_width(width - 0.6)
    p = paper(width, g.height + 0.5)
    g.move_to(p)
    return VGroup(p, head, body)


def number_card(v, col=None):
    sq = RoundedRectangle(corner_radius=0.12, width=0.9, height=1.1, fill_color=PANEL, fill_opacity=1,
                          stroke_color=col or TYPE_COL["int"], stroke_width=3)
    t = Text(str(v), font=MONO, font_size=48, color=col or TYPE_COL["int"]).move_to(sq)
    return VGroup(sq, t)


def fit_card(card, width=6.6):
    """Shrink a pattern card's title if it is wider than the card."""
    room = width - 0.8
    if card.name.width > room:
        left = card.name.get_left()
        card.name.scale_to_fit_width(room).move_to(left, aligned_edge=LEFT)
    return card


def space_cols(line):
    """Columns of the three spaces that matter in the Task 1 message line (after 'is', both sides of 'and ... is')."""
    a = line.index("is '") + 2
    b = line.index("' and") + 1
    c = line.index("is '", a) + 2
    return a, b, c


def space_mark(width=0.22, color=ACCENT):
    return VMobject(stroke_color=color, stroke_width=4).set_points_as_corners(
        [[-width / 2, 0.08, 0], [-width / 2, 0, 0], [width / 2, 0, 0], [width / 2, 0.08, 0]])


def shell_snip(lines, fs=20):
    """A small white IDLE-shell-look strip. lines: [[(text, 'out'|'in'), ...], ...] (out = blue, typed = black)."""
    cw = char_width(fs)
    lh = fs * 0.0185
    n = max(sum(len(t) for t, _ in ln) for ln in lines)
    w = n * cw + 0.4
    h = len(lines) * lh + 0.3
    bg = RoundedRectangle(corner_radius=0.08, width=w, height=h, fill_color=WHITE, fill_opacity=1, stroke_width=0)
    txt = VGroup()
    for i, ln in enumerate(lines):
        anchor = np.array([-w / 2 + 0.2 - cw / 2, h / 2 - 0.15 - lh / 2 - i * lh, 0])
        segs = [(t, IDLE["stdout"] if k == "out" else IDLE["stdin"]) for t, k in ln]
        txt.add(mono_markup(segs, fs, anchor))
    return VGroup(bg, txt)


def unsure_note(lines, width=5.2, fs=22):
    g = VGroup(*[caption(t, fs, MUTED) for t in lines]).arrange(DOWN, buff=0.12, aligned_edge=LEFT)
    if g.width > width:
        g.scale_to_fit_width(width)
    return g


class Lab8Guide(NarratedScene):
    def construct(self):
        self.tracker = None
        for title, part in [("Intro", self.intro), ("Setting up your lab file", self.setup_file),
                            ("Task 1: Understand the task", self.t1_understand),
                            ("Task 1: Break it down, patterns, plan", self.t1_plan),
                            ("Task 1: Build", self.t1_build), ("Task 1: Check", self.t1_check),
                            ("Task 1: Bug hunt (missing spaces)", self.t1_bug),
                            ("Switching Task 1 off with '''", self.switch_off),
                            ("Task 2: Understand the task", self.t2_understand),
                            ("Task 2: Break it down, patterns, plan", self.t2_plan),
                            ("Task 2: Build", self.t2_build), ("Task 2: Check", self.t2_check),
                            ("Task 2: Bug hunt (the 532 bug)", self.t2_bug),
                            ("Wrap-up and submitting", self.wrap_up), ("Recap", self.recap)]:
            self.chapter(title)
            part()

    def clear(self, *mobs):
        self.play(FadeOut(VGroup(*mobs)))

    @contextmanager
    def beat(self, key):
        """A narration beat (N[key]) whose animations can be cued to phrases with self.at(...)."""
        text = N[key]
        with self.voice(text, caption=CAP.get(key)) as dur:
            self._beat = (self.renderer.time, dur, text)
            yield dur

    def at(self, phrase):
        """Wait until roughly when `phrase` is spoken in the current beat (by its position in the text)."""
        t0, dur, text = self._beat
        target = t0 + dur * text.index(phrase) / len(text)
        left = target - self.renderer.time
        if left > 0.05:
            self.wait(left)

    # ---- layouts: a wide editor across the top (the lab's lines are long), memory and shell below
    def layout1(self, code, mem=True):
        ed = editor(code, FILE, width=13.3, font_size=20, min_lines=9, first_line=5)
        ed.move_to([0, 0, 0]).align_to([0, TOP_SAFE, 0], UP)
        y_top = ed.frame.get_bottom()[1] - 0.15
        m = MemoryPanel(width=5.4, height=1.95, font_size=18, label_w=2.05, box_w=2.4)
        m.move_to([0, 0, 0]).to_edge(LEFT, buff=0.35).align_to([0, y_top, 0], UP)
        sh = IdleShell(width=7.85, rows=6, font_size=16, menu=True)
        sh.to_edge(RIGHT, buff=0.35).align_to([0, y_top, 0], UP)
        return ed, m, sh

    def layout2(self, code):
        ed = editor(code, FILE, width=13.3, font_size=15, min_lines=14, first_line=T2_FIRST)
        ed.move_to([0, 0, 0]).align_to([0, TOP_SAFE, 0], UP)
        y_top = ed.frame.get_bottom()[1] - 0.13
        m = CompactMemory(width=5.2, height=2.25, font_size=17, label_w=2.05, box_w=1.5, row_h=0.43, box_h=0.36,
                          top=0.6)
        m.to_edge(LEFT, buff=0.35).align_to([0, y_top, 0], UP)
        sh = IdleShell(width=7.85, rows=5, font_size=15, menu=False)
        sh.to_edge(RIGHT, buff=0.35).align_to([0, y_top, 0], UP)
        return ed, m, sh

    def pieces(self, texts, width=8.2):
        rows = VGroup()
        for i, t in enumerate(texts, start=1):
            num = Text(str(i), font=UI, font_size=26, color=BG, weight=BOLD)
            dot = Circle(radius=0.25, fill_color=ACCENT, fill_opacity=1, stroke_width=0)
            num.move_to(dot)
            box = RoundedRectangle(corner_radius=0.12, width=width, height=0.72, fill_color=PANEL, fill_opacity=1,
                                   stroke_color=PANEL_EDGE, stroke_width=1.5)
            txt = caption(t, 26, INK)
            VGroup(VGroup(dot, num), txt).arrange(RIGHT, buff=0.3).move_to(box).align_to(box, LEFT).shift(RIGHT * 0.25)
            rows.add(VGroup(box, dot, num, txt))
        return rows.arrange(DOWN, buff=0.22)

    # ------------------------------------------------------------------ intro
    def intro(self):
        card = title_card("UNIT 1 · LAB GUIDE", "Lab 8: Tasks 1 and 2", "Section 1  ·  the six steps on a real lab")
        with self.voice(N["intro"]):
            self.play(FadeIn(card, shift=UP * 0.3), run_time=1.2)
        road = VGroup(caption("1   Set up the lab file", 30, INK),
                      caption("2   Tasks 1 and 2, with the six steps", 30, INK),
                      caption("3   A bug hunt for each task", 30, INK)).arrange(DOWN, buff=0.3, aligned_edge=LEFT)
        road.move_to(DOWN * 1.6)
        with self.beat("intro2"):
            self.play(card.animate.scale(0.8).move_to(UP * 1.7))
            self.at("set up the lab file")
            self.play(FadeIn(road[0], shift=RIGHT * 0.2))
            self.at("solve each task")
            self.play(FadeIn(road[1], shift=RIGHT * 0.2))
            self.at("bug hunt")
            self.play(FadeIn(road[2], shift=RIGHT * 0.2))
        self.play(FadeOut(card), FadeOut(road))

    # ------------------------------------------------------------------ setup
    def setup_file(self):
        head = caption("Setting up your lab file", 40, ACCENT).to_edge(UP, buff=0.45)
        dlg, field, btn = save_dialog()
        dlg.move_to(UP * 0.4)
        with self.beat("su1"):
            self.play(FadeIn(head))
            self.play(FadeIn(dlg))
            box = SurroundingRectangle(dlg[3], color=ACCENT, buff=0.08)
            self.at("saved in")
            self.play(Create(box))
        fname = Text(FILE, font=UI, font_size=18, color="#111111")
        fname.move_to(field).align_to(field, LEFT).shift(RIGHT * 0.12).set_z_index(9)
        parts = VGroup(caption("L8", 30, ACCENT), caption("-", 30, MUTED), caption("2029-11-001", 30, TYPE_COL["str"]),
                       caption(".py", 30, TYPE_COL["int"])).arrange(RIGHT, buff=0.15).next_to(dlg, DOWN, buff=0.45)
        labels = VGroup(caption("lab number", 20, ACCENT).next_to(parts[0], DOWN, buff=0.15).align_to(parts[0], RIGHT),
                        caption("your roll number", 20, TYPE_COL["str"]).next_to(parts[2], DOWN, buff=0.15))
        with self.beat("su2"):
            self.play(FadeOut(box))
            self.play(FadeIn(parts[0]), FadeIn(labels[0]))
            self.at("a dash")
            self.play(FadeIn(parts[1]))
            self.at("your roll number")
            self.play(FadeIn(parts[2]), FadeIn(labels[1]))
            self.at("that's")
            self.play(AddTextLetterByLetter(fname, run_time=1.6))
            self.at("dot p y")
            self.play(FadeIn(parts[3]))
        self.play(FadeOut(VGroup(dlg, fname, parts, labels)))
        ed = editor(HEADER + "# Task 1\n", FILE, width=8.6, font_size=26, min_lines=6).move_to(DOWN * 0.2)
        with self.beat("su3"):
            self.play(FadeIn(ed))
            b1 = SurroundingRectangle(VGroup(ed.code[0], ed.code[2]), color=ACCENT, buff=0.1)
            self.play(Create(b1))
            b2 = SurroundingRectangle(ed.code[4], color=ACCENT, buff=0.1)
            self.at("Then a heading")
            self.play(ReplacementTransform(b1, b2))
        one = VGroup(caption("one file  ·  every task", 26, INK), caption("·  ''' around finished tasks", 26, INK)
                     ).arrange(RIGHT, buff=0.2).next_to(ed, DOWN, buff=0.4)
        with self.beat("su4"):
            self.play(FadeOut(b2))
            self.play(FadeIn(one[0]))
            self.at("switch it off")
            self.play(FadeIn(one[1]))
            self.at("We'll do that")
            self.play(Circumscribe(one[1], color=ACCENT, buff=0.08))
        self.play(FadeOut(VGroup(ed, one)))
        r1 = VGroup(caption("✓", 34, TYPE_COL["str"]), caption("clear prompts and messages", 28, INK)).arrange(RIGHT, buff=0.3)
        r2 = VGroup(caption("✓", 34, TYPE_COL["str"]), caption("variable names that say what they hold", 28, INK)).arrange(RIGHT, buff=0.3)
        rules1 = VGroup(r1, r2).arrange(DOWN, buff=0.3, aligned_edge=LEFT).next_to(head, DOWN, buff=0.6)
        with self.beat("su5"):
            self.at("First, use")
            self.play(FadeIn(r1, shift=RIGHT * 0.2))
            self.at("give your variables")
            self.play(FadeIn(r2, shift=RIGHT * 0.2))
        good = VGroup(caption("✓", 34, TYPE_COL["str"]), code_chip("print('Your name is ' + student_name)", 26),
                      caption("full marks", 24, TYPE_COL["str"])).arrange(RIGHT, buff=0.3)
        bad1 = VGroup(caption("✗", 34, RED), code_chip("print(f'Your name is {student_name}')", 26),
                      caption("1/3 of the marks", 24, RED)).arrange(RIGHT, buff=0.3)
        bad2 = VGroup(caption("✗", 34, RED), code_chip("print('Your name is', student_name)", 26),
                      caption("1/3 of the marks", 24, RED)).arrange(RIGHT, buff=0.3)
        style = VGroup(good, bad1, bad2).arrange(DOWN, buff=0.35, aligned_edge=LEFT).next_to(rules1, DOWN, buff=0.6)
        style.set_x(0)
        with self.beat("su6"):
            self.at("Output is built")
            self.play(FadeIn(good, shift=RIGHT * 0.2))
            self.at("The sheet shows")
            self.play(FadeIn(bad1, shift=RIGHT * 0.2))
            self.at("ways of printing")
            self.play(FadeIn(bad2, shift=RIGHT * 0.2))
            self.at("one third")
            self.play(Circumscribe(VGroup(bad1[2], bad2[2]), color=RED, buff=0.08))
        self.play(FadeOut(VGroup(head, rules1, style)))
        tracker = step_tracker(tucked=True)
        self.tracker = tracker
        with self.voice(N["su7"]):
            self.play(FadeIn(tracker))
            for i in range(1, 7):
                self.play(tracker.step_anim(i), run_time=0.35)
            self.play(tracker.step_anim(0), run_time=0.4)

    # ------------------------------------------------------------------ task 1: understand
    def t1_understand(self):
        tr = self.tracker
        sheet = task_sheet("Task 1: User input and output   [8 marks]", [
            "Ask the user for their name and LUMS ID, then display them with a message.",
            "•  print() to ask for the name; input() to store it in a well-named variable   [1 + 2]",
            "•  the same for the LUMS ID   [1 + 2]",
            "•  join them and display:   Your name is X and your ID is Y   [2]"])
        sheet.move_to([0, TOP_SAFE - 0.15 - sheet.height / 2, 0])
        body = sheet[2]
        with self.voice(N["t1a"]):
            tr.set_step(self, 1)
            self.play(FadeIn(sheet[0]), FadeIn(sheet[1]), FadeIn(body[0]))
        with self.beat("t1b"):
            self.at("Use print")
            self.play(FadeIn(body[1], shift=RIGHT * 0.2))
            self.at("Then use input")
            self.play(FadeIn(body[2], shift=RIGHT * 0.2))
        with self.voice(N["t1c"]):
            self.play(FadeIn(body[3], shift=RIGHT * 0.2))
        # the exact sentence, with its spaces marked
        sent = "Your name is X and your ID is Y"
        fs = 40
        cw = char_width(fs)
        a = np.array([-(len(sent) + 1) * cw / 2, -0.9, 0])   # mono_markup puts column k at a + (k + 1) * cw
        glyphs = mono_markup([(sent[:13], INK), ("X", ACCENT), (sent[14:30], INK), ("Y", ACCENT)], fs, a)
        marks = VGroup(*[space_mark(cw * 0.8).move_to(a + RIGHT * (c + 1) * cw + DOWN * 0.32) for c in (12, 14, 29)])
        with self.beat("t1d"):
            self.play(FadeIn(glyphs, shift=UP * 0.2))
            self.at("X is replaced")
            self.play(Circumscribe(glyphs[10], color=ACCENT, buff=0.06))
            self.at("and Y by")
            self.play(Circumscribe(glyphs[-1], color=ACCENT, buff=0.06))
            for m, ph in zip(marks, ("one before the name", "one after it", "one before the ID")):
                self.at(ph)
                self.play(Create(m), run_time=0.5)
        self.play(FadeOut(VGroup(sheet, glyphs, marks)))

        # the picture: a form with two answers, and the message they make
        form = paper(6.0, 2.2).move_to(UP * 1.4)
        f_title = ink("Registration", 26, weight=BOLD).move_to(form.get_top() + DOWN * 0.38)
        rows = VGroup()
        for lab in ("Name:", "LUMS ID:"):
            l = ink(lab, 24)
            slot = Rectangle(width=3.2, height=0.48, fill_color=WHITE, fill_opacity=1, stroke_color="#7a7a88", stroke_width=1)
            rows.add(VGroup(l, slot).arrange(RIGHT, buff=0.3))
        rows.arrange(DOWN, buff=0.25, aligned_edge=RIGHT).next_to(f_title, DOWN, buff=0.25)
        answers = VGroup(ink("Ali Khan", 24, mono=True, color="#111111").move_to(rows[0][1]),
                         ink("2029-11-001", 24, mono=True, color="#111111").move_to(rows[1][1]))
        msg = Text("Your name is Ali Khan and your ID is 2029-11-001", font=MONO, font_size=30, color=IDLE["stdout"])
        msg_bg = SurroundingRectangle(msg, buff=0.18, fill_color=WHITE, fill_opacity=1, stroke_width=0, corner_radius=0.08)
        out = VGroup(msg_bg, msg).move_to(DOWN * 1.9)
        arrow = Arrow(form.get_bottom(), out.get_top(), color=ACCENT, buff=0.15)
        ins = caption("In: 2 pieces of text", 24, TYPE_COL["str"]).next_to(form, RIGHT, buff=0.4)
        outs = caption("Out: 1 line", 24, TYPE_COL["int"]).next_to(out, DOWN, buff=0.3)
        with self.beat("t1e"):
            self.play(FadeIn(VGroup(form, f_title, rows)))
            self.at("Two pieces")
            self.play(FadeIn(ins))
            self.at("One line")
            self.play(FadeIn(outs))
        with self.beat("t1f"):
            self.play(AddTextLetterByLetter(answers[0], run_time=0.9))
            self.at("and then an ID")
            self.play(AddTextLetterByLetter(answers[1], run_time=1.1))
            self.at("The program")
            self.play(GrowArrow(arrow))
            self.play(FadeIn(out, shift=DOWN * 0.2))
        self.wait(0.5)
        self.play(FadeOut(VGroup(form, f_title, rows, answers, arrow, out, ins, outs)))

    # ------------------------------------------------------------------ task 1: break down, patterns, plan
    def t1_plan(self):
        tr = self.tracker
        rows = self.pieces(["Ask for the name, and store it", "Ask for the LUMS ID, and store it",
                            "Join them into the message, and show it"]).move_to(DOWN * 0.2)
        with self.beat("t1g"):
            tr.set_step(self, 2)
            for r, ph in zip(rows, ("Ask for the name", "Ask for the ID", "Then join")):
                self.at(ph)
                self.play(FadeIn(r, shift=RIGHT * 0.3), run_time=0.7)
        card = pattern_card("Input → process → output", "Get the values, calculate, show the result",
                            "___ = int(input('___'))\n___ = ___ + ___\nprint('___' + str(___))", width=6.6, code_fs=22)
        fit_card(card)
        with self.beat("t1h"):
            tr.set_step(self, 3)
            self.play(rows.animate.scale(0.72).to_edge(LEFT, buff=0.4))
            card.to_edge(RIGHT, buff=0.4).shift(DOWN * 0.2)
            self.at("This is Input")
            self.play(FadeIn(card, shift=LEFT * 0.3))
            proc = caption("process = joining text with +", 24, ACCENT).next_to(card, DOWN, buff=0.3)
            self.at("Here, the process")
            self.play(FadeIn(proc))
            self.at("It's joining")
            self.play(Circumscribe(rows[2], color=ACCENT, buff=0.06))
        self.play(FadeOut(VGroup(card, proc)), rows.animate.scale(1 / 0.72).move_to(UP * 1.2))
        # this lab: print() to ask, then input() with empty brackets
        then = VGroup(code_chip("input('Enter your name: ')", 28), caption("also works (video 1.7)", 22, MUTED)).arrange(DOWN, buff=0.2)
        now = VGroup(VGroup(code_chip("print('Enter your name:')", 28), code_chip("student_name = input()", 28)
                            ).arrange(DOWN, buff=0.15, aligned_edge=LEFT),
                     caption("Lab 8 asks for this", 22, ACCENT)).arrange(DOWN, buff=0.2)
        pair = VGroup(then, now).arrange(RIGHT, buff=1.4).move_to(DOWN * 1.6)
        with self.beat("t1i"):
            self.at("You can put")
            self.play(FadeIn(then))
            self.at("Or you can print")
            self.play(FadeIn(now))
            self.at("This lab sheet")
            self.play(Circumscribe(now, color=ACCENT, buff=0.1))
            self.at("marks are for")
            self.play(Circumscribe(now[0][0], color=ACCENT, buff=0.06))
            self.play(Circumscribe(now[0][1], color=ACCENT, buff=0.06))
        self.play(FadeOut(pair))
        err = VGroup(code_chip("int('2029-11-001')", 28),
                     caption("ValueError: invalid literal for int() with base 10: '2029-11-001'", 24, RED)
                     ).arrange(DOWN, buff=0.25).move_to(DOWN * 1.6)
        keep = caption("keep the ID as text (str)", 26, TYPE_COL["str"]).next_to(err, DOWN, buff=0.3)
        with self.beat("t1k"):
            self.play(FadeIn(keep))
            self.at("it has dashes")
            self.play(FadeIn(err[0]))
            self.at("int of this ID")
            self.play(Circumscribe(err[0], color=ACCENT, buff=0.06))
            self.at("stops with")
            self.play(FadeIn(err[1]))
        self.play(FadeOut(VGroup(rows, err, keep)))
        ed = editor(T1_PLAN, FILE, width=13.3, font_size=20, min_lines=9, first_line=5, hidden=True)
        ed.move_to([0, 0, 0]).align_to([0, TOP_SAFE, 0], UP)
        with self.voice(N["t1l"]):
            tr.set_step(self, 4)
            self.play(FadeIn(ed))
            ed.show_lines(1, 1)
            ed.type_lines(self, 2, 4, cps=18)
        self.ed = ed

    # ------------------------------------------------------------------ task 1: build
    def t1_build(self):
        tr, ed = self.tracker, self.ed
        _, m, sh = self.layout1(T1)
        note = unsure_note(["The sheet gives no wording for the question:", "any clear question is fine.",
                            "Unsure?  Ask your TA."], width=m.width)
        note.move_to(m.get_top() + DOWN * 0.2, aligned_edge=UP).align_to(m, LEFT)
        with self.beat("t1m"):
            tr.set_step(self, 5)
            ed = rewrite_editor(self, ed, T1_B1, cps=18)
            span = ed.span_of(4, "student_name")
            self.at("box called")
            self.play(Create(span))
            self.at("The sheet doesn't")
            self.play(FadeIn(note))
            self.at("We'll use")
            self.play(Circumscribe(ed.code[2], color=ACCENT, buff=0.05))
        with self.beat("t1n"):
            self.play(FadeOut(span), FadeOut(note), FadeIn(sh))
            quick_run(self, sh, HEADER + T1_B1, T1_INPUTS[:1], FILE, run_time=0.6)
            self.at("print shows")
            self.play(Circumscribe(sh.content[-2], color=ACCENT, buff=0.05))
            self.at("input, with nothing")
            self.play(Circumscribe(ed.span_of(4, "input()"), color=ACCENT, buff=0.03))
            self.at("the user types")
            self.play(Circumscribe(sh.content[-1], color=TYPE_COL["str"], buff=0.05))
        with self.voice(N["t1o"]):
            ed = rewrite_editor(self, ed, T1_B2, cps=18)
        with self.voice(N["t1p"]):
            self.play(sh.reset())
            quick_run(self, sh, HEADER + T1_B2, T1_INPUTS, FILE)
        with self.beat("t1q"):
            ed = rewrite_editor(self, ed, T1, cps=20)
            spaces = VGroup(*[ed.span(9, c, c + 1) for c in space_cols(ed.lines_src[8])])
            for s_, ph in zip(spaces, ("one after is", "one before and", "one after the second")):
                self.at(ph)
                self.play(Create(s_), run_time=0.5)
        with self.voice(N["t1r"], caption=CAP["t1r"]):
            self.play(FadeOut(spaces), sh.reset())
            quick_run(self, sh, HEADER + T1, T1_INPUTS, FILE)
            self.play(Circumscribe(sh.content[-1], color=ACCENT, buff=0.05))
        self.play(FadeOut(VGroup(sh, sh.content)))
        self.ed = ed

    # ------------------------------------------------------------------ task 1: check
    def t1_check(self):
        tr, ed = self.tracker, self.ed
        _, mem, sh = self.layout1(T1)
        with self.voice(N["t1s"]):
            tr.set_step(self, 6)
            self.play(FadeIn(mem), FadeIn(sh))
        wt = Walkthrough(self, ed, mem, sh)
        steps = view_steps(trace(HEADER + T1, T1_INPUTS), 5)
        sh.restart(self, FILE)
        for st, key in zip(steps, ("w11", "w12", "w13", "w14", "w15")):
            wt.step(st, say=N[key], pause=0.5)
        out = sh.content[-1]
        cw = sh.cw * sh.k
        # out[0] is the 'Y' in column 0; the spaces that matter are columns 12, 21 and 36
        gaps = VGroup(*[space_mark(cw * 0.8, TYPE_COL["str"]).move_to(
            [out[0].get_x() + c * cw, out.get_bottom()[1] - 0.05, 0]) for c in (12, 21, 36)])
        with self.beat("t1t"):
            self.play(ed.clear_pointer())
            self.play(Circumscribe(out, color=TYPE_COL["str"], buff=0.05))
            self.at("every space")
            self.play(LaggedStart(*[Create(g) for g in gaps], lag_ratio=0.4), run_time=1.2)
        self.play(FadeOut(VGroup(mem, mem.contents(), sh, sh.content, gaps)))
        self.ed = ed

    # ------------------------------------------------------------------ task 1: bug hunt
    def t1_bug(self):
        ed = self.ed
        _, mem, sh = self.layout1(T1)
        with self.voice(N["bg1"]):
            ed.replace_line(self, 9, T1_BUG_LINE)
            self.wait(2.5)
        with self.voice(N["bg2"]):
            self.play(FadeIn(sh))
            quick_run(self, sh, HEADER + T1_BUG, T1_INPUTS, FILE)
            out = sh.content[-1]
            self.play(Circumscribe(out, color=RED, buff=0.05))
        bad = "Your name isAli Khanand your ID is2029-11-001"
        # point at the glued joins in the output (character columns of 'Your name isAli Khanand your ID is2029...')

        cw_out = out.width / len(bad)       # the printed line starts and ends with a glyph ('Y' ... '1')

        def out_span(c0, c1):
            x0 = out.get_left()[0] + c0 * cw_out
            w = (c1 - c0) * cw_out
            r = RoundedRectangle(corner_radius=0.04, width=w + 0.08, height=out.height + 0.12, stroke_color=RED,
                                 stroke_width=3)
            return r.move_to([x0 + w / 2, out.get_y(), 0]).set_z_index(5)

        # the three joins: 'is' + 'Ali', 'Khan' + 'and', 'is' + '2029'
        glue = VGroup(out_span(10, 15), out_span(16, 23), out_span(32, 38))
        with self.beat("bg3"):
            code_marks = VGroup(ed.span_of(9, "'Your name is'", color=RED), ed.span_of(9, "'and your ID is'", color=RED))
            self.play(Create(code_marks))
            self.at("It never adds")
            self.play(Create(glue))
            self.at("There's no space")
            self.play(Circumscribe(code_marks[0], color=RED, buff=0.04), Circumscribe(glue[0], color=RED, buff=0.04))
        with self.voice(N["bg4"]):
            self.play(FadeOut(glue), FadeOut(code_marks))
            ed.replace_line(self, 9, "print('Your name is ' + student_name + ' and your ID is ' + student_id)")
            fixed = VGroup(*[ed.span(9, c, c + 1) for c in space_cols(ed.lines_src[8])])
            self.play(Create(fixed))
        with self.voice(N["bg5"]):
            self.play(sh.reset(), FadeOut(fixed))
            quick_run(self, sh, HEADER + T1, T1_INPUTS, FILE)
            self.play(Circumscribe(sh.content[-1], color=TYPE_COL["str"], buff=0.05))
        fade_out_all(self, sh, sh.content, ed)
        assert len(bad) == 45

    # ------------------------------------------------------------------ switching task 1 off
    def switch_off(self):
        tr = self.tracker
        self.play(tr.step_anim(0))
        full = HEADER + T1
        ed = editor(full, FILE, width=11.4, font_size=18, min_lines=17)
        ed.move_to([0, 0, 0]).align_to([0, TOP_SAFE, 0], UP).to_edge(LEFT, buff=0.35)
        with self.beat("off1"):
            self.play(FadeIn(ed))
            self.at("Three single quotes")
            ed = rewrite_editor(self, ed, T1_OFF.replace("\n\n# Task 2\n", "\n"), cps=10)
            qs = VGroup(ed.span(5, 0, 3), ed.span(15, 0, 3))
            self.play(Create(qs[0]))
            self.at("three more")
            self.play(Create(qs[1]))
        with self.beat("off2"):
            block = SurroundingRectangle(VGroup(*ed.code[4:15]), color=TYPE_COL["str"], buff=0.06)
            self.play(FadeOut(qs), Create(block))
            self.at("Below it")
            self.play(FadeOut(block))
            ed = rewrite_editor(self, ed, T1_OFF, cps=14)
        sh = IdleShell(width=5.7, rows=3, font_size=15, menu=True)
        with self.voice(N["off3"]):
            self.play(ed.animate.scale(0.68).to_edge(LEFT, buff=0.25).align_to([0, TOP_SAFE, 0], UP))
            sh.next_to(ed, RIGHT, buff=0.25).set_y(ed.get_y())
            self.play(FadeIn(sh))
            quick_run(self, sh, T1_OFF, (), FILE)
            sh.prompt(self)
            self.wait(0.6)
        self.play(FadeOut(VGroup(ed, sh, sh.content)))

    # ------------------------------------------------------------------ task 2: understand
    def t2_understand(self):
        tr = self.tracker
        lines = ["Take 3 numbers from the user and print their total.",
                 "•  three well-named variables, each starting at 0   [3]",
                 "•  input() for each number, with a prompt like 'Enter first number: '   [3]",
                 "•  input() gives a string: use int() before adding",
                 "•  add them with +, print the sum with a message, e.g. 'The sum of the numbers is : '   [2]",
                 "•  at the end, print the 3 numbers in one message, joined with spaces   [2]"]
        sheet = task_sheet("Task 2: Data types and variables   [10 marks]", lines)
        sheet.move_to([0, TOP_SAFE - 0.15 - sheet.height / 2, 0])
        body = sheet[2]

        def ring(i, sub):
            return Circumscribe(glyphs_of(body[i], lines[i], sub), color=ACCENT, buff=0.05)

        with self.beat("t2a"):
            tr.set_step(self, 1)
            self.play(FadeIn(sheet[0]), FadeIn(sheet[1]), FadeIn(body[0]))
        with self.beat("t2b"):
            self.play(FadeIn(body[1], shift=RIGHT * 0.2))
            self.at("start each one")
            self.play(ring(1, "each starting at 0"))
            self.at("That's three marks")
            self.play(ring(1, "[3]"))
        with self.beat("t2c"):
            self.play(FadeIn(body[2], shift=RIGHT * 0.2))
            self.at("like Enter")
            self.play(ring(2, "'Enter first number: '"))
            self.at("Three more marks")
            self.play(ring(2, "[3]"))
        with self.beat("t2d"):
            self.play(FadeIn(body[3], shift=RIGHT * 0.2))
            self.at("input gives back")
            self.play(ring(3, "input() gives a string"))
            self.at("with int")
            self.play(ring(3, "use int()"))
        with self.beat("t2e"):
            self.play(FadeIn(body[4], shift=RIGHT * 0.2))
            self.at("like The sum")
            self.play(ring(4, "'The sum of the numbers is : '"))
            self.at("And at the end")
            self.play(FadeIn(body[5], shift=RIGHT * 0.2))
            self.at("joined with spaces")
            self.play(ring(5, "joined with spaces"))
        self.options_note(sheet)
        io = VGroup(caption("In:  3 whole numbers (typed as text)", 28, TYPE_COL["str"]),
                    caption("Out:  the sum message, then the numbers message", 28, TYPE_COL["int"])
                    ).arrange(DOWN, buff=0.3, aligned_edge=LEFT).move_to(UP * 2.4)
        cards = VGroup(number_card(5), caption("+", 44, MUTED), number_card(3), caption("+", 44, MUTED),
                       number_card(2), caption("=", 44, MUTED), number_card(10)).arrange(RIGHT, buff=0.35)
        cards[-1][0].stretch_to_fit_width(1.3)
        cards.arrange(RIGHT, buff=0.35).move_to(UP * 0.4)
        with self.beat("t2f"):
            self.at("Three whole")
            self.play(FadeIn(io[0], shift=RIGHT * 0.2))
            self.at("Two messages")
            self.play(FadeIn(io[1], shift=RIGHT * 0.2))
            self.at("with five")
            self.play(LaggedStart(*[FadeIn(cards[i], shift=UP * 0.2) for i in (0, 2, 4)], lag_ratio=0.4), run_time=1.4)
        with self.beat("t2g"):
            self.play(LaggedStart(*[FadeIn(cards[i]) for i in (1, 3)], lag_ratio=0.5), run_time=0.8)
            self.at("is ten")
            self.play(FadeIn(cards[5:]))
        line = VGroup(number_card(5), number_card(3), number_card(2)).arrange(RIGHT, buff=0.55).move_to(DOWN * 1.7)
        gaps = VGroup(*[space_mark(0.3).move_to((line[i].get_right() + line[i + 1].get_left()) / 2 + DOWN * 0.45)
                        for i in range(2)])
        gl = caption("a space between each", 24, ACCENT).next_to(line, RIGHT, buff=0.6)
        with self.beat("t2h"):
            self.play(FadeIn(line, shift=UP * 0.2))
            self.at("with a space")
            self.play(Create(gaps), FadeIn(gl))
        self.play(FadeOut(VGroup(io, cards, line, gaps, gl)))
        # starting at 0: the lab's rule, honestly explained
        zero = VGroup(code_chip("first_number = 0", 30), code_chip("first_number = int(input('Enter first number: '))", 30)
                      ).arrange(DOWN, buff=0.35, aligned_edge=LEFT).move_to(UP * 0.8)
        repl = caption("the 0 is replaced straight away", 26, MUTED).next_to(zero, DOWN, buff=0.4)
        with self.beat("t2i"):
            self.play(FadeIn(zero[0]))
            self.at("The input lines")
            self.play(FadeIn(zero[1]))
            self.at("replace the zeros")
            self.play(FadeIn(repl))
            self.at("You'll see")
            self.play(Circumscribe(repl, color=ACCENT, buff=0.08))
        why = VGroup(caption("Why do it?  The lab asks for it  (3 marks)", 28, ACCENT),
                     caption("and in Unit 3, a running total must start at 0", 26, INK)
                     ).arrange(DOWN, buff=0.25).next_to(repl, DOWN, buff=0.5)
        with self.beat("t2j"):
            self.at("Because it's")
            self.play(FadeIn(why[0]))
            self.at("It's also a good habit")
            self.play(FadeIn(why[1]))
        self.play(FadeOut(VGroup(zero, repl, why)))

    def options_note(self, sheet):
        """Lab 8 Task 2 leaves two details open: show both options for each, then 'ask your TA'."""
        title = caption("Two details the sheet leaves open", 32, ACCENT).move_to([0, TOP_SAFE - 0.4, 0])
        X_LET, X_CODE = -6.6, -6.2

        def opt(letter, codes, out_lines):
            let = Text(letter, font=UI, font_size=28, color=ACCENT, weight=BOLD)
            chips = VGroup(*[code_chip(c, 18) for c in codes]).arrange(DOWN, buff=0.1, aligned_edge=LEFT)
            arr = caption("→", 28, MUTED)
            out = shell_snip(out_lines, fs=18)
            return VGroup(let, chips, arr, out)

        h1 = caption("1.  How to ask for each number", 26, INK)
        a1 = opt("A", ["first_number = int(input('Enter first number: '))"],
                 [[("Enter first number: ", "out"), ("5", "in")]])
        b1 = opt("B", ["print('Enter first number:')", "first_number = int(input())"],
                 [[("Enter first number:", "out")], [("5", "in")]])
        h2 = caption("2.  The sum message", 26, INK)
        a2 = opt("A", ["print('The sum of the numbers is : ' + str(total))"],
                 [[("The sum of the numbers is : 10", "out")]])
        b2 = opt("B", ["print('The sum of the numbers is: ' + str(total))"],
                 [[("The sum of the numbers is: 10", "out")]])
        ask = caption("Not sure which one?  Ask your TA or instructor in the lab.", 28, ACCENT)
        used = caption("This video uses A for both.", 24, MUTED)
        code_w = max(g[1].width for g in (a1, b1, a2, b2))
        X_ARR = X_CODE + code_w + 0.35
        X_OUT = X_ARR + 0.35
        col = VGroup(h1, a1, b1, h2, a2, b2).arrange(DOWN, buff=0.28, aligned_edge=LEFT)
        col.next_to(title, DOWN, buff=0.35)
        for h in (h1, h2):                  # re-pin the columns after arranging
            h.align_to([X_LET - 0.15, 0, 0], LEFT)
        for g in (a1, b1, a2, b2):
            g[0].set_x(X_LET)
            g[1].set_x(X_CODE + g[1].width / 2)
            g[2].set_x(X_ARR)
            g[3].set_x(X_OUT + g[3].width / 2)
        ask.next_to(col, DOWN, buff=0.4).set_x(0)
        used.next_to(ask, DOWN, buff=0.15).set_x(0)
        with self.voice(N["op1"]):
            self.play(FadeOut(sheet))
            self.play(FadeIn(title))
        with self.beat("op2"):
            self.play(FadeIn(h1))
            self.at("Task one said")
            self.play(Circumscribe(h1, color=ACCENT, buff=0.06))
            self.at("Option A")
            self.play(FadeIn(a1, shift=RIGHT * 0.2))
            self.at("so the user types")
            self.play(Circumscribe(a1[3], color=ACCENT, buff=0.06))
            self.at("Option B")
            self.play(FadeIn(b1, shift=RIGHT * 0.2))
            self.at("The user types on the next")
            self.play(Circumscribe(b1[3], color=ACCENT, buff=0.06))
            self.at("Both store")
            self.play(Circumscribe(VGroup(a1[3], b1[3]), color=ACCENT, buff=0.06))
        # 'The sum of the numbers is' is 25 characters: column 25 is the space (A) or the colon (B)
        a_space = space_mark(char_width(18) * 0.8).move_to(
            [a2[3][0].get_left()[0] + 0.2 + 25.5 * char_width(18), a2[3][1][0].get_bottom()[1] - 0.05, 0])
        with self.beat("op3"):
            self.play(FadeIn(h2))
            self.at("Option A")
            self.play(FadeIn(a2, shift=RIGHT * 0.2))
            self.at("space and all")
            self.play(Create(a_space))
            self.at("Option B")
            self.play(FadeIn(b2, shift=RIGHT * 0.2))
            self.at("with no space")
            self.play(Circumscribe(snip_cols(b2[3], 0, 23, 26), color=ACCENT, buff=0.04))
            self.at("The sum is the same")
            self.play(Circumscribe(VGroup(a2[3], b2[3]), color=ACCENT, buff=0.06))
        with self.beat("op4"):
            self.at("So ask")
            self.play(FadeIn(ask, shift=UP * 0.2))
            self.at("In this video")
            self.play(FadeIn(used))
        self.wait(0.5)
        self.play(FadeOut(VGroup(title, col, ask, used, a_space)))

    # ------------------------------------------------------------------ task 2: break down, patterns, plan
    def t2_plan(self):
        tr = self.tracker
        rows = self.pieces(["Three boxes, starting at 0", "Ask for each number, as an int",
                            "Add them up, and show the sum", "Show the three numbers, with spaces"]).move_to(DOWN * 0.2)
        with self.beat("t2k"):
            tr.set_step(self, 2)
            for r, ph in zip(rows, ("Three boxes", "Ask for each", "Add them up", "Then show")):
                self.at(ph)
                self.play(FadeIn(r, shift=RIGHT * 0.3), run_time=0.7)
        card = pattern_card("Input → process → output", "Get the values, calculate, show the result",
                            "___ = int(input('___'))\n___ = ___ + ___\nprint('___' + str(___))", width=6.6, code_fs=22)
        fit_card(card)
        with self.beat("t2l"):
            tr.set_step(self, 3)
            self.play(rows.animate.scale(0.72).to_edge(LEFT, buff=0.4))
            card.to_edge(RIGHT, buff=0.4).shift(DOWN * 0.2)
            self.at("Input, process")
            self.play(FadeIn(card, shift=LEFT * 0.3))
            proc = caption("process = adding", 24, ACCENT).next_to(card, DOWN, buff=0.3)
            self.at("This time")
            self.play(FadeIn(proc))
            self.play(Circumscribe(rows[2], color=ACCENT, buff=0.06))
        self.play(FadeOut(VGroup(card, proc, rows)))
        ed = editor(T2_PLAN, FILE, width=13.3, font_size=15, min_lines=14, first_line=T2_FIRST, hidden=True)
        ed.move_to([0, 0, 0]).align_to([0, TOP_SAFE, 0], UP)
        with self.beat("t2m"):
            tr.set_step(self, 4)
            self.play(FadeIn(ed))
            ed.show_lines(1, 1)
            self.at("seventeen")
            self.play(Circumscribe(ed.numbers[0], color=ACCENT, buff=0.05))
            self.at("Under the Task 2")
            ed.type_lines(self, 2, 5, cps=20)
        self.ed = ed

    # ------------------------------------------------------------------ task 2: build
    def t2_build(self):
        tr, ed = self.tracker, self.ed
        _, m, sh = self.layout2(T2)
        with self.beat("t2n"):
            tr.set_step(self, 5)
            ed = rewrite_editor(self, ed, T2_B1, cps=18)
            self.play(Circumscribe(VGroup(*ed.code[2:5]), color=ACCENT, buff=0.05))
        with self.beat("t2o"):
            ed = rewrite_editor(self, ed, T2_B2, cps=22)
            self.at("That's option A")
            self.play(Circumscribe(ed.span_of(7, "input('Enter first number: ')"), color=ACCENT, buff=0.03))
            sp = VGroup(*[ed.span_of(n, ": '") for n in (7, 8, 9)])
            self.at("Notice the space")
            self.play(Create(sp))
            self.wait(0.6)
            self.play(FadeOut(sp))
        with self.voice(N["t2p"]):
            self.play(FadeIn(sh))
            quick_run(self, sh, PREFIX2 + T2_B2, T2_INPUTS, FILE)
        with self.beat("t2q"):
            ed = rewrite_editor(self, ed, T2_B3, cps=22)
            mark = ed.span_of(12, "str(total)")
            self.at("plus str of total")
            self.play(Create(mark))
            self.at("total holds an int")
            self.play(Circumscribe(ed.span_of(11, "total"), color=ACCENT, buff=0.03))
        err = caption('TypeError: can only concatenate str (not "int") to str', 24, RED)
        err_chip = VGroup(code_chip("print('The sum of the numbers is : ' + total)", 22), err
                          ).arrange(DOWN, buff=0.15)
        err_chip.scale_to_fit_width(5.5).to_edge(LEFT, buff=0.35).set_y(sh.get_y())
        with self.beat("t2r"):
            self.play(FadeIn(err_chip[0]))
            self.at("Python stops")
            self.play(FadeIn(err_chip[1]))
            self.at("Plus can only")
            self.play(Circumscribe(err_chip[1], color=RED, buff=0.05))
        with self.voice(N["t2s"]):
            self.play(FadeOut(err_chip), FadeOut(mark), sh.reset())
            quick_run(self, sh, PREFIX2 + T2_B3, T2_INPUTS, FILE)
            self.play(Circumscribe(sh.content[-1], color=ACCENT, buff=0.05))
        note = unsure_note(["The sheet gives no wording for this message:", "any clear message is fine.",
                            "Unsure?  Ask your TA."], width=m.width)
        note.move_to(m.get_top() + DOWN * 0.2, aligned_edge=UP).align_to(m, LEFT)
        with self.beat("t2t"):
            ed = rewrite_editor(self, ed, T2, cps=30)
            self.at("The sheet doesn't")
            self.play(FadeIn(note))
            self.at("We chose")
            self.play(Circumscribe(ed.span_of(14, "'You entered: '"), color=ACCENT, buff=0.03))
            self.at("Each number")
            self.play(Circumscribe(VGroup(*[ed.span_of(14, "str(" + v + ")") for v in
                                            ("first_number", "second_number", "third_number")]),
                                   color=ACCENT, buff=0.03))
            sp = VGroup(*[ed.span_of(14, "' '", occurrence=k) for k in range(2)])
            self.at("we join a space")
            self.play(Create(sp))
        with self.voice(N["t2u"]):
            self.play(FadeOut(sp), FadeOut(note), sh.reset())
            quick_run(self, sh, PREFIX2 + T2, T2_INPUTS, FILE)
            self.play(Circumscribe(sh.content[-1], color=ACCENT, buff=0.05))
        self.play(FadeOut(VGroup(sh, sh.content)))
        self.ed = ed

    # ------------------------------------------------------------------ task 2: check
    def t2_check(self):
        tr, ed = self.tracker, self.ed
        _, mem, sh = self.layout2(T2)
        with self.voice(N["t2v"]):
            tr.set_step(self, 6)
            self.play(FadeIn(mem), FadeIn(sh))
        wt = Walkthrough(self, ed, mem, sh)
        steps = view_steps(trace(PREFIX2 + T2, T2_INPUTS), T2_FIRST)
        sh.restart(self, FILE)
        nums = ("first_number", "second_number", "third_number")
        def ring(m):
            self.play(Circumscribe(m, color=ACCENT, buff=0.04))

        extras = {   # phrase-timed highlights after each line has run
            "w23": [("Three boxes", lambda: ring(VGroup(*[mem.tag(n) for n in nums])))],
            "w24": [("input gives", lambda: ring(ed.span_of(7, "input('Enter first number: ')"))),
                    ("int turns", lambda: ring(ed.span_of(7, "int("))),
                    ("it replaces", lambda: ring(mem.box("first_number")))],
            "w26": [("The zeros are gone", lambda: ring(VGroup(*[mem.box(n) for n in nums])))],
            "w27": [("All three are ints", lambda: ring(VGroup(*[mem.tag(n) for n in nums]))),
                    ("total gets ten", lambda: ring(mem.box("total")))],
            "w29": [("You entered", lambda: ring(sh.content[-1]))],
        }
        keys = ("w21", "w22", "w23", "w24", "w25", "w26", "w27", "w28", "w29")
        for st, key in zip(steps, keys):
            with self.beat(key):
                wt.step(st, pause=0.5)
                for ph, fn in extras.get(key, []):
                    self.at(ph)
                    fn()
        with self.beat("t2w"):
            self.play(ed.clear_pointer())
            self.play(Circumscribe(VGroup(sh.content[-2], sh.content[-1]), color=TYPE_COL["str"], buff=0.05))
        self.play(FadeOut(VGroup(mem, mem.contents(), sh, sh.content)))
        self.ed = ed

    # ------------------------------------------------------------------ task 2: bug hunt
    def t2_bug(self):
        tr, ed = self.tracker, self.ed
        self.play(tr.step_anim(0))
        _, mem, sh = self.layout2(T2_BUG)
        bug_src = T2_BUG.split("\n")
        with self.voice(N["bh1"]):
            for n in (7, 8, 9):
                ed.replace_line(self, n, bug_src[n - 1])
            marks = VGroup(*[ed.span(n, 15, len(bug_src[n - 1]), color=RED) for n in (7, 8, 9)])
            self.play(Create(marks))
            self.wait(1)
        with self.voice(N["bh2"]):
            self.play(FadeOut(marks), FadeIn(sh))
            quick_run(self, sh, PREFIX2 + T2_BUG, T2_INPUTS, FILE)
            self.play(Circumscribe(sh.content[-2], color=RED, buff=0.05))
        steps = view_steps(trace(PREFIX2 + T2_BUG, T2_INPUTS), T2_FIRST)
        wt = Walkthrough(self, ed, mem, sh)
        exp_t = Text("expected sum: 10", font=UI, font_size=20, color=ACCENT)
        exp = VGroup(SurroundingRectangle(exp_t, buff=0.06, corner_radius=0.05, fill_color=PANEL, fill_opacity=1,
                                          stroke_width=0), exp_t).move_to(sh.titlebar[0]).set_z_index(6)
        with self.voice(N["bh3"]):
            self.play(sh.reset(), FadeIn(mem), FadeIn(exp))
            sh.restart(self, FILE)
            for st in steps[:3]:
                wt.step(st, pause=0.2)
        with self.beat("bh4"):
            wt.step(steps[3], pause=0.3)
            self.at("Look at the type tag")
            self.play(Circumscribe(mem.tag("first_number"), color=ACCENT, buff=0.04))
        wt.step(steps[4], say=N["bh5"], pause=0.3)
        wt.step(steps[5], say=N["bh6"], pause=0.3)
        with self.beat("bh7"):
            wt.step(steps[6], pause=0.5)
            self.at("It joins")
            self.play(Circumscribe(ed.span_of(11, "first_number + second_number + third_number"),
                                   color=RED, buff=0.03))
            self.at("make the string")
            self.play(Circumscribe(mem.box("total"), color=RED, buff=0.04))
        wt.step(steps[7], say=N["bh8"], pause=0.5)
        with self.beat("bh9"):
            wt.step(steps[8], pause=0.5)
            self.at("still looks right")
            self.play(Circumscribe(sh.content[-1], color=TYPE_COL["str"], buff=0.05))
            self.at("only the sum")
            self.play(Circumscribe(sh.content[-2], color=RED, buff=0.05))
        with self.beat("bh10"):
            self.play(ed.clear_pointer())
            fix = T2.split("\n")
            for n in (7, 8, 9):
                ed.replace_line(self, n, fix[n - 1])
        with self.beat("bh11"):
            self.play(sh.reset(), mem.reset())
            quick_run(self, sh, PREFIX2 + T2, T2_INPUTS, FILE, run_time=0.3)
            self.play(Circumscribe(sh.content[-2], color=TYPE_COL["str"], buff=0.05))
        self.play(tr.step_anim(7))
        fade_out_all(self, ed, mem, mem.contents(), sh, sh.content, exp)
        self.play(FadeOut(tr))

    # ------------------------------------------------------------------ wrap-up
    def wrap_up(self):
        head = caption("Before you submit", 40, ACCENT).to_edge(UP, buff=0.5)
        items = [
            ("wr2", ["File:  L8-<roll number>.py  in your DISC112 Labs folder", "Name and ID at the top;  # Task headings"]),
            ("wr3", ["Every task switched back on (no ''' left)", "Clear prompts and messages;  names that say what they hold"]),
            ("wr4", ["Output with + and str()  ·  no other print styles, no commas in print"]),
            ("wr5", ["Submit the .py file on LMS"]),
        ]
        rows = VGroup()
        for _, lines in items:
            for t in lines:
                rows.add(VGroup(caption("✓", 30, TYPE_COL["str"]), caption(t, 28, INK)).arrange(RIGHT, buff=0.3))
        rows.arrange(DOWN, buff=0.3, aligned_edge=LEFT).next_to(head, DOWN, buff=0.5)
        with self.voice(N["wr1"]):
            self.play(FadeIn(head))
        cues = {"wr2": [None, "Your name and ID"], "wr3": [None, "Prompts and messages"],
                "wr4": [None], "wr5": [None]}
        k = 0
        for key, lines in items:
            with self.beat(key):
                for ph in cues[key]:
                    if ph:
                        self.at(ph)
                    self.play(FadeIn(rows[k], shift=RIGHT * 0.2), run_time=0.6)
                    k += 1
                if key == "wr4":
                    self.at("No other print styles")
                    self.play(Circumscribe(rows[k - 1], color=ACCENT, buff=0.08))
        later = VGroup(caption("Tasks 3, 4 and 5:  if, elif and else", 30, ACCENT),
                       caption("Unit 2, then the guide L2a", 26, MUTED)).arrange(DOWN, buff=0.2).to_edge(DOWN, buff=0.5)
        with self.beat("wr6"):
            self.play(FadeIn(later[0], shift=UP * 0.2))
            self.at("That's unit two")
            self.play(FadeIn(later[1], shift=UP * 0.2))
        self.wait(0.5)
        self.play(FadeOut(VGroup(head, rows, later)))

    # ------------------------------------------------------------------ recap
    def recap(self):
        head = caption("Recap", 40, ACCENT).to_edge(UP, buff=0.5)
        rows = [
            VGroup(caption("Task 1:", 28, ACCENT), code_chip("print('...')", 24), code_chip("student_name = input()", 24),
                   caption("then join with +", 28)),
            VGroup(caption("Spaces go inside the quotes:", 28), code_chip("'Your name is ' + student_name", 24)),
            VGroup(caption("Task 2:", 28, ACCENT), caption("start at 0 (the lab's rule),", 28),
                   code_chip("int(input(...))", 24), caption("to add,", 28), code_chip("str(total)", 24),
                   caption("to join", 28)),
            VGroup(caption("Wrong answer, no error?", 28), caption("Work it out by hand,", 28),
                   caption("then dry run and watch the types", 28)),
            VGroup(caption("Sheet unclear?  Know the options,", 28, ACCENT),
                   caption("then ask your TA or instructor", 28, ACCENT)),
        ]
        for r in rows:
            r.arrange(RIGHT, buff=0.25)
        rows = VGroup(*rows).arrange(DOWN, buff=0.4, aligned_edge=LEFT).next_to(head, DOWN, buff=0.6)
        if rows.width > 13.2:
            rows.scale_to_fit_width(13.2)
        self.play(FadeIn(head))
        # (row, parts, phrase): each part appears as the narration reaches it
        plan = {"rc1": [(0, None, None), (1, None, "with the spaces")],
                "rc2": [(2, [0, 1], None), (2, [2, 3], "int turns"), (2, [4, 5], "and str turns")],
                "rc3": [(3, [0], None), (3, [1], "work it out"), (3, [2], "then dry run")],
                "rc3b": [(4, [0], None), (4, [1], "then ask")]}
        for key in ("rc1", "rc2", "rc3", "rc3b"):
            with self.beat(key):
                for i, parts, ph in plan[key]:
                    if ph:
                        self.at(ph)
                    m = rows[i] if parts is None else VGroup(*[rows[i][p] for p in parts])
                    self.play(FadeIn(m, shift=RIGHT * 0.3), run_time=0.7)
        nxt = caption("Next:  Unit 2 · Comparisons, if and else", 30, MUTED).to_edge(DOWN, buff=0.5)
        with self.voice(N["rc4"]):
            self.play(FadeIn(nxt))
        self.wait(1.5)
        self.play(FadeOut(VGroup(head, rows, nxt)))


if __name__ == "__main__":   # print the narration as a readable script
    for k, v in N.items():
        print(f"[{k}] {v}\n")
