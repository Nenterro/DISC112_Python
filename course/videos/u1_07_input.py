"""Unit 1 · Video 7 — Asking the user: input().  Builds on: 1.6.

input('prompt') shows the prompt, waits, and gives back exactly what was typed, always as a str.
The 532 bug (Lab 8 Task 2) and its fix with int(); float() for decimals and int('49.99') -> ValueError;
\\n in a prompt vs print() then input(); good prompts; the "Input → process → output" pattern card.

No analogy for input() (COURSE_PLAN: say it plainly). Render:  ..\\.venv\\Scripts\\manim -qh u1_07_input.py Input
"""
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent.parent))
from engine.idle import *                 # noqa: E402,F403
from engine.tracer import trace           # noqa: E402
from engine.u1_05_helpers import *        # noqa: E402,F403
from engine.idle_hints import calltip, key_cap, press   # noqa: E402

N = dict(
    # ---- intro
    intro="So far, every value in our programs has been written in the code. "
          "In this video, your programs will ask the user for values, while they run.",
    intro2="You'll learn input, and exactly what it gives you. You'll meet the one trap that catches almost everyone in Lab 8, "
           "and fix it, with int and float. And you'll get the pattern card for nearly every task in unit one.",
    # ---- ask, wait, store
    i1="Here's a program that asks for the customer. On the right of the equals sign is input, "
       "with a message in its brackets. That message is called the prompt.",
    i2="Right side first, as always. input does three things. One: it shows the prompt in the shell.",
    i3="Two: it waits. The program stops right here, on line one, until the user types something and presses Enter. "
       "Nothing else runs while it waits.",
    i4="Three: when the user presses Enter, input gives back exactly what they typed, as a string. "
       "Then the equals sign stores it in the customer box.",
    i5="The Enter key itself isn't stored. Only the characters typed before it.",
    i6="Line two joins the customer onto a message, the class way, and prints: Welcome, Sara.",
    i7="Notice the space at the end of the prompt, after the colon. Without it, the typing would start right up "
       "against the colon. Prompts follow the same rule as messages: the spaces go inside the quotes.",
    # ---- IDLE's hint for input()
    ih1="Let's ask IDLE about input. In video one point four, you met the calltip: the small yellow box that pops up "
        "after a function's name and an open bracket. In the shell, type input, and an open bracket.",
    ih2="Read it piece by piece. The first word is prompt. That's the text input shows before it waits, "
        "like Customer name, in our program.",
    ih3="Equals, and two quotes with nothing between them, is an empty string: text with nothing in it. "
        "It means the prompt can be left out. Then the prompt is empty, so no message is shown at all.",
    ih4="The slash after it means: write the prompt straight into the brackets, the way we did. "
        "Don't write prompt equals in front of it. Python won't accept that.",
    ih5="The second line: read a string from standard input. Standard input is what the user types, "
        "and it comes back as a string.",
    ih6="The trailing newline is stripped. When the user presses Enter, a newline goes on the end of what they typed. "
        "Stripped means removed. So input gives back only the characters typed before Enter. That's what you saw a moment ago.",
    ih7="Let's leave the prompt out. Close the bracket, and the calltip closes. Press Enter. "
        "There's no message, just a waiting cursor.",
    ih8="Type Sara, and press Enter. input gives back exactly what was typed, and the shell shows it, "
        "in quotes, because it's a string.",
    # ---- always a string
    a1="Now let's ask for a number. This line asks for a quantity, and the user types three.",
    a2="Look at the box. Three, in quotes, with an s t r tag. input always gives back a string, "
       "even when every character typed is a digit.",
    a3="Python isn't being difficult. The keyboard sends characters. Python can't know whether you meant the number three, "
       "a shelf number, or part of a phone number. So it gives you exactly what was typed, as text. "
       "If you want a number, you have to tell Python yourself.",
    # ---- the 532 bug
    b1="Here's where that matters. A shop wants the total number of items in an order: cups of tea, samosas, "
       "and packs of biscuits. It's the same job as Lab 8, Task 2: add three numbers that the user types.",
    b2="The user will type five, three, and two. We expect ten. Let's dry run it.",
    b3="Line one shows its prompt, and waits. The user types five. tea gets the string five.",
    b4="Line two. The user types three. samosas gets the string three.",
    b5="Line three. The user types two. biscuits gets the string two.",
    b6="Line four. Right side first. Python looks in the three boxes, and finds three strings. "
       "Plus on strings joins. Five and three make five three. Then plus two makes five three two.",
    b7="total items now holds the string five three two. Look at the tag: s t r.",
    b8="Line five prints it. And there's no error message, because total items is already a string, "
       "so it joins onto the message just fine. The program runs, and gives the wrong answer.",
    b9="This is exactly what you saw coming in video one point five. "
       "Your Lab 8 sheet even warns you: input returns a string.",
    # ---- the fix: int()
    f1="The fix is int. Give int a string of digits, and it gives back the whole number.",
    f2="Wrap int around input. Python works from the inside out. First, input shows the prompt, waits, "
       "and gives back the string five. Then int turns it into the number five. Then the equals sign stores it.",
    f3="Do the same on all three lines.",
    f4="Run it again with five, three, and two. This time, watch the tags.",
    f5="Line one: tea gets the number five. The tag says int.",
    f6="Line two: samosas gets three, an int.",
    f7="Line three: biscuits gets two, an int.",
    f8="Line four. Three numbers, so plus adds them. Five plus three plus two: ten.",
    f9="And line five stops with a TypeError. total items is an int now, and plus can't join an int onto text. "
       "You know this one from the last video.",
    f10="The fix is s t r, the class way. Run it once more.",
    f11="Total items: 10. So, the rule: convert on the way in, with int. Convert on the way out, with s t r.",
    # ---- float()
    d1="int is for whole numbers: quantities, days, ages. For values with a decimal point, "
       "like a price in rupees and paisa, or a budget, use float. Lab 8, Task 3 asks for exactly that.",
    d2="What happens if you use int, and the user types forty nine point nine nine? Let's run it.",
    d3="Python stops with a ValueError: invalid literal for int, with base ten. "
       "int only accepts a whole number, written in digits. Forty nine point nine nine has a decimal point, so int refuses. "
       "You'll learn to read this kind of message properly in video one point nine.",
    d4="Change int to float, and run it again. price gets forty nine point nine nine, a float.",
    d5="And a whole number typed into float is fine too. Fifty becomes fifty point zero.",
    # ---- \n and print-then-input
    n1="Some lab sheets want the typing on the line below the prompt. "
       "The Section 2 lab says: show the prompt, then take the input on the next line.",
    n2="For that, end the prompt with backslash n. Inside quotes, a backslash followed by n means: new line. "
       "You type two characters, but Python stores one special character that moves to the next line.",
    n3="Run it. The prompt appears, then the new line, and the user types on the line below.",
    n4="Your Lab 8 sheet does it another way. It asks with print, then calls input with nothing in the brackets. "
       "print shows the question on its own line. input with no prompt shows nothing, and just waits.",
    n5="Both give exactly the same screen, and both are fine. Use whichever way your lab sheet asks for.",
    # ---- good prompts
    g1="A prompt is the only thing that tells the user what to type. Leave it out, and the user sees an empty line, "
       "with no idea that the program is waiting for them.",
    g2="Compare a vague prompt, Enter, colon, with a clear one: Cups of tea, colon. The clear one says exactly what's wanted.",
    g3="Labs give marks for appropriate prompts. And when a lab gives you the exact prompt text, "
       "copy it exactly, character for character, just like output.",
    # ---- pattern
    pc1="Look back at the shop program. It has three parts, and you'll see this shape in nearly every task in unit one.",
    pc2="Here's its pattern card: Input, process, output. Get the values from the user, converting them with int or float. "
        "Calculate. Then show the result, the class way.",
    pc3="In the shop program, lines one to three are the input. Line four is the process. Line five is the output.",
    pc4="When you start a lab task, look for this shape first: what comes in, what's calculated, and what goes out.",
    # ---- predict
    pr1="Your turn. The user types Samosa, thirty, and four. Dry run it, keep track of memory, "
        "and write down exactly what the shell shows. Watch the types.",
    pr2="Pause the video now.",
    pr3="Let's check. Line one shows the prompt Item, and the user types Samosa. item gets the string Samosa.",
    pr4="Line two: the user types thirty, and int turns it into the number thirty.",
    pr5="Line three: the user types four. There's no int this time, so quantity gets the string four.",
    pr6="Line four: three strings, joined. Samosa x4. It works, because quantity is a string.",
    pr7="Line five: int of quantity gives the number four, so thirty times four is one hundred and twenty. "
        "The quantity box itself still holds the string four.",
    pr8="Line six prints: Total: Rs. one hundred and twenty.",
    pr9="Samosa x4, and Total: Rs. 120. If you spotted that quantity stayed a string, well done.",
    # ---- recap
    rc1="Let's recap. input shows the prompt, waits for the user, and gives back exactly what they typed, as a string. "
        "Always a string, even when it's all digits.",
    rc2="To get a number, convert it: int for whole numbers, float for decimals. "
        "int refuses a decimal point, with a ValueError.",
    rc3="Digits as strings still join, so five, three and two can become five three two, with no error at all.",
    rc4="Backslash n at the end of a prompt moves the typing to the next line. "
        "Or print the question first, then call input with empty brackets.",
    rc5="And the pattern: input, process, output. In the next video, we'll fill in the process part, "
        "with real business formulas.",
)

CAP = dict(
    d3="Python stops with a ValueError: invalid literal for int() with base 10. "
       "int() only accepts a whole number, written in digits. 49.99 has a decimal point, so int() refuses. "
       "You'll learn to read this kind of message properly in video 1.9.",
    d2="What happens if you use int(), and the user types 49.99? Let's run it.",
    d4="Change int to float, and run it again. price gets 49.99, a float.",
    d5="And a whole number typed into float is fine too. 50 becomes 50.0.",
    n2="For that, end the prompt with \\n. Inside quotes, a backslash followed by n means: new line. "
       "You type two characters, but Python stores one special character that moves to the next line.",
    rc4="\\n at the end of a prompt moves the typing to the next line. "
        "Or print the question first, then call input() with empty brackets.",
    pr8="Line six prints: Total: Rs. 120.",
)

ASK = """customer = input('Customer name: ')
print('Welcome, ' + customer)
"""
QTY = """quantity = input('Quantity: ')
"""
BUG = """tea = input('Cups of tea: ')
samosas = input('Samosas: ')
biscuits = input('Packs of biscuits: ')
total_items = tea + samosas + biscuits
print('Total items: ' + total_items)
"""
FIX1 = BUG.replace("= input(", "= int(input(").replace(": ')", ": '))")
FIX2 = FIX1.replace("+ total_items)", "+ str(total_items))")
INPUTS = ["5", "3", "2"]
PRICE_INT = """price = int(input('Price: '))
"""
PRICE_FLOAT = PRICE_INT.replace("int(", "float(")
NEWLINE = """customer = input('Enter your name:\\n')
"""
PRINT_FIRST = """print('Enter your name:')
customer = input()
"""
PREDICT = """item = input('Item: ')
price = int(input('Price: '))
quantity = input('Quantity: ')
print(item + ' x' + quantity)
total = price * int(quantity)
print('Total: Rs. ' + str(total))
"""
PRED_IN = ["Samosa", "30", "4"]
INPUT_TIP = "(prompt='', /)\nRead a string from standard input.  The trailing newline is stripped."   # get_argspec(input)


class Input(CourseScene):
    def voice(self, text, tail=0.25, caption=None):
        for k, v in N.items():          # hand-written subtitles where the voice reads symbols or numbers as words
            if v == text and k in CAP:
                caption = caption or CAP[k]
        return super().voice(text, tail, caption)

    def construct(self):
        for title, part in [("Intro", self.intro), ("input(): show, wait, store", self.ask_wait_store),
                            ("IDLE's hint for input()", self.input_hint),
                            ("Always a string", self.always_string),
                            ("The 532 bug", self.bug_532), ("The fix: int()", self.fix_int),
                            ("float() for decimals", self.floats),
                            ("Prompts on their own line: \\n", self.newline),
                            ("Good prompts", self.prompts),
                            ("Pattern: Input → process → output", self.pattern),
                            ("Predict the output", self.predict), ("Recap", self.recap)]:
            self.chapter(title)
            part()

    # ------------------------------------------------------------------ helpers
    def blink(self, sh, times=3):
        cur = shell_cursor(sh)
        self.add(cur)
        for _ in range(times):
            self.wait(0.35)
            self.play(cur.animate.set_opacity(0), run_time=0.15)
            self.wait(0.3)
            self.play(cur.animate.set_opacity(1), run_time=0.15)
        return cur

    def ladder_panel(self, lad, right_edge_x, y):
        """A Ladder on a dark panel, laid over the empty right-hand side of a wide editor."""
        bg = SurroundingRectangle(lad, buff=0.25, corner_radius=0.12, fill_color=PANEL, fill_opacity=1,
                                  stroke_color=PANEL_EDGE, stroke_width=1.5)
        g = VGroup(bg, lad)
        g.move_to([right_edge_x - g.width / 2, y, 0])
        bg.set_z_index(5)
        lad.set_z_index(6)
        return g

    # ------------------------------------------------------------------ intro
    def intro(self):
        card = title_card("UNIT 1 · VIDEO 7", "Asking the user: input()", "it always gives you a string")
        with self.voice(N["intro"]):
            self.play(FadeIn(card, shift=UP * 0.3), run_time=1.2)
        self.say(N["intro2"])
        self.play(FadeOut(card))

    # ------------------------------------------------------------------ show, wait, store
    def ask_wait_store(self):
        ed, mem, sh, wt = self.layout(ASK, "welcome.py", ed_w=7.5, ed_fs=22, min_lines=3, rows=4, mem_h=1.6,
                                      label_w=2.1, box_w=1.8)
        steps = trace(ASK, ["Sara"])
        with self.voice(N["i1"]):
            self.play(FadeIn(ed), FadeIn(mem), FadeIn(sh))
            a = ed.span_of(1, "input")
            self.play(Create(a))
            self.wait(0.6)
            b = ed.span_of(1, "'Customer name: '", color=TYPE_COL["str"])
            self.play(ReplacementTransform(a, b))
            lab = caption("the prompt", 24, TYPE_COL["str"]).next_to(ed, DOWN, buff=0.15).set_z_index(4)
            lab.set_x(b.get_center()[0])           # under the editor, below the green box (not over line 2)
            self.play(FadeIn(lab))
        self.play(FadeOut(VGroup(b, lab)))
        sh.restart(self, "welcome.py")
        notes = VGroup(caption("1.  show the prompt", 30), caption("2.  wait for Enter", 30),
                       caption("3.  give back what was typed, as a string", 30)
                       ).arrange(DOWN, buff=0.35, aligned_edge=LEFT).next_to(ed, DOWN, buff=0.6).align_to(ed, LEFT)
        with self.voice(N["i2"]):
            self.play(ed.point_to(1), run_time=0.8)
            self.play(FadeIn(notes[0], shift=RIGHT * 0.2))
            sh.write(self, "Customer name: ", "out")
            self.play(Circumscribe(sh.content[-1], color=ACCENT, buff=0.05))
        with self.voice(N["i3"]):
            self.play(FadeIn(notes[1], shift=RIGHT * 0.2))
            cur = self.blink(sh, times=4)
        with self.voice(N["i4"]):
            self.remove(cur)
            self.play(FadeIn(notes[2], shift=RIGHT * 0.2))
            sh.write(self, "Sara", "in", type_speed=0.25)
            enter = caption("Enter ↵", 26, ACCENT).next_to(sh, UP, buff=0.12).align_to(sh, RIGHT)
            self.play(FadeIn(enter, shift=UP * 0.1), run_time=0.4)
            typed = sh.last_written()
            sh.write(self, "\n", "in")
            ghost = typed.copy()
            self.add(ghost)
            anim = mem.set_var("customer", "Sara")
            self.play(ghost.animate.move_to(mem.box("customer").get_center()).set_opacity(0), anim, run_time=1.5)
            self.remove(ghost)
        with self.voice(N["i5"]):
            self.play(Circumscribe(enter, color=ACCENT, buff=0.06))
            self.play(Circumscribe(mem.value_mob("customer"), color=ACCENT, buff=0.06))
        self.play(FadeOut(enter))
        wt.step(steps[1], say=N["i6"])
        self.play(ed.clear_pointer())
        with self.voice(N["i7"]):
            sp = ed.span(1, 31, 33, color=ACCENT)     # the ': ' at the end of the prompt
            self.play(Create(sp))
            self.play(Circumscribe(sh.content[-3], color=ACCENT, buff=0.05))
            self.wait(0.6)
        self.clear(ed, mem, sh, sh.content, mem.contents(), notes, sp)

    # ------------------------------------------------------------------ IDLE's calltip for input(
    def input_hint(self):
        """The calltip IDLE 3.12 shows after 'input(' (idlelib.calltip.get_argspec(input) == INPUT_TIP), read part by
        part; then input() with no prompt: the shell just waits, and shows the returned str as 'Sara'."""
        head = caption("IDLE's hint for input()", 36, ACCENT).to_edge(UP, buff=0.4)
        sh = IdleShell(width=13.4, rows=4, font_size=22, menu=True).next_to(head, DOWN, buff=0.35)
        with self.voice(N["ih1"]):
            self.play(FadeIn(head), FadeIn(sh))
            sh.prompt(self)
            sh.write(self, "input", "in", type_speed=0.25)
            sh.write(self, "(", "in")
            row = sh.row
            tip = calltip(sh, row, sh.col - 1, INPUT_TIP)
            self.wait(0.3)
            self.play(FadeIn(tip), run_time=0.3)
        notes = VGroup()

        def note(text, color=INK):
            t = caption(text, 28, color) if isinstance(text, str) else text
            t.next_to(notes[-1] if len(notes) else sh, DOWN, buff=0.3 if len(notes) else 0.5)
            t.align_to(sh, LEFT).shift(RIGHT * 0.3)
            notes.add(t)
            return t

        with self.voice(N["ih2"]):
            r = tip.part(0, "prompt")
            self.play(Create(r))
            self.play(FadeIn(note("prompt:  the text shown before input waits")))
        with self.voice(N["ih3"]):
            self.play(Transform(r, tip.part(0, "=''")))
            empty = VGroup(code_chip("=''", 24), caption(":  the prompt can be left out", 28)).arrange(RIGHT, buff=0.2)
            self.play(FadeIn(note(empty)))
        with self.voice(N["ih4"]):
            self.play(Transform(r, tip.part(0, "/")))
            ok = VGroup(Text("✓", font=UI, font_size=30, color=TYPE_COL["str"]), code_chip("input('Customer name: ')", 22))
            no = VGroup(Text("✗", font=UI, font_size=30, color=RED), code_chip("input(prompt='Customer name: ')", 22))
            for g in (ok, no):
                g.arrange(RIGHT, buff=0.25)
            pair = VGroup(caption("/  :", 28), ok, no).arrange(RIGHT, buff=0.45)
            pair.next_to(notes[-1], DOWN, buff=0.3).align_to(notes[-1], LEFT)
            notes.add(pair)
            self.play(FadeIn(pair[0]), FadeIn(ok))
            self.wait(0.8)
            self.play(FadeIn(no))
        with self.voice(N["ih5"]):
            self.play(Transform(r, tip.cols(1, 0, len("Read a string from standard input."))))
        with self.voice(N["ih6"]):
            c0 = INPUT_TIP.split("\n")[1].index("The trailing")
            self.play(Transform(r, tip.cols(1, c0, c0 + len("The trailing newline is stripped.") + 0.3)))
            self.play(FadeIn(note("the Enter key isn't kept", TYPE_COL["str"])))
        self.play(FadeOut(r), FadeOut(notes))
        enter = key_cap("Enter", 30).next_to(sh, DOWN, buff=0.4).align_to(sh, RIGHT)
        with self.voice(N["ih7"]):
            sh.write(self, ")", "in")
            self.remove(tip)
            self.wait(0.8)
            self.play(FadeIn(enter), run_time=0.4)
            press(self, enter)
            sh.write(self, "\n", "in")
            cur = self.blink(sh, times=3)
        with self.voice(N["ih8"]):
            self.remove(cur)
            sh.write(self, "Sara", "in", type_speed=0.25)
            press(self, enter)
            sh.write(self, "\n", "in")
            sh.write(self, "'Sara'\n", "out")
            self.play(Circumscribe(sh.content[-1], color=TYPE_COL["str"], buff=0.06))
        self.clear(head, sh, sh.content, enter)

    # ------------------------------------------------------------------ always a string
    def always_string(self):
        ed, mem, sh, wt = self.layout(QTY, "quantity.py", ed_w=7.5, ed_fs=22, min_lines=3, rows=4, mem_h=1.6,
                                      label_w=2.1, box_w=1.8)
        steps = trace(QTY, ["3"])
        with self.voice(N["a1"]):
            self.play(FadeIn(ed), FadeIn(mem), FadeIn(sh))
            sh.restart(self, "quantity.py")
            wt.step(steps[0], pause=0.3)
        with self.voice(N["a2"]):
            self.play(Circumscribe(mem.value_mob("quantity"), color=TYPE_COL["str"], buff=0.06))
            self.play(Circumscribe(mem.tag("quantity"), color=TYPE_COL["str"], buff=0.06))
        self.play(ed.clear_pointer())
        keys = VGroup(*[Text(c, font=MONO, font_size=40, color=INK) for c in ("3", "→", "'3'")]).arrange(RIGHT, buff=0.5)
        keys.next_to(ed, DOWN, buff=0.9)
        cap1 = caption("the keyboard sends characters", 26, MUTED).next_to(keys, DOWN, buff=0.35)
        cap2 = caption("int() or float(): you tell Python it's a number", 26, ACCENT).next_to(cap1, DOWN, buff=0.3)
        with self.voice(N["a3"]):
            self.play(FadeIn(keys[0]), FadeIn(cap1))
            self.play(GrowFromEdge(keys[1], LEFT), FadeIn(keys[2]))
            keys[2].set_color(TYPE_COL["str"])
            self.wait(3)
            self.play(FadeIn(cap2))
        self.clear(ed, mem, sh, sh.content, mem.contents(), keys, cap1, cap2)

    # ------------------------------------------------------------------ the 532 bug
    def shop_layout(self, code):
        return self.layout(code, "items.py", kind="stack", ed_fs=24, min_lines=5, rows=8, mem_h=3.1,
                           label_w=2.45, box_w=1.5, sh_fs=16, mem_w=5.0)

    def bug_532(self):
        tag = caption("Lab 8 · Task 2: same idea", 24, ACCENT)
        ed, mem, sh, wt = self.shop_layout(BUG)
        tag.next_to(ed, DOWN, buff=0.1).align_to(ed, RIGHT).set_z_index(7)
        steps = trace(BUG, INPUTS)
        with self.voice(N["b1"]):
            self.play(FadeIn(ed))
            self.play(FadeIn(tag))
        exp = caption("user types 5, 3, 2   ·   we expect 10", 26, MUTED)
        exp.next_to(ed, DOWN, buff=0.12).align_to(ed, RIGHT).set_z_index(7)
        with self.voice(N["b2"]):
            self.play(FadeIn(mem), FadeIn(sh), FadeOut(tag))
            self.play(FadeIn(exp))
        sh.restart(self, "items.py")
        wt.step(steps[0], say=N["b3"])
        wt.step(steps[1], say=N["b4"])
        wt.step(steps[2], say=N["b5"])
        lad = Ladder(["tea + samosas + biscuits", "'5' + '3' + '2'", "'53' + '2'", "'532'"],
                     ["look in the boxes", "join", "join"], fs=22, buff=0.32, note_fs=20)
        self.play(FadeOut(exp))
        panel = self.ladder_panel(lad, ed.frame.get_right()[0] - 0.15, ed.body.get_center()[1])
        with self.voice(N["b6"]):
            self.play(ed.point_to(4), run_time=0.8)
            self.play(FadeIn(panel[0]))
            lad.play_all(self, gap=0.5)
            wt.step(steps[3], pause=0.3)
        with self.voice(N["b7"]):
            self.play(Circumscribe(mem.tag("total_items"), color=TYPE_COL["str"], buff=0.06), run_time=1.2)
        self.play(FadeOut(panel))
        with self.voice(N["b8"]):
            wt.step(steps[4], pause=0.3)
            self.play(Circumscribe(sh.content[-1], color=RED, buff=0.06), run_time=1.5)
        with self.voice(N["b9"]):
            warn = caption("Lab 8 sheet: “input() returns input in the form of string value”", 24, ACCENT)
            warn.next_to(ed, DOWN, buff=0.12).set_z_index(7)
            self.play(FadeIn(warn))
            self.wait(1)
        self.play(ed.clear_pointer(), FadeOut(warn))
        self.bug_ui = (ed, mem, sh, wt)

    # ------------------------------------------------------------------ the fix
    def fix_int(self):
        ed, mem, sh, wt = self.bug_ui
        self.play(FadeOut(VGroup(ed, mem, sh, sh.content, mem.contents())))
        shl = IdleShell(width=9, rows=4, font_size=30, menu=True).move_to(UP * 1.2)
        with self.voice(N["f1"]):
            self.play(FadeIn(shl))
            shl.ask(self, "int('5')", "5")
            shl.ask(self, "type(int('5'))", "<class 'int'>")
        lad = Ladder(["int(input('Cups of tea: '))", "int('5')", "5"], ["the user types 5", "int() makes a number"],
                     fs=32).next_to(shl, DOWN, buff=0.4)
        with self.voice(N["f2"]):
            self.play(lad.first())
            inner = SurroundingRectangle(lad.chips[0][1][4:-1], color=TYPE_COL["str"], buff=0.05)
            self.play(Create(inner))
            lad.reveal(self, 1)
            self.play(FadeOut(inner))
            lad.reveal(self, 2)
            tag = type_pill("int", 1.4).next_to(lad.chips[2], RIGHT, buff=0.3)
            self.play(FadeIn(tag, scale=1.4))
        self.clear(shl, shl.content, lad, tag)

        ed, mem, sh, wt = self.shop_layout(BUG)
        self.play(FadeIn(ed), FadeIn(mem), FadeIn(sh))
        with self.voice(N["f3"]):
            for ln, src in zip((1, 2, 3), FIX1.split("\n")[0:3]):
                ed.replace_line(self, ln, src)
        steps = trace(FIX1, INPUTS)
        with self.voice(N["f4"]):
            sh.restart(self, "items.py")
        steps = trace(FIX1, INPUTS, path="C:/DISC112 Labs/items.py")
        for st, key in zip(steps[:4], ("f5", "f6", "f7", "f8")):
            wt.step(st, say=N[key])
        with self.voice(N["f9"]):
            wt.step(steps[4])
            self.play(Circumscribe(sh.content[-1], color=ACCENT, buff=0.05), run_time=1.5)
        with self.voice(N["f10"]):
            self.play(ed.clear_pointer())
            ed.replace_line(self, 5, FIX2.split("\n")[4])
            self.play(sh.reset(), mem.reset())
            sh.restart(self, "items.py")
            for st in trace(FIX2, INPUTS):
                wt.step(st, pause=0.1)
        with self.voice(N["f11"]):
            self.play(ed.clear_pointer())
            self.play(Circumscribe(sh.content[-1], color=TYPE_COL["str"], buff=0.06), run_time=1.5)
            spans = VGroup(ed.span_of(1, "int("), ed.span_of(5, "str(", color=TYPE_COL["str"]))
            self.play(Create(spans))
        self.clear(ed, mem, sh, sh.content, mem.contents(), spans)

    # ------------------------------------------------------------------ float()
    def floats(self):
        uses = VGroup(
            VGroup(code_chip("int(...)", 34), caption("whole numbers: quantities, days, ages", 28, TYPE_COL["int"])),
            VGroup(code_chip("float(...)", 34), caption("decimals: prices, budgets", 28, TYPE_COL["float"])),
        )
        for u in uses:
            u.arrange(RIGHT, buff=0.4)
        uses.arrange(DOWN, buff=0.5, aligned_edge=LEFT).move_to(UP * 0.3)
        with self.voice(N["d1"]):
            self.play(FadeIn(uses[0], shift=RIGHT * 0.2))
            self.play(FadeIn(uses[1], shift=RIGHT * 0.2))
        self.clear(uses)
        ed, mem, sh, wt = self.layout(PRICE_INT, "price.py", kind="wide", ed_w=7.2, ed_fs=24, min_lines=2, rows=7,
                                      mem_h=1.5, label_w=1.5, box_w=1.8)
        steps = trace(PRICE_INT, ["49.99"], path="C:/DISC112 Labs/price.py")
        with self.voice(N["d2"]):
            self.play(FadeIn(ed), FadeIn(mem), FadeIn(sh))
            sh.restart(self, "price.py")
        with self.voice(N["d3"]):
            wt.step(steps[0])
            self.play(Circumscribe(sh.content[-1], color=ACCENT, buff=0.05), run_time=1.5)
        with self.voice(N["d4"]):
            self.play(ed.clear_pointer())
            ed.replace_line(self, 1, PRICE_FLOAT.strip())
            self.play(sh.reset())
            sh.restart(self, "price.py")
            wt.step(trace(PRICE_FLOAT, ["49.99"])[0], pause=0.3)
            self.play(Circumscribe(mem.tag("price"), color=TYPE_COL["float"], buff=0.06))
        with self.voice(N["d5"]):
            sh.ask(self, "float('50')", "50.0")
        self.play(ed.clear_pointer())
        self.clear(ed, mem, sh, sh.content, mem.contents())

    # ------------------------------------------------------------------ \n
    def newline(self):
        head = caption("Typing on the next line", 36, ACCENT).to_edge(UP, buff=0.4)
        lab = caption("S2 Lab 9:  “First Number:”  ·  take the input on the next line", 26, MUTED).next_to(head, DOWN, buff=0.3)
        with self.voice(N["n1"]):
            self.play(FadeIn(head), FadeIn(lab))
        edA = IdleEditor(NEWLINE, "ask.py", width=6.4, font_size=18, menu=True, min_lines=2)
        edB = IdleEditor(PRINT_FIRST, "ask.py", width=6.4, font_size=18, menu=True, min_lines=2)
        VGroup(edA, edB).arrange(RIGHT, buff=0.4).next_to(lab, DOWN, buff=0.4)
        shA = IdleShell(width=6.4, rows=4, font_size=20, menu=True).next_to(edA, DOWN, buff=0.3)
        shB = IdleShell(width=6.4, rows=4, font_size=20, menu=True).next_to(edB, DOWN, buff=0.3)
        with self.voice(N["n2"]):
            self.play(FadeIn(edA))
            bs = edA.span_of(1, "\\n")
            self.play(Create(bs))
            nl = caption("\\n  =  new line", 28, ACCENT).next_to(shA, DOWN, buff=0.1).shift(UP * 1.4)
            self.play(FadeIn(nl))
            self.wait(1.5)
        self.play(FadeOut(bs), FadeOut(nl))
        wA = Walkthrough(self, edA, None, shA)
        with self.voice(N["n3"]):
            self.play(FadeIn(shA))
            shA.restart(self, "ask.py")
            wA.step(trace(NEWLINE, ["Sara"])[0], pause=0.3)
            self.play(edA.clear_pointer())
            self.play(Circumscribe(shA.content[-1], color=ACCENT, buff=0.05))
        wB = Walkthrough(self, edB, None, shB)
        with self.voice(N["n4"]):
            self.play(FadeIn(edB), FadeIn(shB))
            shB.restart(self, "ask.py")
            stB = trace(PRINT_FIRST, ["Sara"])
            wB.step(stB[0], pause=0.4)
            e = edB.span_of(2, "()")
            self.play(Create(e))
            wB.step(stB[1], pause=0.3)
            self.play(edB.clear_pointer(), FadeOut(e))
        with self.voice(N["n5"]):
            same = caption("same screen", 28, TYPE_COL["str"]).next_to(VGroup(shA, shB), DOWN, buff=0.15)
            self.play(Circumscribe(VGroup(*shA.content[-2:]), color=TYPE_COL["str"], buff=0.06),
                      Circumscribe(VGroup(*shB.content[-2:]), color=TYPE_COL["str"], buff=0.06), run_time=1.5)
            self.play(FadeIn(same))
        self.clear(head, lab, edA, edB, shA, shB, shA.content, shB.content, same)

    # ------------------------------------------------------------------ good prompts
    def prompts(self):
        sh = IdleShell(width=9, rows=4, font_size=30, menu=True).move_to(UP * 2.0)
        no = caption("no prompt: is it waiting? for what?", 28, RED).next_to(sh, DOWN, buff=0.3)
        with self.voice(N["g1"]):
            self.play(FadeIn(sh))
            sh.restart(self, "items.py")
            cur = self.blink(sh, times=3)
            self.play(FadeIn(no))
        self.remove(cur)
        rows = VGroup(
            VGroup(Text("✗", font=UI, font_size=34, color=RED), code_chip("tea = int(input('Enter: '))", 30)),
            VGroup(Text("✓", font=UI, font_size=34, color=TYPE_COL["str"]), code_chip("tea = int(input('Cups of tea: '))", 30)),
        )
        for r in rows:
            r.arrange(RIGHT, buff=0.35)
        rows.arrange(DOWN, buff=0.4, aligned_edge=LEFT).next_to(no, DOWN, buff=0.45)
        with self.voice(N["g2"]):
            self.play(FadeIn(rows[0]))
            self.wait(1)
            self.play(FadeIn(rows[1]))
        exact = caption("Lab gives the prompt text?  Copy it exactly.", 30, ACCENT).to_edge(DOWN, buff=0.5)
        with self.voice(N["g3"]):
            self.play(FadeIn(exact, shift=UP * 0.2))
        self.clear(sh, sh.content, no, rows, exact)

    # ------------------------------------------------------------------ pattern card
    def pattern(self):
        ed = IdleEditor(FIX2, "items.py", width=9.4, font_size=22, menu=True).to_edge(LEFT, buff=0.4).shift(UP * 1.5)
        with self.voice(N["pc1"]):
            self.play(FadeIn(ed))
        card = pattern_card("Input → process → output", "Get the values, calculate, show the result",
                            "___ = int(input('___'))\n___ = ___ + ___\nprint('___' + str(___))",
                            used_in="Lab 8 T2 · S2 Lab 9 calculator & invoice · most Unit 1 tasks", width=9.4)
        card.move_to(DOWN * 0.3)
        with self.voice(N["pc2"]):
            self.play(FadeOut(ed))
            self.play(FadeIn(card, shift=UP * 0.3))
            for line in card.code:
                self.play(Circumscribe(line, color=ACCENT, buff=0.06), run_time=0.9)
                self.wait(0.4)
        self.play(card.animate.scale(0.72).to_corner(DR, buff=0.3))
        ed.to_edge(LEFT, buff=0.4).to_edge(UP, buff=0.6)
        groups = [((1, 3), "input", TYPE_COL["str"]), ((4, 4), "process", TYPE_COL["int"]), ((5, 5), "output", ACCENT)]
        marks = VGroup()
        with self.voice(N["pc3"]):
            self.play(FadeIn(ed))
            for (a, b), word, col in groups:
                lab = caption(word, 24, col)
                box = SurroundingRectangle(VGroup(*ed.code[a - 1:b]), color=col, buff=0.06).set_z_index(4)
                lab.next_to(ed.frame, RIGHT, buff=0.3).set_y(box.get_center()[1]).set_z_index(4)   # outside the window
                bg = BackgroundRectangle(lab, fill_color=PANEL, fill_opacity=1, buff=0.06).set_z_index(3.5)
                self.play(Create(box), FadeIn(bg), FadeIn(lab), run_time=0.8)
                marks.add(box, bg, lab)
                self.wait(0.6)
        with self.voice(N["pc4"]):
            self.play(Circumscribe(card, color=ACCENT, buff=0.08), run_time=1.5)
        self.clear(ed, card, marks)

    # ------------------------------------------------------------------ predict
    def predict(self):
        head = caption("Predict the output", 40, ACCENT).to_edge(UP, buff=0.45)
        ed = IdleEditor(PREDICT, "predict.py", width=8.4, font_size=26, menu=True).move_to(UP * 0.1)
        typed = caption("the user types:  Samosa,  30,  4", 28, ACCENT).next_to(ed, DOWN, buff=0.35)
        with self.voice(N["pr1"]):
            self.play(FadeIn(head))
            self.play(FadeIn(ed), FadeIn(typed))
        self.play(typed.animate.next_to(head, DOWN, buff=0.15))
        self.predict_pause(ed, N["pr2"])
        self.play(FadeOut(head), FadeOut(typed))
        ed2, mem, sh, wt = self.layout(PREDICT, "predict.py", ed_w=7.5, ed_fs=22, mem_h=3.0, rows=6,
                                       label_w=1.9, box_w=2.0, min_lines=6)
        typed2 = caption("user types: Samosa, 30, 4", 24, ACCENT).next_to(ed2, DOWN, buff=0.3).align_to(ed2, LEFT)
        self.play(ReplacementTransform(ed, ed2), FadeIn(mem), FadeIn(sh), FadeIn(typed2))
        sh.restart(self, "predict.py")
        steps = trace(PREDICT, PRED_IN)
        keys = ("pr3", "pr4", "pr5", "pr6", "pr7", "pr8")
        for st, key in zip(steps, keys):
            wt.step(st, say=N[key], pause=0.4)
        with self.voice(N["pr9"]):
            self.play(ed2.clear_pointer())
            self.play(Circumscribe(VGroup(*sh.content[-2:]), color=ACCENT, buff=0.08))
            self.play(Circumscribe(mem.tag("quantity"), color=TYPE_COL["str"], buff=0.06))
        self.wait(0.6)
        self.clear(ed2, mem, sh, sh.content, mem.contents(), typed2)

    # ------------------------------------------------------------------ recap
    def recap(self):
        head = caption("Recap", 40, ACCENT).to_edge(UP, buff=0.5)
        rows = [
            VGroup(code_chip("input('Quantity: ')", 26), caption("show the prompt, wait, give back what was typed", 28)),
            VGroup(caption("Always a", 28), code_chip("str", 26), caption("even when it's all digits", 28)),
            VGroup(code_chip("int(input('...'))", 26), caption("whole numbers", 28, TYPE_COL["int"]),
                   code_chip("float(input('...'))", 26), caption("decimals", 28, TYPE_COL["float"])),
            VGroup(code_chip("'5' + '3' + '2'", 26), caption("→", 28, MUTED), code_chip("'532'", 26),
                   caption("no error, wrong answer", 28, RED)),
            VGroup(code_chip("input('First Number:\\n')", 26), caption("or", 28, MUTED), code_chip("print('...')", 26),
                   caption("then", 28, MUTED), code_chip("input()", 26)),
            VGroup(caption("Pattern:  Input → process → output", 28, ACCENT)),
        ]
        for r in rows:
            r.arrange(RIGHT, buff=0.3)
        rows = VGroup(*rows).arrange(DOWN, buff=0.32, aligned_edge=LEFT)
        if rows.width > 12.6:
            rows.scale_to_fit_width(12.6)
        rows.next_to(head, DOWN, buff=0.45)
        self.play(FadeIn(head))
        for key, idx in (("rc1", [0, 1]), ("rc2", [2]), ("rc3", [3]), ("rc4", [4])):
            with self.voice(N[key]):
                for i in idx:
                    self.play(FadeIn(rows[i], shift=RIGHT * 0.3), run_time=0.7)
        nxt = caption("Next:  Business formulas in code", 30, MUTED).to_edge(DOWN, buff=0.5)
        with self.voice(N["rc5"]):
            self.play(FadeIn(rows[5], shift=RIGHT * 0.3), run_time=0.7)
            self.play(FadeIn(nxt))
        self.wait(1.5)
        self.play(FadeOut(VGroup(head, rows, nxt)))


if __name__ == "__main__":   # print the narration as a readable script
    for k, v in N.items():
        print(f"[{k}] {v}\n")
