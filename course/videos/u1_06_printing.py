"""Unit 1 · Video 6 — Printing results the class way.  Builds on: 1.5.

str() to join a number onto text; building a full message piece by piece; spaces live inside the quotes;
str() of a float keeps the .0; matching the lab's output character for character; the class rule
(+ and str(), not f-strings or commas). Bug hunts: a missing space, a missing str().

Render:  ..\\.venv\\Scripts\\manim -qh u1_06_printing.py PrintingClassWay
"""
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent.parent))
from engine.idle import *                 # noqa: E402,F403
from engine.tracer import trace           # noqa: E402
from engine.u1_05_helpers import *        # noqa: E402,F403
from engine.idle_hints import backspace_line, calltip, edit_line, key_cap, press, type_in_line   # noqa: E402

N = dict(
    # ---- intro
    intro="In the last video, Python refused to join text and a number. "
          "In this video, you'll fix that, and learn to print results exactly the way your labs ask.",
    intro2="You'll meet s t r, which turns a number into text. You'll build full messages, piece by piece. "
           "And you'll see why your output has to match the lab character for character, "
           "and which ways of printing lose marks.",
    # ---- str()
    s1="Here's the problem from the last video. total holds fifty, an int. "
       "Plus can't join a string and an int, so Python stops with a TypeError.",
    s2="The fix is s t r. Put a number inside the brackets of s t r, and you get back a string: "
       "the same digits, written as text.",
    s3="The shell shows quotes around the answer, because it's a string now. And type agrees: s t r.",
    s4="So the rule is simple. To join a number onto text, wrap the number in s t r first.",
    # ---- joining a number onto a message
    w1="Here's a small bill. Let's dry run it.",
    w2="Line one: price gets fifty.",
    w3="Line two: quantity gets three.",
    w4="Line three. Right side first: fifty times three is one hundred and fifty. total gets one hundred and fifty, an int.",
    w5="Line four. Python works from the inside out. First it looks in the total box, and finds one hundred and fifty. "
       "Then s t r turns that into the string one five zero. Now both sides of the plus are strings, so plus joins them.",
    w6="print shows the joined string: Total: Rs. one hundred and fifty.",
    w7="And look at memory. total is still an int. s t r made a text copy of the number, for the message. "
       "It didn't change what's in the box.",
    # ---- building a full message
    b1="Most messages in the labs mix text and values. Say we want the program to print this: "
       "Sara bought 3 cups of tea.",
    b2="First, split it into pieces. Some pieces come from boxes: the customer, the quantity, and the item. "
       "The rest is text that never changes. We type that part ourselves, in quotes.",
    b3="Now look at the spaces. The spaces around bought, and around cups of, belong to the text pieces. "
       "So they go inside the quotes: space, bought, space.",
    b4="Now write each piece as code. The text pieces go in quotes. customer and item already hold strings, "
       "so they go in as they are. quantity holds an int, so it needs s t r.",
    b5="Join the pieces with plus, and put the whole thing inside print.",
    b6="Let's run it. Line one: customer gets Sara.",
    b7="Line two: item gets tea.",
    b8="Line three: quantity gets three, an int.",
    b9="Line four. Python looks in each box, turns the three into text with s t r, "
       "and joins all five pieces from left to right. Then print shows the result.",
    b10="Sara bought 3 cups of tea, with every space exactly where it should be.",
    # ---- float .0
    f1="One thing to expect when you use s t r on a float. Remember from video one point three: "
       "divide always gives a float.",
    f2="Line one: total gets three hundred.",
    f3="Line two: three hundred divided by two. The answer is one hundred and fifty point zero, "
       "a float, because divide always gives a float.",
    f4="Line three. s t r writes a float the same way the shell shows it, so the point zero stays: "
       "Each pays Rs. one fifty point zero.",
    f5="The same in the shell. s t r of eight point zero is the string eight point zero. "
       "And s t r of forty nine point nine nine is forty nine point nine nine.",
    f6="So when your output shows point zero, it's because the value is a float. "
       "Check whether the lab's sample output shows it too. We'll handle each case in the lab guides.",
    # ---- matching the lab exactly
    m1="Your labs often give you a sample output. And some labs are checked automatically, by a program. "
       "Your output has to match the sample character for character: every space, every capital letter, "
       "every colon and full stop.",
    m2="Here's a line from the calculator task in the Section 2 lab. The user typed nine and four, "
       "and the program prints: The sum of 9 and 4 is 13.",
    m3="Now four attempts. The first one is missing the space before thirteen.",
    m4="The second starts with a small t.",
    m5="The third has a full stop at the end that the sample doesn't have.",
    m6="And the fourth is missing the space after the nine.",
    m7="To a person, these all look fine. To an automatic checker, every one of them is wrong.",
    m8="So build the line from pieces, the same way as before. "
       "Each text piece carries its own spaces: The sum of, with a space at the end. "
       "Space, and, space. And space, is, space.",
    m9="Run it, and compare with the sample, one character at a time.",
    m10="It matches exactly.",
    m11="A good habit: copy the exact wording from the lab sheet, then check every space against the sample, "
        "one at a time.",
    # ---- the class rule
    c1="One more rule, and this one is about marks. Your lab sheets say: write your output the way it was taught in class. "
       "If you use other ways of printing, you get only one third of the marks.",
    c2="You'll see two other ways all over the internet, and A I tools love them. "
       "Here they are, just so you recognise them.",
    c3="The first is called an f string. It has the letter f before the quote, and curly brackets around the variable.",
    c4="The second gives print two things, separated by a comma. print puts a space between them by itself.",
    c5="Both work in Python, and both print exactly the same line. They're not wrong. They're just not the class style.",
    c6="So in this course, always use plus and s t r. That's the version that gets full marks.",
    # ---- print's hints: sep and end
    ph1="print has a calltip too, like the ones you met in video one point four. Type print, and an open bracket.",
    ph2="Read it piece by piece. Star args means print takes any number of values, separated by commas.",
    ph3="sep, a space in quotes, is what print puts between those values. "
        "That's where the comma version got its space.",
    ph4="end is what print writes at the very end. By default it's backslash n, which inside quotes means "
        "a new line. That's why each print starts on a line of its own. You'll meet backslash n again in the next video.",
    ph5="Ignore file, flush, and the description underneath, for now.",
    ph6="Finish the line, and add a second print. The calltip closes at the closing bracket. Run it.",
    ph7="Two prints, two lines. The first print ended with a new line.",
    ph8="Now give end an empty string: comma, end equals, and two quotes with nothing between them. Run it again.",
    ph9="Total: Rs. one fifty, on one line. The first print ended with nothing, so the second carried on. "
        "The space before R s came from the second print's quotes.",
    ph10="And print with nothing in the brackets has no values, so it writes just its end, a new line. "
         "That gives you an empty line.",
    ph11="Lab checks compare your output exactly, so every line ending counts, just like every space. "
         "end is allowed in your labs. Commas, sep and f strings still lose marks.",
    # ---- bug hunt
    bh1="Bug hunt. This program should match the sample output on the right. Let's run it.",
    bh2="No error message. But compare the second line with the sample, character by character. "
        "Price, colon, space, R s, full stop. Then the sample has a space, before one twenty. Ours doesn't.",
    bh3="The bug is inside the quotes on line four. The text ends straight after the full stop, "
        "and s t r never adds a space. The fix: put a space before the closing quote.",
    bh4="Run it again. Now it matches, character for character.",
    bh5="Second bug. Same program, but something is missing on line four. Try to spot it before we run it.",
    bh6="Line three works, because item is a string. Line four stops, with the TypeError from the last video: "
        "can only concatenate s t r, not int, to s t r.",
    bh7="price holds an int, and plus can't join it to text. Wrap it in s t r, and run again.",
    bh8="Notice that line three never needed s t r. item is already a string. Only numbers need s t r.",
    # ---- predict
    p1="Your turn. Dry run this program, and write down exactly what the shell shows. "
       "Every space and every full stop counts.",
    p2="Pause the video now.",
    p3="Let's check. Line one: item gets Samosa.",
    p4="Line two: price gets thirty.",
    p5="Line three: quantity gets four.",
    p6="Line four: thirty times four. total gets one hundred and twenty.",
    p7="Line five: Samosa, plus space x, plus the string four. Samosa x4. "
       "There's no space between the x and the four, because there's no space in the quotes.",
    p8="Line six: Total colon, plus space R s dot space, plus one two zero. Two text pieces, joined: "
       "Total: Rs. 120, with the space coming from the second piece.",
    p9="Line seven: one hundred and twenty divided by two. Divide always gives a float: sixty point zero.",
    p10="Line eight: Share: Rs. sixty point zero. s t r keeps the point zero.",
    p11="Samosa x4. Total: Rs. 120. Share: Rs. 60.0. If you got the point zero, well done.",
    # ---- recap
    rc1="Let's recap. s t r turns a number into a string, so it can be joined onto text with plus. "
        "It doesn't change the box.",
    rc2="To build a message: split it into pieces, put the fixed text in quotes, with its spaces inside the quotes, "
        "wrap numbers in s t r, and join it all with plus.",
    rc3="s t r of a float keeps its decimal point, so a float like one fifty point zero prints as one fifty point zero.",
    rc4="Match the lab's sample output character for character. And use plus with s t r: "
        "f strings and commas only get one third of the marks.",
    rc4b="end equals empty quotes keeps the next print on the same line, and it's allowed. "
         "print with empty brackets gives an empty line.",
    rc5="So far, every value has been written in the code. In the next video, your program will ask the user, with input.",
)

CAP = dict(
    w6="print shows the joined string: Total: Rs. 150.",
    f4="Line three. str writes a float the same way the shell shows it, so the .0 stays: Each pays Rs. 150.0.",
    p10="Line eight: Share: Rs. 60.0. str keeps the .0.",
    c2="You'll see two other ways all over the internet, and AI tools love them. "
       "Here they are, just so you recognise them.",
    c3="The first is called an f-string. It has the letter f before the quote, and curly brackets around the variable.",
    rc4="Match the lab's sample output character for character. And use + with str(): "
        "f-strings and commas only get one third of the marks.",
    rc4b="end='' keeps the next print on the same line, and it's allowed. "
         "print() with empty brackets gives an empty line.",
    ph1="print has a calltip too, like the ones you met in video 1.4. Type print, and an open bracket.",
    ph2="Read it piece by piece. *args means print takes any number of values, separated by commas.",
    ph3="sep=' ' is what print puts between those values. That's where the comma version got its space.",
    ph4="end is what print writes at the very end. By default it's \\n, which inside quotes means "
        "a new line. That's why each print starts on a line of its own. You'll meet \\n again in the next video.",
    ph8="Now give end an empty string: comma, end=, and two quotes with nothing between them. Run it again.",
    ph9="Total: Rs. 150, on one line. The first print ended with nothing, so the second carried on. "
        "The space before Rs came from the second print's quotes.",
    ph10="And print() with nothing in the brackets has no values, so it writes just its end, a new line. "
         "That gives you an empty line.",
    ph11="Lab checks compare your output exactly, so every line ending counts, just like every space. "
         "end is allowed in your labs. Commas, sep and f-strings still lose marks.",
)

BILL = """price = 50
quantity = 3
total = price * quantity
print('Total: Rs. ' + str(total))
"""
MESSAGE = """customer = 'Sara'
item = 'tea'
quantity = 3
print(customer + ' bought ' + str(quantity) + ' cups of ' + item)
"""
SPLIT = """total = 300
each = total / 2
print('Each pays Rs. ' + str(each))
"""
SUM = """first_number = 9
second_number = 4
total = first_number + second_number
print('The sum of ' + str(first_number) + ' and ' + str(second_number) + ' is ' + str(total))
"""
BUG1 = """item = 'Coffee'
price = 120
print('Item: ' + item)
print('Price: Rs.' + str(price))
"""
FIX1 = BUG1.replace("'Price: Rs.'", "'Price: Rs. '")
BUG2 = FIX1.replace("+ str(price))", "+ price)")
PRINT_TIP = "(*args, sep=' ', end='\\n', file=None, flush=False)\nPrints the values to a stream, or to sys.stdout by default."   # get_argspec(print)
TWO_LINES = """print('Total:')
print(' Rs. 150')
"""
ONE_LINE = TWO_LINES.replace("print('Total:')", "print('Total:', end='')")
PREDICT = """item = 'Samosa'
price = 30
quantity = 4
total = price * quantity
print(item + ' x' + str(quantity))
print('Total:' + ' Rs. ' + str(total))
share = total / 2
print('Share: Rs. ' + str(share))
"""


class PrintingClassWay(CourseScene):
    def voice(self, text, tail=0.25, caption=None):
        for k, v in N.items():          # hand-written subtitles where the voice reads numbers as words
            if v == text and k in CAP:
                caption = caption or CAP[k]
        return super().voice(text, tail, caption)

    def construct(self):
        for title, part in [("Intro", self.intro), ("str(): a number as text", self.str_fn),
                            ("Joining a number onto a message", self.bill),
                            ("Building a full message", self.message),
                            ("str() of a float keeps the .0", self.float_zero),
                            ("Matching the lab's output exactly", self.matching),
                            ("The class rule: + and str()", self.class_rule),
                            ("print's hints: sep and end", self.print_hints),
                            ("Bug hunt", self.bug_hunt),
                            ("Predict the output", self.predict), ("Recap", self.recap)]:
            self.chapter(title)
            part()

    # ------------------------------------------------------------------ intro
    def intro(self):
        card = title_card("UNIT 1 · VIDEO 6", "Printing results the class way", "str(), spaces, and matching the lab exactly")
        with self.voice(N["intro"]):
            self.play(FadeIn(card, shift=UP * 0.3), run_time=1.2)
        self.say(N["intro2"])
        self.play(FadeOut(card))

    # ------------------------------------------------------------------ str()
    def str_fn(self):
        bad = code_chip("'Total: ' + total", 44).move_to(UP * 2.3)
        why = VGroup(type_pill("str", 1.5).next_to(bad[1][0:9], DOWN, buff=0.3),
                     type_pill("int", 1.5).next_to(bad[1][-5:], DOWN, buff=0.3))
        err = caption("TypeError", 30, RED).next_to(bad, RIGHT, buff=0.5)
        with self.voice(N["s1"]):
            self.play(FadeIn(bad))
            self.play(FadeIn(why))
            self.play(FadeIn(err))
        sh = IdleShell(width=9, rows=4, font_size=30, menu=True).move_to(DOWN * 1.2)
        with self.voice(N["s2"]):
            self.play(FadeIn(sh))
            sh.ask(self, "str(150)", "'150'")
        with self.voice(N["s3"]):
            self.play(Circumscribe(sh.content[-1], color=TYPE_COL["str"], buff=0.06))
            sh.ask(self, "type(str(150))", "<class 'str'>")
        good = code_chip("'Total: ' + str(total)", 44).move_to(bad)
        with self.voice(N["s4"]):
            self.play(FadeOut(VGroup(why, err)), ReplacementTransform(bad, good))
            self.play(Create(sp := SurroundingRectangle(good[1][-10:], color=TYPE_COL["str"], buff=0.06)))
            ok = caption("✓ both sides are strings", 28, TYPE_COL["str"]).next_to(good, DOWN, buff=0.3)
            self.play(FadeIn(ok))
        self.clear(good, sp, ok, sh, sh.content)

    # ------------------------------------------------------------------ bill
    def bill(self):
        ed, mem, sh, wt = self.layout(BILL, "bill.py", ed_w=7.5, ed_fs=22, min_lines=4, rows=4, mem_h=2.6,
                                      label_w=2.1, box_w=1.8)
        steps = trace(BILL)
        with self.voice(N["w1"]):
            self.play(FadeIn(ed), FadeIn(mem), FadeIn(sh))
        sh.restart(self, "bill.py")
        wt.step(steps[0], say=N["w2"])
        wt.step(steps[1], say=N["w3"])
        wt.step(steps[2], say=N["w4"])
        lad = Ladder(["'Total: Rs. ' + str(total)", "'Total: Rs. ' + str(150)", "'Total: Rs. ' + '150'",
                      "'Total: Rs. 150'"], ["look in the box", "str() makes text", "join"], fs=24, buff=0.42)
        lad.next_to(ed, DOWN, buff=0.35)
        with self.voice(N["w5"]):
            self.play(ed.point_to(4), run_time=0.8)
            look = SurroundingRectangle(mem.box("total"), color=ACCENT, buff=0.05)
            self.play(lad.first())
            self.play(Create(look), run_time=0.5)
            lad.reveal(self, 1)
            self.play(FadeOut(look), run_time=0.3)
            self.wait(0.4)
            lad.reveal(self, 2)
            self.wait(0.4)
            lad.reveal(self, 3)
        wt.step(steps[3], say=N["w6"])
        with self.voice(N["w7"]):
            self.play(Circumscribe(mem.row("total"), color=TYPE_COL["int"], buff=0.06), run_time=1.5)
            self.play(Circumscribe(mem.tag("total"), color=ACCENT, buff=0.05))
        self.play(ed.clear_pointer())
        self.clear(ed, mem, sh, sh.content, mem.contents(), lad)

    # ------------------------------------------------------------------ building a message
    def message(self):
        target = "Sara bought 3 cups of tea"
        line = out_line(target, fs=44).move_to(UP * 2.4)
        with self.voice(N["b1"]):
            self.play(FadeIn(line, shift=DOWN * 0.2))
        pieces = [(0, 4, "box", "customer"), (4, 12, "text", "' bought '"), (12, 13, "box", "str(quantity)"),
                  (13, 22, "text", "' cups of '"), (22, 25, "box", "item")]
        col = {"box": ACCENT, "text": TYPE_COL["str"]}
        boxes = VGroup(*[col_box(line, a, b, col[k]) for a, b, k, _ in pieces])
        key = VGroup(caption("from a box", 26, ACCENT), caption("typed text, in quotes", 26, TYPE_COL["str"])
                     ).arrange(RIGHT, buff=1.2).next_to(line, DOWN, buff=0.5)
        with self.voice(N["b2"]):
            for i in (0, 2, 4):
                self.play(Create(boxes[i]), run_time=0.6)
            self.play(FadeIn(key[0]))
            self.wait(0.6)
            for i in (1, 3):
                self.play(Create(boxes[i]), run_time=0.6)
            self.play(FadeIn(key[1]))
        with self.voice(N["b3"]):
            dots = VGroup(*[col_box(line, c, c + 1, WHITE).set_stroke(width=0).set_fill(TYPE_COL["str"], 0.45)
                            for c in (4, 11, 13, 21)])
            self.play(FadeIn(dots), run_time=0.8)
            self.play(Circumscribe(boxes[1], color=TYPE_COL["str"], buff=0.06),
                      Circumscribe(boxes[3], color=TYPE_COL["str"], buff=0.06), run_time=1.2)
        # code pieces, one under each output piece
        chips = VGroup()
        for a, b, kind, code in pieces:
            c = code_chip(code, 26)
            c.move_to([(line.col_center(a)[0] + line.col_center(b - 1)[0]) / 2, 0.6, 0])
            chips.add(c)
        # keep them from overlapping: spread evenly but in order
        chips.arrange(RIGHT, buff=0.35).move_to(UP * 0.5)
        links = VGroup(*[Line(boxes[i].get_bottom(), chips[i].get_top(), color=col[pieces[i][2]], stroke_width=2)
                         for i in range(5)])
        with self.voice(N["b4"]):
            self.play(FadeOut(key))
            for i in (1, 3, 0, 4, 2):
                self.play(Create(links[i]), FadeIn(chips[i], shift=DOWN * 0.15), run_time=0.7)
                self.wait(0.35)
            self.play(Circumscribe(chips[2], color=ACCENT, buff=0.06))
        full = code_chip("print(customer + ' bought ' + str(quantity) + ' cups of ' + item)", 26).move_to(DOWN * 1.2)
        with self.voice(N["b5"]):
            self.play(FadeIn(full, shift=UP * 0.2))
            self.wait(1)
        self.clear(line, boxes, dots, chips, links, full)

        ed, mem, sh, wt = self.layout(MESSAGE, "message.py", kind="stack", ed_fs=22, min_lines=4, rows=4,
                                      mem_h=2.9, label_w=2.1, box_w=2.0)
        steps = trace(MESSAGE)
        self.play(FadeIn(ed), FadeIn(mem), FadeIn(sh))
        sh.restart(self, "message.py")
        wt.step(steps[0], say=N["b6"])
        wt.step(steps[1], say=N["b7"])
        wt.step(steps[2], say=N["b8"])
        wt.step(steps[3], say=N["b9"])
        with self.voice(N["b10"]):
            self.play(ed.clear_pointer())
            self.play(Circumscribe(sh.content[-1], color=ACCENT, buff=0.06))
        self.clear(ed, mem, sh, sh.content, mem.contents())

    # ------------------------------------------------------------------ float .0
    def float_zero(self):
        ed, mem, sh, wt = self.layout(SPLIT, "split.py", ed_w=7.5, ed_fs=22, min_lines=4, rows=4, mem_h=2.0,
                                      label_w=1.6, box_w=2.0)
        steps = trace(SPLIT)
        with self.voice(N["f1"]):
            self.play(FadeIn(ed), FadeIn(mem), FadeIn(sh))
        sh.restart(self, "split.py")
        wt.step(steps[0], say=N["f2"])
        wt.step(steps[1], say=N["f3"])
        wt.step(steps[2], say=N["f4"])
        self.play(ed.clear_pointer())
        sh2 = IdleShell(width=7.0, rows=5, font_size=26, menu=True).next_to(ed, DOWN, buff=0.4).align_to(ed.frame, LEFT)
        with self.voice(N["f5"]):
            self.play(FadeIn(sh2))
            sh2.ask(self, "str(8.0)", "'8.0'")
            sh2.ask(self, "str(49.99)", "'49.99'")
        with self.voice(N["f6"]):
            self.play(Circumscribe(sh.content[-1], color=TYPE_COL["float"], buff=0.06))
            self.play(Circumscribe(mem.tag("each"), color=ACCENT, buff=0.05))
        self.clear(ed, mem, sh, sh.content, mem.contents(), sh2, sh2.content)

    # ------------------------------------------------------------------ matching exactly
    def matching(self):
        head = caption("Match the sample, character for character", 36, ACCENT).to_edge(UP, buff=0.45)
        with self.voice(N["m1"]):
            self.play(FadeIn(head))
            chars = VGroup(*[caption(t, 28, INK) for t in ("spaces", "capitals", "colons", "full stops")]
                           ).arrange(RIGHT, buff=0.8).next_to(head, DOWN, buff=0.5)
            self.play(LaggedStart(*[FadeIn(c, shift=UP * 0.2) for c in chars], lag_ratio=0.5), run_time=2)
        sample_txt = "The sum of 9 and 4 is 13"
        W = 7.6
        sample = out_line(sample_txt, fs=32, width=W, label="Sample:", label_w=1.9)
        sample.next_to(chars, DOWN, buff=0.55)
        src = caption("S2 Lab 9 · Simple Calculator (inputs 9 and 4)", 22, MUTED).next_to(sample.strip, UP, buff=0.12)
        src.align_to(sample.strip, LEFT)
        with self.voice(N["m2"]):
            self.play(FadeIn(sample), FadeIn(src))
        tries = [("The sum of 9 and 4 is13", (19, 23), "m3"), ("the sum of 9 and 4 is 13", (0, 1), "m4"),
                 ("The sum of 9 and 4 is 13.", (24, 25), "m5"), ("The sum of 9and 4 is 13", (11, 15), "m6")]
        lines = VGroup()
        prev = sample
        for text, (a, b), key in tries:
            ln = out_line(text, fs=32, width=W, label="Yours:", label_w=1.9)
            ln.next_to(prev, DOWN, buff=0.22)
            ln.shift(RIGHT * (sample.strip.get_left()[0] - ln.strip.get_left()[0]))
            lines.add(ln)
            prev = ln
            mark = col_box(ln, a, b, RED)
            cross = Text("✗", font=UI, font_size=34, color=RED).next_to(ln.strip, RIGHT, buff=0.3)
            with self.voice(N[key]):
                self.play(FadeIn(ln, shift=RIGHT * 0.2))
                self.play(Create(mark), FadeIn(cross))
            ln.add(mark, cross)
        with self.voice(N["m7"]):
            self.play(Circumscribe(lines, color=RED, buff=0.1), run_time=1.5)
        self.clear(head, chars, sample, src, lines)

        ed = IdleEditor(SUM, "calculator.py", width=13.3, font_size=17, menu=True, min_lines=4).to_edge(UP, buff=0.35)
        with self.voice(N["m8"]):
            self.play(FadeIn(ed))
            for text in ("'The sum of '", "' and '", "' is '"):
                sp = ed.span_of(4, text, color=TYPE_COL["str"])
                self.play(Create(sp), run_time=0.6)
                self.wait(0.8)
                self.play(FadeOut(sp), run_time=0.3)
        sh = IdleShell(width=8.0, rows=3, font_size=24, menu=True).next_to(ed, DOWN, buff=0.35)
        wt = Walkthrough(self, ed, None, sh)
        with self.voice(N["m9"]):
            self.play(FadeIn(sh))
            sh.restart(self, "calculator.py")
            for st in trace(SUM):
                wt.step(st, pause=0.15)
            self.play(ed.clear_pointer())
        sample = out_line(sample_txt, fs=32, width=W, label="Sample:", label_w=1.9).next_to(sh, DOWN, buff=0.35)
        yours = out_line(sh_text := trace(SUM)[-1].output[0][1].rstrip("\n"), fs=32, width=W, label="Yours:",
                         label_w=1.9).next_to(sample, DOWN, buff=0.2)
        yours.shift(RIGHT * (sample.strip.get_left()[0] - yours.strip.get_left()[0]))
        tick = Text("✓", font=UI, font_size=40, color=TYPE_COL["str"]).next_to(VGroup(sample.strip, yours.strip), RIGHT, buff=0.4)
        with self.voice(N["m10"]):
            self.play(FadeIn(sample))
            self.play(FadeIn(yours[0]), FadeIn(yours[2]), run_time=0.5)    # strip first, so it sits under the glyphs
            self.play(TransformFromCopy(sh.content[-1], yours[1]))
            self.play(FadeIn(tick, scale=1.4))
        with self.voice(N["m11"]):
            self.wait(1)
        self.clear(ed, sh, sh.content, sample, yours, tick)

    # ------------------------------------------------------------------ class rule
    def class_rule(self):
        sheet = RoundedRectangle(corner_radius=0.12, width=11.4, height=2.2, fill_color="#fbf6e6", fill_opacity=1,
                                 stroke_color="#c9bf9f", stroke_width=2).move_to(UP * 1.6)
        ink = "#3a3020"
        lines = VGroup(Text("Lab sheet:  write code the way you were taught in class.", font=UI, font_size=26, color=ink),
                       Text("Alternative syntax for output  →  partial marks only (1/3 of full marks)", font=UI,
                            font_size=26, color=ink)).arrange(DOWN, buff=0.35, aligned_edge=LEFT).move_to(sheet)
        with self.voice(N["c1"]):
            self.play(FadeIn(sheet), FadeIn(lines[0]))
            self.play(FadeIn(lines[1]))
            self.play(Circumscribe(lines[1][-32:], color=RED, buff=0.08), run_time=1.2)
        self.play(FadeOut(VGroup(sheet, lines)))
        sh = IdleShell(width=10.5, rows=6, font_size=28, menu=True).move_to(UP * 0.9)
        with self.voice(N["c2"]):
            self.play(FadeIn(sh))
            sh.ask(self, "total = 150")
        with self.voice(N["c3"]):
            sh.ask(self, "print(f'Total: Rs. {total}')", "Total: Rs. 150")
        with self.voice(N["c4"]):
            sh.ask(self, "print('Total: Rs.', total)", "Total: Rs. 150")
        with self.voice(N["c5"]):
            self.play(Circumscribe(sh.content[-4], color=ACCENT, buff=0.06),     # pieces: >>>, code, output
                      Circumscribe(sh.content[-1], color=ACCENT, buff=0.06), run_time=1.5)
        self.play(FadeOut(VGroup(sh, sh.content)))
        rows = VGroup(
            VGroup(code_chip("print(f'Total: Rs. {total}')", 30), caption("works, but 1/3 marks", 28, RED)),
            VGroup(code_chip("print('Total: Rs.', total)", 30), caption("works, but 1/3 marks", 28, RED)),
            VGroup(code_chip("print('Total: Rs. ' + str(total))", 30), caption("class style: full marks", 28, TYPE_COL["str"])),
        )
        for r in rows:
            r.arrange(RIGHT, buff=0.5)
        rows.arrange(DOWN, buff=0.5, aligned_edge=LEFT).move_to(ORIGIN)
        with self.voice(N["c6"]):
            self.play(FadeIn(rows[0]), FadeIn(rows[1]))
            self.play(rows[0].animate.set_opacity(0.45), rows[1].animate.set_opacity(0.45))
            self.play(FadeIn(rows[2], shift=UP * 0.2))
            self.play(Circumscribe(rows[2], color=TYPE_COL["str"], buff=0.1))
        self.clear(rows)

    # ------------------------------------------------------------------ print's calltip: sep and end
    def print_hints(self):
        """The calltip after 'print(' (idlelib.calltip.get_argspec(print) == PRINT_TIP), read part by part; then end=''
        keeping the next print on the same line, and print() giving an empty line (all run in the venv's 3.12)."""
        head = caption("print's hints: sep and end", 36, ACCENT).to_edge(UP, buff=0.35)
        ed = IdleEditor(TWO_LINES, "receipt.py", width=9.6, font_size=24, menu=True, min_lines=3)
        ed.next_to(head, DOWN, buff=0.3).to_edge(LEFT, buff=0.5)
        for n in (1, 2):
            edit_line(self, ed, n, "")
        sh = IdleShell(width=9.6, rows=6, font_size=22, menu=True).next_to(ed, DOWN, buff=0.3).align_to(ed, LEFT)
        with self.voice(N["ph1"]):
            self.play(FadeIn(head), FadeIn(ed), FadeIn(sh))
            type_in_line(self, ed, 1, "print(")
            tip = calltip(ed, 1, 5, PRINT_TIP)
            self.wait(0.3)
            self.play(FadeIn(tip), run_time=0.3)
        with self.voice(N["ph2"], caption=CAP["ph2"]):
            r = tip.part(0, "*args")
            self.play(Create(r))
        with self.voice(N["ph3"], caption=CAP["ph3"]):
            self.play(Transform(r, tip.part(0, "sep=' '")))
            self.wait(0.5)
        with self.voice(N["ph4"], caption=CAP["ph4"]):
            self.play(Transform(r, tip.part(0, "end='\\n'")))
        with self.voice(N["ph5"]):
            self.play(Transform(r, tip.part(0, "file=None, flush=False")))
            self.wait(0.7)
            self.play(Transform(r, tip.cols(1, 0, len(tip.src[1]))))
        self.play(FadeOut(r))
        with self.voice(N["ph6"]):
            type_in_line(self, ed, 1, "'Total:'")
            type_in_line(self, ed, 1, ")")
            self.remove(tip)
            self.wait(0.5)
            type_in_line(self, ed, 2, "print(")
            tip2 = calltip(ed, 2, 5, PRINT_TIP)
            self.add(tip2)
            type_in_line(self, ed, 2, "' Rs. 150')")
            self.remove(tip2)
            self.wait(0.4)
            f5 = key_cap("F5", 30).next_to(ed, RIGHT, buff=0.35).align_to(ed, UP).shift(DOWN * 0.6)
            self.play(FadeIn(f5), run_time=0.4)
            press(self, f5)
        wt = Walkthrough(self, ed, None, sh)
        sh.restart(self, "receipt.py")          # run before ph7 speaks about the output
        for st in trace(TWO_LINES):
            wt.step(st, pause=0.3)
        self.play(ed.clear_pointer())
        with self.voice(N["ph7"]):
            self.play(Circumscribe(VGroup(*sh.content[-2:]), color=ACCENT, buff=0.06))
        with self.voice(N["ph8"], caption=CAP["ph8"]):
            backspace_line(self, ed, 1, 1)
            type_in_line(self, ed, 1, ", end='')")
            sp = ed.span_of(1, "end=''")
            self.play(Create(sp))
            self.wait(0.6)
            press(self, f5)
            self.play(FadeOut(sp), run_time=0.3)
        sh.restart(self, "receipt.py")          # run before ph9 reads the output
        for st in trace(ONE_LINE):
            wt.step(st, pause=0.3)
        self.play(ed.clear_pointer())
        with self.voice(N["ph9"], caption=CAP["ph9"]):
            self.play(Circumscribe(sh.content[-1], color=ACCENT, buff=0.06))
        with self.voice(N["ph10"], caption=CAP["ph10"]):
            sh.ask(self, "print()", "")
            sh.prompt(self)
            gap = SurroundingRectangle(Line(sh.anchor(sh.row - 1), sh.anchor(sh.row - 1) + RIGHT * 2.5),
                                       color=ACCENT, buff=0.12)
            self.play(Create(gap))
            self.wait(0.6)
        with self.voice(N["ph11"], caption=CAP["ph11"]):
            self.play(FadeOut(gap))
            rows = VGroup(
                VGroup(code_chip("end=''", 24), caption("allowed: keeps the next print on the same line", 24, TYPE_COL["str"])),
                VGroup(code_chip("print()", 24), caption("an empty line", 24, INK)),
                VGroup(caption("commas, sep, f-strings:", 24, INK), caption("1/3 marks", 24, RED)),
            )
            for row in rows:
                row.arrange(RIGHT, buff=0.25)
            rows.arrange(DOWN, buff=0.3, aligned_edge=LEFT).next_to(head, DOWN, buff=0.5).align_to(sh, LEFT)
            self.play(FadeOut(ed), FadeOut(f5))
            self.play(LaggedStart(*[FadeIn(row, shift=RIGHT * 0.2) for row in rows], lag_ratio=0.5), run_time=1.8)
        self.clear(head, sh, sh.content, rows)

    # ------------------------------------------------------------------ bug hunt
    def bug_hunt(self):
        ed, mem, sh, wt = self.layout(BUG1, "coffee.py", kind="wide", ed_w=7.2, ed_fs=22, min_lines=4, rows=5,
                                      mem_h=1.6, label_w=1.5, box_w=2.0, mem_fs=22)
        mem.row_h = 0.5
        smp = VGroup(out_line("Item: Coffee", fs=24, width=4.4), out_line("Price: Rs. 120", fs=24, width=4.4)
                     ).arrange(DOWN, buff=0.08)
        smp_lab = caption("Sample output", 22, MUTED)
        sample = VGroup(smp_lab, smp).arrange(DOWN, buff=0.15, aligned_edge=LEFT)
        sample.next_to(mem, DOWN, buff=0.25).align_to(mem, LEFT)
        steps = trace(BUG1)
        with self.voice(N["bh1"]):
            self.play(FadeIn(ed), FadeIn(mem), FadeIn(sh), FadeIn(sample))
            sh.restart(self, "coffee.py")
            for st in steps:
                wt.step(st, pause=0.15)
            self.play(ed.clear_pointer())
        with self.voice(N["bh2"]):
            got = sh.content[-1]
            self.play(Circumscribe(got, color=RED, buff=0.05), Circumscribe(smp[1], color=ACCENT, buff=0.05), run_time=1.5)
            self.wait(1.5)
            gap = col_box(smp[1], 10, 11, ACCENT)
            self.play(Create(gap))
        with self.voice(N["bh3"]):
            sp = ed.span_of(4, "'Price: Rs.'", color=RED)
            self.play(Create(sp))
            self.wait(1.2)
            self.play(FadeOut(sp))
            ed.replace_line(self, 4, FIX1.split("\n")[3])
        with self.voice(N["bh4"]):
            self.play(sh.reset(), mem.reset(), FadeOut(gap))
            sh.restart(self, "coffee.py")
            for st in trace(FIX1):
                wt.step(st, pause=0.1)
            self.play(ed.clear_pointer())
            tick = Text("✓", font=UI, font_size=36, color=TYPE_COL["str"]).next_to(smp, RIGHT, buff=0.25)
            self.play(FadeIn(tick, scale=1.4))
        self.clear(ed, mem, sh, sh.content, mem.contents(), sample, tick)

        ed, mem, sh, wt = self.layout(BUG2, "coffee.py", kind="wide", ed_w=7.2, ed_fs=22, min_lines=4, rows=7,
                                      mem_h=1.95, label_w=1.5, box_w=2.0, mem_fs=22)
        mem.row_h = 0.5
        steps = trace(BUG2, path="C:/DISC112 Labs/coffee.py")
        with self.voice(N["bh5"]):
            self.play(FadeIn(ed), FadeIn(mem), FadeIn(sh))
            self.wait(2.5)
        with self.voice(N["bh6"]):
            sh.restart(self, "coffee.py")
            for st in steps:
                wt.step(st, pause=0.1)
            self.play(Circumscribe(sh.content[-1], color=ACCENT, buff=0.05), run_time=1.2)
        with self.voice(N["bh7"]):
            self.play(Circumscribe(mem.tag("price"), color=ACCENT, buff=0.05))
            self.play(ed.clear_pointer())
            ed.replace_line(self, 4, FIX1.split("\n")[3])
            self.play(sh.reset(), mem.reset())
            sh.restart(self, "coffee.py")
            for st in trace(FIX1):
                wt.step(st, pause=0.1)
            self.play(ed.clear_pointer())
        with self.voice(N["bh8"]):
            a = ed.span_of(3, "item", occurrence=0, color=TYPE_COL["str"])
            b = ed.span_of(4, "str(price)", color=TYPE_COL["int"])
            self.play(Create(a), Circumscribe(mem.tag("item"), color=ACCENT, buff=0.05))
            self.play(Create(b), Circumscribe(mem.tag("price"), color=ACCENT, buff=0.05))
        self.clear(ed, mem, sh, sh.content, mem.contents(), a, b)

    # ------------------------------------------------------------------ predict
    def predict(self):
        head = caption("Predict the output", 40, ACCENT).to_edge(UP, buff=0.45)
        ed = IdleEditor(PREDICT, "predict.py", width=9.4, font_size=26, menu=True).move_to(UP * 0.1)
        with self.voice(N["p1"]):
            self.play(FadeIn(head))
            self.play(FadeIn(ed))
        self.predict_pause(ed, N["p2"])
        self.play(FadeOut(head))
        ed2, mem, sh, wt = self.layout(PREDICT, "predict.py", ed_w=7.5, ed_fs=22, mem_h=3.75, rows=4,
                                       label_w=2.0, box_w=2.0, min_lines=8)
        self.play(ReplacementTransform(ed, ed2), FadeIn(mem), FadeIn(sh))
        sh.restart(self, "predict.py")
        steps = trace(PREDICT)
        keys = ("p3", "p4", "p5", "p6", "p7", "p8", "p9", "p10")
        for st, key in zip(steps, keys):
            wt.step(st, say=N[key], pause=0.4)
        with self.voice(N["p11"]):
            self.play(ed2.clear_pointer())
            self.play(Circumscribe(VGroup(*sh.content[-3:]), color=ACCENT, buff=0.08))
        self.wait(0.6)
        self.clear(ed2, mem, sh, sh.content, mem.contents())

    # ------------------------------------------------------------------ recap
    def recap(self):
        head = caption("Recap", 40, ACCENT).to_edge(UP, buff=0.5)
        rows = [
            VGroup(code_chip("str(150)", 26), caption("→", 28, MUTED), code_chip("'150'", 26),
                   caption("a text copy; the box doesn't change", 28)),
            VGroup(code_chip("customer + ' bought ' + str(quantity)", 26), caption("pieces joined with +", 28)),
            VGroup(caption("Spaces go inside the quotes", 28)),
            VGroup(code_chip("str(150.0)", 26), caption("→", 28, MUTED), code_chip("'150.0'", 26),
                   caption("a float keeps its .0", 28)),
            VGroup(caption("Match the sample output character for character", 28)),
            VGroup(code_chip("print('Total: Rs. ' + str(total))", 26), caption("class style", 28, TYPE_COL["str"]),
                   caption("(f-strings, commas: 1/3)", 26, MUTED)),
            VGroup(code_chip("end=''", 26), caption("same line (allowed)", 28), code_chip("print()", 26),
                   caption("an empty line", 28)),
        ]
        for r in rows:
            r.arrange(RIGHT, buff=0.3)
        rows = VGroup(*rows).arrange(DOWN, buff=0.32, aligned_edge=LEFT)
        if rows.width > 12.6:
            rows.scale_to_fit_width(12.6)
        rows.next_to(head, DOWN, buff=0.45)
        self.play(FadeIn(head))
        for key, idx in (("rc1", [0]), ("rc2", [1, 2]), ("rc3", [3]), ("rc4", [4, 5]), ("rc4b", [6])):
            with self.voice(N[key]):
                for i in idx:
                    self.play(FadeIn(rows[i], shift=RIGHT * 0.3), run_time=0.7)
        nxt = caption("Next:  Asking the user: input()", 30, MUTED).to_edge(DOWN, buff=0.5)
        with self.voice(N["rc5"]):
            self.play(FadeIn(nxt))
        self.wait(1.5)
        self.play(FadeOut(VGroup(head, rows, nxt)))


if __name__ == "__main__":   # print the narration as a readable script
    for k, v in N.items():
        print(f"[{k}] {v}\n")
