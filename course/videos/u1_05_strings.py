"""Unit 1 · Video 5 — Strings: text vs numbers.  Builds on: 1.4 (and the first look at types in 1.2).

str in depth: text in quotes; '5' vs 5 (the quotes decide); + joins two strings (no space added);
'5' + '5' is '55'; * repeats a string; type() to check; 'Total: ' + 50 is a TypeError.

Render:  ..\\.venv\\Scripts\\manim -qh u1_05_strings.py Strings
"""
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent.parent))
from engine.idle import *                 # noqa: E402,F403
from engine.tracer import trace           # noqa: E402
from engine.u1_05_helpers import *        # noqa: E402,F403

N = dict(
    # ---- intro
    intro="In video one point two, you met strings: text, inside quotes. In this video, we look at them properly.",
    intro2="You'll see why the quotes matter so much, how to join strings together with plus, "
           "and what happens when you try to join text and a number. "
           "That last one is one of the most common errors in the first labs, so it's worth getting right.",
    # ---- text in quotes
    tx1="A string is text: a row of characters, written between quotes. "
        "Characters means letters, but also spaces, digits, and symbols, like a colon or a full stop.",
    tx2="This string has seven characters. Four letters, one space, and two digits. "
        "The space counts. It's a character, just like the letters.",
    tx3="All of these are strings. A customer. A few words with spaces. A shop sign with digits in it. "
        "And even one digit on its own, like five, in quotes. The type tag is the same for all of them: s t r.",
    tx4="The quotes are not part of the text. They only show Python where the text starts, and where it ends.",
    tx5="In the shell, if you type a string on its own, the shell shows it back with quotes. "
        "That's the shell telling you: this value is a string.",
    tx6="print shows the text itself, so the quotes don't appear. Same string, shown two different ways.",
    # ---- the quotes decide
    q1="Now the most important idea in this video. Five in quotes, and five without quotes, "
       "look almost the same. To Python, they are completely different things.",
    q2="Five without quotes is a number: an int. It's an amount. You can do arithmetic with it, "
       "like you did in the last two videos.",
    q3="Five in quotes is a string. It's one character, the digit five, written down. "
       "Python treats it like any other text, exactly the same as a letter.",
    q4="Python doesn't look at the characters and think: that looks like a number. The quotes decide. "
       "Quotes mean string. Always.",
    q5="Let's see both in memory. Line one: quantity gets five, with no quotes. "
       "Look at the tag: int.",
    q6="Line two: shelf gets five, in quotes. The box shows the quotes, and the tag says s t r.",
    q7="type always tells you the truth. Type of five in quotes: s t r. Type of five: int. "
       "And forty nine point nine nine in quotes is a string too, not a float.",
    q8="Why would anyone keep digits as text? Think of a shelf number, a phone number, or your student ID. "
       "You never do arithmetic with those. And soon you'll see that everything a user types "
       "arrives as a string, digits included.",
    # ---- joining
    j1="With numbers, plus means add. With two strings, plus means join. "
       "Python puts the second string straight after the first, and makes one new, longer string.",
    j2="Tea, plus cup, gives teacup. One string, with the quotes around the whole thing.",
    j3="Joining strings is called concatenation. Your lab sheets use that word a lot, "
       "so remember it: concatenate means join.",
    j4="Let's dry run a program that joins a customer's first name and last name.",
    j5="Line one: first name gets Sara.",
    j6="Line two: last name gets Khan.",
    j7="Line three. Right side first. Python looks in the two boxes, and finds Sara and Khan. "
       "Then plus joins them into one string, and it goes into the customer box.",
    j8="Look closely at what's in the box: Sara Khan, with no space. "
       "Plus never adds a space. It joins exactly the characters that are there, and neither string has a space in it.",
    j9="Line four prints it, with no space.",
    j10="If you want a space, you have to add it yourself, as a string of its own: quote, space, quote. "
        "That's a string with exactly one character in it, a space.",
    j11="Python joins from left to right. Sara, plus the space, gives Sara with a space after it. "
        "Then plus Khan gives Sara Khan.",
    j12="Let's run it again. This time the customer box holds Sara, space, Khan.",
    j13="And the output has its space.",
    j14="You can also put the space inside a string you type. Customer, colon, space, in quotes, "
        "plus the customer, gives Customer: Sara Khan. You'll build messages like this all the time in the next video.",
    # ---- '5' + '5'
    n1="Now put the two ideas together. What does five in quotes, plus five in quotes, give? Have a guess.",
    n2="First, without quotes. Five plus five. These are two numbers, so plus adds them: ten.",
    n3="Now with quotes. These are two strings, so plus joins them. The digit five, then the digit five: "
       "the string five five. Not ten.",
    n4="Python isn't being silly. Plus did exactly what plus does with strings. "
       "It never looks inside to check whether the characters happen to be digits.",
    n5="Remember this one. In video one point seven, you'll ask the user to type numbers, "
       "and Python gives you whatever they typed as strings. Join three of them, five, three and two, "
       "and you get the string five three two, instead of ten. You'll know exactly why.",
    # ---- repeating
    r1="One more operator works with a string: times. A string, times a whole number, "
       "repeats the string that many times. A dash, times twenty, gives one string of twenty dashes.",
    r1b="Print it, and you see the line itself, without the quotes. "
        "This is how you'll make the separator lines in your lab reports, to keep one block of output apart from the next.",
    r2="And five in quotes, times three, gives five five five, not fifteen. "
       "It's text, so it's repeated, not multiplied.",
    # ---- type()
    t1="Whenever a result surprises you, check its type. Python works out what's inside the brackets first, "
       "then tells you the type of the result.",
    t2="Five in quotes plus five in quotes: a string, even though every character in it is a digit. "
       "Five plus five: an int.",
    t3="Checking the type is a habit that will save you many times in the labs.",
    # ---- TypeError
    e1="So plus adds two numbers, and joins two strings. What happens if you give it one of each? "
       "Here's a program that tries to print a total with a message in front of it.",
    e2="Line one: total gets fifty, an int.",
    e3="Line two. Python stops, with a red error message.",
    e4="Read the last line first. TypeError: can only concatenate s t r, not int, to s t r. "
       "Concatenate means join. Python can only join a string to another string, and here it was given an int.",
    e5="The lines above it say where it happened: line two of bill dot py. "
       "And under that, the code that failed: the print, with the plus in it.",
    e6="Python won't guess what you meant. Did you want to add, or to join? It can't tell, so it stops.",
    e7="For now, just recognise this one: can only concatenate s t r means you tried to join text and a number with plus. "
       "You'll learn to read every part of an error message in video one point nine. "
       "And the fix is the very first thing in the next video.",
    # ---- predict
    p1="Your turn. Dry run this program on paper. Keep track of memory, and write down exactly what the shell shows. "
       "Watch the quotes, and watch the spaces.",
    p2="Pause the video now.",
    p3="Let's check. Line one: brand gets Tea.",
    p4="Line two: shelf gets twelve, in quotes. So it's the string one two, not the number twelve.",
    p5="Line three: row gets three, in quotes. Another string.",
    p6="Line four. Tea, plus a space, plus House. Joined from left to right: Tea House, with a space, because we added one.",
    p7="Line five: shelf plus row. Both are strings, so plus joins them: one, two, three. Not fifteen.",
    p8="Line six prints sign: Tea House.",
    p9="Line seven prints spot: one two three.",
    p10="Tea House, and one two three. If you said fifteen, look again at the quotes on lines two and three.",
    # ---- recap
    rc1="Let's recap. A string is text between quotes. The quotes decide the type: "
        "five in quotes is a string, and five without quotes is an int.",
    rc2="Plus on two strings joins them, exactly as they are. That's called concatenation. "
        "It never adds a space, so you add the spaces yourself.",
    rc3="So five in quotes plus five in quotes is five five, not ten. And a string times a whole number repeats it.",
    rc4="When you're not sure, check with type. And plus with a string and a number gives a TypeError: "
        "Python won't join text and a number.",
    rc5="In the next video, you'll fix that error, and learn to print results the way your labs expect.",
)

JOIN = """first_name = 'Sara'
last_name = 'Khan'
customer = first_name + last_name
print(customer)
"""
JOIN_FIX = JOIN.replace("first_name + last_name", "first_name + ' ' + last_name")
TWO = """quantity = 5
shelf = '5'
"""
BUG = """total = 50
print('Total: ' + total)
"""
PREDICT = """brand = 'Tea'
shelf = '12'
row = '3'
sign = brand + ' ' + 'House'
spot = shelf + row
print(sign)
print(spot)
"""


class Strings(CourseScene):
    def construct(self):
        for title, part in [("Intro", self.intro), ("Text in quotes", self.text_in_quotes),
                            ("'5' or 5? The quotes decide", self.quotes_decide),
                            ("Joining strings with +", self.joining),
                            ("'5' + '5' is not 10", self.five_plus_five),
                            ("Repeating a string with *", self.repeating),
                            ("Checking with type()", self.checking),
                            ("Text + a number: TypeError", self.type_error),
                            ("Predict the output", self.predict), ("Recap", self.recap)]:
            self.chapter(title)
            part()

    # A waiting IDLE shell always shows '>>> '. These two keep the plain shells honest:
    # the prompt appears with the window, and after each answer the next prompt appears.
    def open_shell(self, sh):
        self.play(FadeIn(sh))
        sh.prompt(self)

    def run_file(self, sh, filename):
        """F5 from a shell that is waiting at '>>> ': IDLE leaves that prompt line and prints RESTART below it."""
        if not len(sh.content):
            sh.prompt(self)
        if sh.col > 0:              # RESTART goes on its own line, below the '>>> '
            sh.write(self, "\n", "in")
        sh.restart(self, filename)

    def type_at(self, sh, code, result=None):
        """Type `code` at the prompt that is already showing; print `result`; show the next prompt.
        Returns the glyphs of the result line (or of the typed line if there is no result)."""
        sh.write(self, code + "\n", "in")
        shown = sh.last_written()
        if result is not None:
            sh.write(self, result + "\n", "out", run_time=0.5)
            shown = sh.last_written()
        sh.prompt(self)
        return shown

    # ------------------------------------------------------------------ intro
    def intro(self):
        card = title_card("UNIT 1 · VIDEO 5", "Strings: text vs numbers", "the quotes decide")
        with self.voice(N["intro"]):
            self.play(FadeIn(card, shift=UP * 0.3), run_time=1.2)
        self.say(N["intro2"])
        self.play(FadeOut(card))

    # ------------------------------------------------------------------ text in quotes
    def text_in_quotes(self):
        head = caption("A string: text in quotes", 40, ACCENT).to_edge(UP, buff=0.5)
        chip = code_chip("'Shop 12'", 60).move_to(UP * 1.3)
        with self.voice(N["tx1"]):
            self.play(FadeIn(head))
            self.play(FadeIn(chip, shift=UP * 0.2))
        # one cell per character
        cells = VGroup()
        for ch in "Shop 12":
            sq = Square(0.8, stroke_color=MUTED, stroke_width=2, fill_color=PANEL, fill_opacity=1)
            t = Text(ch, font=MONO, font_size=44, color=TYPE_COL["str"]).move_to(sq) if ch != " " else VGroup()
            cells.add(VGroup(sq, t))
        cells.arrange(RIGHT, buff=0.12).move_to(DOWN * 0.6)
        groups = [(cells[0:4], "letters"), (cells[4:5], "a space"), (cells[5:7], "digits")]
        labs = VGroup()
        for g, words in groups:
            br = Brace(VGroup(*g), DOWN, color=MUTED)
            labs.add(VGroup(br, caption(words, 24, MUTED).next_to(br, DOWN, buff=0.1)))
        count = caption("7 characters", 28, ACCENT).next_to(labs, DOWN, buff=0.35)
        with self.voice(N["tx2"]):
            self.play(LaggedStart(*[FadeIn(c, shift=UP * 0.15) for c in cells], lag_ratio=0.2), run_time=1.6)
            self.play(LaggedStart(*[FadeIn(l) for l in labs], lag_ratio=0.5), run_time=1.5)
            self.play(FadeIn(count))
            sp_box = SurroundingRectangle(cells[4][0], color=ACCENT, buff=0.06, stroke_width=5)
            self.play(Create(sp_box), run_time=0.8)
        self.play(FadeOut(VGroup(chip, cells, labs, count, sp_box)))
        items = VGroup()
        for text in ("'Sara'", "'Tea and biscuits'", "'Shop 12'", "'5'"):
            items.add(VGroup(code_chip(text, 34), type_pill("str", 1.5)).arrange(DOWN, buff=0.3))
        items.arrange(RIGHT, buff=0.7).move_to(UP * 0.4)
        with self.voice(N["tx3"]):
            for it in items:
                self.play(FadeIn(it[0], shift=UP * 0.2), run_time=0.6)
                self.wait(0.4)
            self.play(LaggedStart(*[FadeIn(it[1], scale=1.4) for it in items], lag_ratio=0.3), run_time=1.4)
        with self.voice(N["tx4"]):
            g = items[2][0][1]          # glyphs of 'Shop 12' (the space has none): ' S h o p 1 2 '
            qs = VGroup(SurroundingRectangle(g[0], color=ACCENT, buff=0.05),
                        SurroundingRectangle(g[-1], color=ACCENT, buff=0.05))
            note = caption("the quotes mark where the text starts and ends", 26, ACCENT).next_to(items, DOWN, buff=0.6)
            self.play(Create(qs), FadeIn(note))
            self.wait(1)
        self.play(FadeOut(VGroup(items, qs, note)))
        sh = IdleShell(width=10, rows=6, font_size=28, menu=True).next_to(head, DOWN, buff=0.5)
        with self.voice(N["tx5"]):
            self.open_shell(sh)
            out = self.type_at(sh, "'Shop 12'", "'Shop 12'")
            self.play(Circumscribe(out, color=TYPE_COL["str"], buff=0.06))
        with self.voice(N["tx6"]):
            out = self.type_at(sh, "print('Shop 12')", "Shop 12")
            self.play(Circumscribe(out, color=ACCENT, buff=0.06))
        self.wait(0.5)
        self.clear(head, sh, sh.content)

    # ------------------------------------------------------------------ the quotes decide
    def quotes_decide(self):
        num = code_chip("5", 90)
        txt = code_chip("'5'", 90)
        pair = VGroup(num, txt).arrange(RIGHT, buff=5.0).move_to(UP * 1.4)
        neq = caption("≠", 70, MUTED).move_to(pair)
        with self.voice(N["q1"]):
            self.play(FadeIn(num, shift=UP * 0.2), FadeIn(txt, shift=UP * 0.2))
            self.play(FadeIn(neq))
        n_tag = type_pill("int", 1.8).next_to(num, DOWN, buff=0.4)
        n_note = caption("a number: an amount", 28, TYPE_COL["int"]).next_to(n_tag, DOWN, buff=0.3)
        with self.voice(N["q2"]):
            self.play(FadeIn(n_tag, scale=1.4))
            self.play(FadeIn(n_note))
        t_tag = type_pill("str", 1.8).next_to(txt, DOWN, buff=0.4)
        t_note = caption("text: the digit 5, written down", 28, TYPE_COL["str"]).next_to(t_tag, DOWN, buff=0.3)
        with self.voice(N["q3"]):
            self.play(FadeIn(t_tag, scale=1.4))
            self.play(FadeIn(t_note))
        rule = caption("The quotes decide.", 40, ACCENT).to_edge(DOWN, buff=1.0)
        with self.voice(N["q4"]):
            g = txt[1]
            qs = VGroup(SurroundingRectangle(g[0], color=ACCENT, buff=0.06), SurroundingRectangle(g[2], color=ACCENT, buff=0.06))
            self.play(Create(qs))
            self.play(FadeIn(rule, shift=UP * 0.2))
        self.clear(num, txt, neq, n_tag, n_note, t_tag, t_note, rule, qs)

        ed = IdleEditor(TWO, "types.py", width=5.6, font_size=30, menu=True, min_lines=2).move_to(LEFT * 3.6 + UP * 1.2)
        mem = MemoryPanel(width=6.4, height=2.0, font_size=28, label_w=2.2, box_w=2.0).move_to(RIGHT * 3.2 + UP * 1.2)
        wt = Walkthrough(self, ed, mem, None)
        steps = trace(TWO)
        self.play(FadeIn(ed), FadeIn(mem))
        wt.step(steps[0], say=N["q5"], pause=0.3)
        wt.step(steps[1], say=N["q6"], pause=0.3)
        self.play(ed.clear_pointer())
        sh = IdleShell(width=9, rows=4, font_size=26, menu=True).move_to(DOWN * 2.2)
        with self.voice(N["q7"]):
            self.open_shell(sh)
            self.type_at(sh, "type('5')", "<class 'str'>")
            self.type_at(sh, "type(5)", "<class 'int'>")
            self.type_at(sh, "type('49.99')", "<class 'str'>")
        self.clear(ed, mem, mem.contents(), sh, sh.content)
        head = caption("Digits kept as text", 36, ACCENT).to_edge(UP, buff=0.6)
        ex = VGroup(*[VGroup(caption(lbl, 28, MUTED), code_chip(v, 34)).arrange(RIGHT, buff=0.4)
                      for lbl, v in (("shelf number", "'12'"), ("phone number", "'0300-1234567'"),
                                     ("student ID", "'2029-11-001'"))]).arrange(DOWN, buff=0.45, aligned_edge=RIGHT)
        ex.move_to(UP * 0.2)
        nomath = caption("no arithmetic with these", 28, MUTED).next_to(ex, DOWN, buff=0.6)
        with self.voice(N["q8"]):
            self.play(FadeIn(head))
            self.play(LaggedStart(*[FadeIn(e, shift=RIGHT * 0.2) for e in ex], lag_ratio=0.5), run_time=2)
            self.play(FadeIn(nomath))
        self.clear(head, ex, nomath)

    # ------------------------------------------------------------------ joining
    def joining(self):
        sh = IdleShell(width=10, rows=4, font_size=30, menu=True).move_to(UP * 0.8)
        rule = VGroup(caption("numbers:  + adds", 30, TYPE_COL["int"]),
                      caption("strings:  + joins", 30, TYPE_COL["str"])).arrange(RIGHT, buff=1.2).next_to(sh, DOWN, buff=0.6)
        with self.voice(N["j1"]):
            self.open_shell(sh)
            self.play(FadeIn(rule[0]))
            self.play(FadeIn(rule[1]))
        with self.voice(N["j2"]):
            out = self.type_at(sh, "'tea' + 'cup'", "'teacup'")
            self.play(Circumscribe(out, color=TYPE_COL["str"], buff=0.06))
        word = caption("concatenation  =  joining strings", 32, ACCENT).next_to(rule, DOWN, buff=0.5)
        with self.voice(N["j3"]):
            self.play(FadeIn(word, shift=UP * 0.2))
        self.clear(sh, sh.content, rule, word)

        ed, mem, sh, wt = self.layout(JOIN, "join.py", ed_w=7.5, ed_fs=22, min_lines=4, rows=4, mem_h=2.6,
                                      label_w=2.05, box_w=2.85, mem_fs=22)
        steps = trace(JOIN)
        with self.voice(N["j4"]):
            self.play(FadeIn(ed), FadeIn(mem), FadeIn(sh))
            sh.prompt(self)
        self.run_file(sh, "join.py")
        wt.step(steps[0], say=N["j5"])
        wt.step(steps[1], say=N["j6"])
        lad = Ladder(["first_name + last_name", "'Sara' + 'Khan'", "'SaraKhan'"],
                     ["look in the boxes", "join"], fs=28)
        lad.next_to(ed, DOWN, buff=0.45)
        with self.voice(N["j7"]):
            self.play(ed.point_to(3), run_time=0.8)
            lad.play_all(self, gap=0.4)
            wt.step(steps[2], pause=0.3)
        with self.voice(N["j8"]):
            self.play(Circumscribe(mem.value_mob("customer"), color=RED, buff=0.08), run_time=1.5)
            self.play(Circumscribe(lad.chips[2], color=RED, buff=0.08))
        wt.step(steps[3], say=N["j9"], lookup="customer")
        self.play(FadeOut(lad), ed.clear_pointer())
        sp = code_chip("' '", 60).next_to(ed, DOWN, buff=0.7)
        sp_note = caption("a string holding one space", 26, ACCENT).next_to(sp, DOWN, buff=0.25)
        with self.voice(N["j10"]):
            self.play(FadeIn(sp, scale=1.2), FadeIn(sp_note))
            ed.replace_line(self, 3, JOIN_FIX.split("\n")[2])
            spn = ed.span_of(3, "' '")
            self.play(Create(spn))
        self.play(FadeOut(VGroup(sp, sp_note, spn)))
        lad = Ladder(["'Sara' + ' ' + 'Khan'", "'Sara ' + 'Khan'", "'Sara Khan'"],
                     ["join the first two", "join the next one"], fs=28)
        lad.next_to(ed, DOWN, buff=0.45)
        with self.voice(N["j11"]):
            lad.play_all(self, gap=0.6)
        steps = trace(JOIN_FIX)
        self.play(sh.reset(), mem.reset())
        self.run_file(sh, "join.py")
        with self.voice(N["j12"]):
            for st in steps[:3]:
                wt.step(st, pause=0.2)
            self.play(Circumscribe(mem.value_mob("customer"), color=ACCENT, buff=0.08))
        wt.step(steps[3], say=N["j13"], lookup="customer")
        self.play(ed.clear_pointer())
        self.clear(ed, mem, sh, sh.content, mem.contents(), lad)

        lad = Ladder(["'Customer: ' + customer", "'Customer: ' + 'Sara Khan'", "'Customer: Sara Khan'"],
                     ["look in the box", "join"], fs=34).move_to(ORIGIN)
        with self.voice(N["j14"]):
            lad.play_all(self, gap=0.4)
            g = lad.chips[0][1]
            # glyphs: ' C u s t o m e r : ' ...   -> the closing quote after the space is glyph 10
            self.play(Create(SurroundingRectangle(VGroup(g[9], g[10]), color=ACCENT, buff=0.06)))
            self.wait(0.8)
        self.play(*[FadeOut(m) for m in self.mobjects])

    # ------------------------------------------------------------------ '5' + '5'
    def five_plus_five(self):
        q = code_chip("'5' + '5'", 70).move_to(UP * 0.5)
        with self.voice(N["n1"]):
            self.play(FadeIn(q, scale=1.1))
            self.wait(1.5)
        self.play(FadeOut(q))
        sh = IdleShell(width=9, rows=5, font_size=32, menu=True).move_to(UP * 1.5)
        with self.voice(N["n2"]):
            self.open_shell(sh)
            out = self.type_at(sh, "5 + 5", "10")
            self.play(Circumscribe(out, color=TYPE_COL["int"], buff=0.06))
        with self.voice(N["n3"]):
            out = self.type_at(sh, "'5' + '5'", "'55'")
            self.play(Circumscribe(out, color=TYPE_COL["str"], buff=0.06))
        left = VGroup(code_chip("5 + 5", 32), caption("two ints: add", 26, TYPE_COL["int"])).arrange(DOWN, buff=0.25)
        right = VGroup(code_chip("'5' + '5'", 32), caption("two strings: join", 26, TYPE_COL["str"])).arrange(DOWN, buff=0.25)
        VGroup(left, right).arrange(RIGHT, buff=2.5).next_to(sh, DOWN, buff=0.6)
        with self.voice(N["n4"]):
            self.play(FadeIn(left, shift=UP * 0.2))
            self.play(FadeIn(right, shift=UP * 0.2))
        self.play(FadeOut(VGroup(left, right)))
        pre = VGroup(caption("Coming in video 1.7:", 26, MUTED),
                     code_chip("'5' + '3' + '2'", 34), caption("→", 34, MUTED), code_chip("'532'", 34)).arrange(RIGHT, buff=0.35)
        pre.next_to(sh, DOWN, buff=0.8)
        with self.voice(N["n5"]):
            self.play(FadeIn(pre[0]), FadeIn(pre[1]))
            self.wait(2.5)
            self.play(FadeIn(pre[2]), FadeIn(pre[3]))
            self.play(Circumscribe(pre[3], color=RED, buff=0.06))
        self.clear(sh, sh.content, pre)

    # ------------------------------------------------------------------ repeating
    def repeating(self):
        sh = IdleShell(width=10, rows=7, font_size=30, menu=True).move_to(UP * 0.7)
        rule = caption("string  *  whole number   →   the string, repeated", 30, ACCENT).next_to(sh, DOWN, buff=0.4)
        with self.voice(N["r1"]):
            self.open_shell(sh)
            self.play(FadeIn(rule, shift=UP * 0.2))
            out = self.type_at(sh, "'-' * 20", "'--------------------'")
            self.play(Circumscribe(out, color=TYPE_COL["str"], buff=0.06))
        with self.voice(N["r1b"]):
            out = self.type_at(sh, "print('-' * 20)", "-" * 20)
            self.play(Circumscribe(out, color=ACCENT, buff=0.08))
            use = caption("a separator line for your reports", 28, MUTED).next_to(rule, DOWN, buff=0.25)
            self.play(FadeIn(use))
        with self.voice(N["r2"]):
            out = self.type_at(sh, "'5' * 3", "'555'")
            self.play(Circumscribe(out, color=TYPE_COL["str"], buff=0.06))
        self.clear(sh, sh.content, rule, use)

    # ------------------------------------------------------------------ type()
    def checking(self):
        sh = IdleShell(width=10, rows=5, font_size=30, menu=True).move_to(UP * 0.4)
        with self.voice(N["t1"]):
            self.open_shell(sh)
            sh.write(self, "type('5' + '5')\n", "in")
        with self.voice(N["t2"]):
            sh.write(self, "<class 'str'>\n", "out", run_time=0.5)
            self.play(Circumscribe(sh.last_written(), color=TYPE_COL["str"], buff=0.06))
            sh.prompt(self)
            self.type_at(sh, "type(5 + 5)", "<class 'int'>")
        with self.voice(N["t3"]):
            habit = caption("Surprised by a result?  Check its type.", 32, ACCENT).next_to(sh, DOWN, buff=0.6)
            self.play(FadeIn(habit, shift=UP * 0.2))
        self.clear(sh, sh.content, habit)

    # ------------------------------------------------------------------ TypeError
    def type_error(self):
        ed, mem, sh, wt = self.layout(BUG, "bill.py", kind="wide", rows=8, mem_h=1.6, min_lines=3)
        steps = trace(BUG, path="C:/DISC112 Labs/bill.py")
        with self.voice(N["e1"]):
            self.play(FadeIn(ed), FadeIn(mem), FadeIn(sh))
            self.run_file(sh, "bill.py")
        wt.step(steps[0], say=N["e2"])
        with self.voice(N["e3"]):
            wt.step(steps[1])
        with self.voice(N["e4"]):
            self.play(Circumscribe(sh.content[-1], color=ACCENT, buff=0.05), run_time=1.5)
            self.play(Circumscribe(mem.tag("total"), color=ACCENT, buff=0.06))
        with self.voice(N["e5"]):
            self.play(Circumscribe(sh.content[-3], color=ACCENT, buff=0.05), run_time=1.2)
            self.play(Circumscribe(sh.content[-2], color=ACCENT, buff=0.05), run_time=1.2)
        with self.voice(N["e6"]):
            q = VGroup(caption("add?", 34, TYPE_COL["int"]), caption("or join?", 34, TYPE_COL["str"])).arrange(RIGHT, buff=0.8)
            q.next_to(mem, DOWN, buff=0.35)
            self.play(FadeIn(q[0]))
            self.play(FadeIn(q[1]))
        with self.voice(N["e7"]):
            rule = caption("can't join text and a number with +", 26, RED).move_to(q)
            self.play(FadeOut(q), FadeIn(rule))
            self.wait(1)
        self.play(ed.clear_pointer())
        self.clear(ed, mem, sh, sh.content, mem.contents(), rule)

    # ------------------------------------------------------------------ predict
    def predict(self):
        head = caption("Predict the output", 40, ACCENT).to_edge(UP, buff=0.45)
        ed = IdleEditor(PREDICT, "predict.py", width=7.3, font_size=26, menu=True).move_to(UP * 0.1)
        with self.voice(N["p1"]):
            self.play(FadeIn(head))
            self.play(FadeIn(ed))
        self.predict_pause(ed, N["p2"])
        self.play(FadeOut(head))
        ed2, mem, sh, wt = self.layout(PREDICT, "predict.py", ed_w=7.3, ed_fs=24, mem_h=3.7, rows=5,
                                       label_w=1.5, box_w=3.0)
        self.play(ReplacementTransform(ed, ed2), FadeIn(mem), FadeIn(sh))
        self.run_file(sh, "predict.py")
        steps = trace(PREDICT)
        looks = {6: "sign", 7: "spot"}
        for st, key in zip(steps, ("p3", "p4", "p5", "p6", "p7", "p8", "p9")):
            wt.step(st, say=N[key], lookup=looks.get(st.line), pause=0.4)
        with self.voice(N["p10"]):
            self.play(ed2.clear_pointer())
            self.play(Circumscribe(VGroup(*sh.content[-2:]), color=ACCENT, buff=0.08))
        self.wait(0.6)
        self.clear(ed2, mem, sh, sh.content, mem.contents())

    # ------------------------------------------------------------------ recap
    def recap(self):
        head = caption("Recap", 40, ACCENT).to_edge(UP, buff=0.5)
        rows = [
            VGroup(code_chip("'5'", 26), caption("str", 28, TYPE_COL["str"]), code_chip("5", 26),
                   caption("int", 28, TYPE_COL["int"]), caption("the quotes decide", 28)),
            VGroup(code_chip("'Sara' + ' ' + 'Khan'", 26), caption("+ joins strings (concatenation)", 28)),
            VGroup(caption("No space is added: put the spaces in yourself", 28)),
            VGroup(code_chip("'5' + '5'", 26), caption("→", 28, MUTED), code_chip("'55'", 26),
                   code_chip("'-' * 20", 26), caption("repeats", 28)),
            VGroup(code_chip("type('5' + '5')", 26), caption("check the type when surprised", 28)),
            VGroup(code_chip("'Total: ' + 50", 26), caption("TypeError: can't join text and a number", 28, RED)),
        ]
        for r in rows:
            r.arrange(RIGHT, buff=0.3)
        rows = VGroup(*rows).arrange(DOWN, buff=0.32, aligned_edge=LEFT).next_to(head, DOWN, buff=0.45)
        self.play(FadeIn(head))
        for key, idx in (("rc1", [0]), ("rc2", [1, 2]), ("rc3", [3]), ("rc4", [4, 5])):
            with self.voice(N[key]):
                for i in idx:
                    self.play(FadeIn(rows[i], shift=RIGHT * 0.3), run_time=0.7)
        nxt = caption("Next:  Printing results the class way", 30, MUTED).to_edge(DOWN, buff=0.5)
        with self.voice(N["rc5"]):
            self.play(FadeIn(nxt))
        self.wait(1.5)
        self.play(FadeOut(VGroup(head, rows, nxt)))


if __name__ == "__main__":   # print the narration as a readable script
    for k, v in N.items():
        print(f"[{k}] {v}\n")
