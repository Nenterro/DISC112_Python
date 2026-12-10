"""Unit 1 · Lab guide L1c — Section 2 Lab 9A: Age, Currency, Weekdays, Profit margin.  Builds on: Unit 1 + L1.0.

One long video, chapters per task. Unit 1 covers A2, A4, A5 and the Profit Margin Analyzer. A1 (Konnichiwa)
needs if/elif (Unit 2) and A3 (Times tables) needs loops (Unit 4): the video says so and skips them.

Ambiguities: the instructor's rule is to show every reasonable option (with what each does) and tell students to
ask the TA or instructor, rather than present one reading as the answer. The video does that for
the overlapping age bands, the "xth" suffix and Sunday's number; harmless wording choices get a one-line
"any clear wording is fine; unsure? ask your TA".
Choices / honesty notes (also in the final report):
- A2: the current year is hard-coded (this_year = 2026); datetime isn't taught. The sheet's age bands overlap
  (Toddler 1–5 / Child 5–12; Adult 20–35 / Middle age 35–50 / Senior 50+). Option A: each stage's FIRST age
  (1, 5, 13, 20, 35, 50), which the code uses; option B: a shared age stays in the earlier band (1, 6, 13, 20, 36, 51). The sheet's example (23 now, 75 in 2083) can't come from one birth year.
- A4: the sheet asks for the nearest rupee, so round() is what it asks for; exact halves go to the even neighbour
  (41578.5 -> 41578), and the sheet doesn't say what it wants for a half: ask the TA.
- A5: the sheet says 1 = Monday but never gives Sunday's number. Option A (used): Sunday = 7, days 1..7, so the
  guide uses (today - 1 + days) % 7 + 1. Option B: Sunday = 0, and (today + days) % 7 already works ("0th").
  "xth": option A (used) prints the number + 'th' literally ("6th", but "1th", "2th", "3th"); option B is proper
  endings (1st, 2nd, 3rd), which needs if (Unit 2).
- The sheet's header says "Lab 10" and its file-name example is L10-<roll>; the instructor ruled L9A is right,
  so the guide says so in one short note and uses L9A-2029-11-001.py.

Render:  ..\\.venv\\Scripts\\manim -qh u1_Lc_s2lab9a.py S2Lab9AGuide
"""
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent.parent))
from engine.idle import *              # noqa: E402,F403
from engine.tracer import trace        # noqa: E402
from engine.l1bc_helpers import *      # noqa: E402,F403
from engine.l1_helpers import step_tracker, rewrite_editor, TOP_SAFE   # noqa: E402

N = dict(
    # ---- intro
    intro="This is the lab guide for Section 2, Lab 9A. Four business tasks: an age calculator, "
          "a currency converter, a weekday calculator, and a profit margin analyzer.",
    intro2="As always, try the lab yourself first, then use this guide to check your work, or to get unstuck. "
           "Each task has its own chapters, and each one follows the six steps, with a bug hunt at the end.",
    # ---- the lab
    lab1="Lab 9A has six problems. Unit one covers four of them.",
    lab2="Assignment one, Konnichiwa, chooses a greeting based on the language the user types. "
         "That needs if and elif, so it's in the unit two guide.",
    lab3="Assignment three, times tables, repeats a line ten times. That needs a loop, so it's in the unit four guide.",
    lab4="That leaves assignments two, four and five, and the profit margin analyzer. Those are this video.",
    lab5="This lab uses one file for everything. At the top, your name and ID. Then a heading comment for each problem. "
         "When a problem is finished, switch it off with three quotes before it and three after it, "
         "so it doesn't run while you work on the next one. Before you submit, take all the quotes out again, "
         "so every problem runs.",
    lab6="One note on the file name. The sheet's heading says Lab 10, and its example starts with L ten. "
         "But this is the Lab 9A sheet, so name your file L nine A, dash, your roll number.",
    # ---- A2
    a2a="Assignment two: age is just a number. Step one: understand. The program asks for the user's birth year, "
        "and any year in the future.",
    a2b="Then it prints how old the user is now, and how old they'll be in that future year. "
        "The sheet says to assume the birthday has already passed in both years. That keeps the maths simple: "
        "just subtract the years.",
    a2c="Then it works out the year the user became a toddler, a child, a teen, an adult, middle aged, "
        "and a senior citizen, and prints them in one sentence.",
    a2d="Two things need a decision before we start. First: what year is it now? We haven't learnt how to ask "
        "the computer for today's date. So we store the current year in a box: this year gets twenty twenty six. "
        "Next year, you change one line.",
    a2e="Second: look at the age bands. They overlap. Toddler is one to five, and child is five to twelve. "
        "Five is in both. Adult ends at thirty five, where middle age starts. And middle age ends at fifty, "
        "where senior starts.",
    a2f="So when do you become a child: at five, or at six? The sheet allows two readings. "
        "Option A: each stage starts at the first age in its band. One, five, thirteen, twenty, thirty five, and fifty.",
    a2f2="Option B: a shared age stays in the earlier band. Then child starts at six, middle age at thirty six, "
         "and senior at fifty one. For someone born in two thousand and three, option A says child in "
         "two thousand and eight, and option B says two thousand and nine.",
    a2f3="The sheet doesn't say which one it means, so ask your TA or instructor in the lab. "
         "In this video, we use option A. For option B, you'd change just those three numbers.",
    a2g="Let's draw it as a timeline, for someone born in two thousand and three.",
    a2h="Now is twenty twenty six. Twenty twenty six minus two thousand and three: twenty three years old.",
    a2i="In twenty eighty three, they'll be twenty eighty three minus two thousand and three: eighty. "
        "The sheet's example says seventy five. That sentence only shows the wording, so don't try to match its numbers.",
    a2j="And each stage starts at the birth year plus the stage's first age. Toddler: plus one, two thousand and four. "
        "Child: plus five, two thousand and eight. Teen: plus thirteen, twenty sixteen. Adult: plus twenty, "
        "twenty twenty three. Middle age: plus thirty five, twenty thirty eight. Senior: plus fifty, twenty fifty three.",
    a2k="Step two: break it down. Get the two years. Work out the two ages and print them. "
        "Then work out the six stage years, and print them.",
    a2l="Step three: the patterns. Input, process, output, of course. And every calculation is a sentence turned "
        "into a formula: age is this year minus the birth year. That's Formula from words.",
    a2m="Step four: plan. Under the heading, the current year. Then three comments: get the birth year and a future year; "
        "ages now and in the future; and the year each stage starts.",
    a2n="Step five: build. The two inputs, each wrapped in int, because we need to do maths with them. "
        "The sheet doesn't give the prompts' words, so any clear prompt is fine.",
    a2o="Then the two ages, as subtractions.",
    a2p="The message is long, so we build it in pieces, each stored in its own variable. sentence1 is You are, "
        "the age now, and years old now, with a full stop. sentence2 is You will be, the future age, and years old.",
    a2q="Then the print joins the pieces. sentence1, a space, sentence2, then space, in, space, and the future year. "
        "Run it now, with two thousand and three and twenty eighty three.",
    a2r="You are twenty three years old now. You will be eighty years old in twenty eighty three. "
        "That matches our timeline.",
    a2s="Now the six stage years, each one the birth year plus that stage's first age.",
    a2t="And the sentence, in four parts. Parts two and three start with a comma and a space. Part four starts "
        "with a space and the word and, like the sheet's sentence, and it ends with the full stop.",
    # A2 check
    a2u="Step six: check. Run the finished program with two thousand and three and twenty eighty three, "
        "and follow it line by line.",
    a2c1="Line six. this year gets twenty twenty six.",
    a2c2="Line eight. The prompt appears, the user types two thousand and three, and int stores it in birth year.",
    a2c3="Line nine. Twenty eighty three goes into future year.",
    a2c4="Line eleven. Age now: twenty twenty six minus two thousand and three. Twenty three.",
    a2c5="Line twelve. Age future: twenty eighty three minus two thousand and three. Eighty.",
    a2c6="Line thirteen. str turns twenty three into a string, and plus joins the pieces. sentence1 holds: "
         "You are twenty three years old now.",
    a2c7="Line fourteen. sentence2 holds: You will be eighty years old.",
    a2c8="Line fifteen prints the whole first sentence.",
    a2v="Now the lower part of the file. Memory only shows the boxes this part uses: the birth year, "
        "and the six stage years.",
    a2c9="Line seventeen. toddler gets two thousand and three plus one: two thousand and four.",
    a2c10="Line eighteen. child: plus five, two thousand and eight.",
    a2c11="Line nineteen. teen: plus thirteen, twenty sixteen.",
    a2c12="Line twenty. adult: plus twenty, twenty twenty three.",
    a2c13="Line twenty one. middle age: plus thirty five, twenty thirty eight.",
    a2c14="Line twenty two. senior: plus fifty, twenty fifty three.",
    a2c15="Lines twenty three to twenty six build the four parts of the sentence. "
          "They're long strings, so we haven't drawn their boxes.",
    a2c16="Line twenty seven joins the four parts and prints them. It's one long line. "
          "The shell window wraps it, so it fits on the screen.",
    a2w="Every year matches our timeline. Assignment two is done.",
    # A2 bug hunt
    b2a="Bug hunt. In this version, one str is missing. Let's run it.",
    b2b="TypeError: can only concatenate str, not int, to str. In plain words: plus can join a string to a string, "
        "but here it was asked to join an int onto a string.",
    b2c="The two lines above it show where: line thirteen, and the code on that line. age now is joined "
        "between two strings, and memory shows that age now holds twenty three, an int.",
    b2d="The fix: str of age now. Run it again, and the first sentence prints.",
    # ---- A4
    a4a="Assignment four: a currency converter. Step one: understand. The sheet says one US dollar is two hundred "
        "and seventy seven point one nine rupees today, and to hard-code that rate in a variable.",
    a4b="The user enters an amount in dollars, and the program shows the amount in rupees, "
        "rounded to the nearest rupee.",
    a4c="Before the code, switch off assignment two. Three quotes on the line before its heading, "
        "and three more after its last line. Now it's green, and it won't run.",
    a4d="Let's work out an example by hand. Twenty five dollars, at two hundred and seventy seven point one nine "
        "rupees each.",
    a4e="Twenty five times two hundred and seventy seven is six thousand nine hundred and twenty five. "
        "Twenty five times zero point one nine is four point seven five. Altogether, six thousand nine hundred "
        "and twenty nine point seven five rupees.",
    a4f="To the nearest rupee, that's six thousand nine hundred and thirty.",
    a4g="Steps two and three. Store the rate, get the dollars, convert and round, print. "
        "Input, process, output, and the formula comes from the words: rupees are dollars times the rate.",
    a4h="Steps four and five: plan and build. rate gets two hundred and seventy seven point one nine. "
        "The dollars come from input, with float, because a customer might change twelve dollars fifty.",
    a4i="rupees gets round of dollars times rate. Inside the brackets first, then round. "
        "And the print joins a label to the rupees, with str.",
    a4j="Step six: check, with twenty five dollars.",
    a4c1="Line thirty two. rate gets two hundred and seventy seven point one nine.",
    a4c2="Line thirty three. The user types twenty five, and float stores twenty five point zero in dollars.",
    a4c3="Line thirty four. Twenty five point zero times the rate is six thousand nine hundred and twenty nine "
         "point seven five. round gives six thousand nine hundred and thirty. An int.",
    a4c4="Line thirty five prints it. It matches the hand working.",
    a4k="One detail about round, from video one point four. When an amount lands exactly on a half, "
        "round goes to the even neighbour. One hundred and fifty dollars is forty one thousand five hundred "
        "and seventy eight point five rupees, and round gives forty one thousand five hundred and seventy eight, "
        "not seventy nine. It only happens on an exact half. The sheet doesn't say which way a half should go, "
        "so if it matters, ask your TA or instructor.",
    # A4 bug hunt
    b4a="Bug hunt. Here, someone used int instead of float for the dollars. It works for twenty five. "
        "But a customer changes twelve dollars fifty.",
    b4b="ValueError: invalid literal for int, with base ten: twelve point five. "
        "int only understands whole numbers, so the text twelve point five makes it stop.",
    b4c="The fix is float, which understands a decimal point. Now twelve fifty gives three thousand "
        "four hundred and sixty five rupees.",
    # ---- A5
    a5a="Assignment five: weekdays. Step one: understand. The program asks what day of the week it is today, "
        "as a number. One means Monday, two means Tuesday, five means Friday, and so on.",
    a5b="Then it asks for a number of days, like fifty four, and says which day of the week it will be "
        "after that many days. The output is: It will be, x t h day of the week, after fifty four days from today.",
    a5c="That x t h can be read two ways. Option A: print the number with t h after it, exactly like the template. "
        "That gives six t h, but also one t h, two t h and three t h, which isn't proper English. "
        "Option B: the proper endings, first, second, third. That needs if, from unit two.",
    a5x="Ask your TA or instructor which one they expect. In this video, we use option A.",
    a5d="Picture the week as a ring, like the clock from video one point four. "
        "Seven days, numbered one to seven, and after Sunday it goes round to Monday again.",
    a5e="Say today is Monday, day one, and we jump fifty four days. Every seven days brings us back to Monday. "
        "Fifty four floor divided by seven is seven: seven full weeks, back to Monday.",
    a5f="Fifty four mod seven is five: five extra days. Tuesday, Wednesday, Thursday, Friday, Saturday. "
        "Day six.",
    a5g="Steps two and three. Get today and the number of days, work out the new day, print it. "
        "Input, process, output. And going round the week is the Remainder tricks pattern. "
        "The card's weekday line is: today plus days, in brackets, mod seven.",
    a5h="Steps four and five: plan, and build. Two inputs, with int. Then the card's formula, stored in later. "
        "And the print.",
    a5i="Run it with Monday, day one, and fifty four days.",
    a5j="It will be sixth day of the week after fifty four days from today. Saturday. "
        "That matches the ring. Are we done?",
    a5k="Step six says: check, with more than one example. Try the edges. What about a day that lands on Sunday? "
        "Today is Tuesday, day two, and again fifty four days. Seven weeks, plus five days, from Tuesday: "
        "Wednesday, Thursday, Friday, Saturday, Sunday. If Sunday is day seven, we expect seven.",
    a5l="Day zero. If Sunday is day seven, there is no day zero.",
    # A5 bug hunt
    b5a="Bug hunt. Let's dry run the formula by hand, on paper. Today is two, days is fifty four.",
    b5b="Two plus fifty four is fifty six. Fifty six mod seven: fifty six is exactly eight weeks, "
        "so nothing is left over. Zero. Sunday comes out as zero.",
    b5c="Mod seven always gives an answer from zero to six. It can never give seven.",
    b5o1="So is zero wrong? Look at the sheet again. It says one means Monday, but it never says "
         "which number Sunday gets.",
    b5o2="Option A: Sunday is seven, so the days run from one to seven. Then zero is a bug, and the formula needs a fix. "
         "Option B: Sunday is zero, so the days run from zero to six. Then the card's formula already works, "
         "and this run prints zero t h day of the week.",
    b5o3="Ask your TA or instructor which numbering they expect. In this video, we use option A, so let's fix it.",
    b5d="The fix has three small steps. First, take one off today. Monday becomes zero, Tuesday becomes one, "
        "and so on, up to Sunday, which becomes six. Now the days are numbered zero to six, just like in video "
        "one point four.",
    b5e="Second, add the days, and take mod seven, exactly as the card does. The answer is from zero to six.",
    b5f="Third, add one back, to return to the lab's numbering. Zero becomes one, Monday, and six becomes seven, "
        "Sunday. So the answer is from one to seven again.",
    b5g="In one line: later gets, open bracket, today minus one plus days, close bracket, mod seven, plus one. "
        "The brackets matter: mod goes before plus and minus, so the brackets make Python finish the sum first.",
    b5h="Check by hand. Tuesday: two minus one plus fifty four is fifty five. Fifty five mod seven is six. "
        "Plus one: seven. Sunday.",
    b5i="And Monday: one minus one plus fifty four is fifty four. Mod seven is five. Plus one: six. Still Saturday.",
    a5m="Now the full check, in the program. Today two, fifty four days.",
    a5c1="Line forty. The user types two, for Tuesday. int stores it in today.",
    a5c2="Line forty one. Fifty four goes into days.",
    a5c3="Line forty three. Inside the brackets: two minus one plus fifty four, fifty five. Mod seven: six. "
         "Plus one: seven.",
    a5c4="Line forty five. It will be seventh day of the week after fifty four days from today. Sunday. Correct.",
    a5n="Assignment five is done. And this is why step six asks you to test more than the first example.",
    # ---- profit margin
    pma="Last task: the profit margin analyzer. Step one: understand. The program asks for the selling price, "
        "then the cost price.",
    pmb="It works out the profit, which is the selling price minus the cost price. And the profit margin, "
        "as a percentage of the selling price. Then it shows all four values, with labels.",
    pmc="There's no sample output on the sheet, so we choose labels in the same style as the invoice in Lab 9. "
        "Any clear labels are fine. If you're unsure, ask your TA.",
    pmd="By hand first. A shop sells a bag for five hundred rupees. It cost the shop four hundred. "
        "The profit is one hundred.",
    pme="As a percentage of the selling price: one hundred out of five hundred. Divide by the selling price, "
        "then multiply by a hundred. Twenty percent.",
    pmf="Steps two and three. Get two prices, work out the profit and the margin, print four lines. "
        "Input, process, output, and two formulas from words.",
    pmg="Steps four and five: plan and build. Two inputs with int, for whole rupees. "
        "If your prices can have paisa, use float instead. "
        "profit is selling price minus cost price. margin is profit divided by selling price, times a hundred.",
    pmh="And four print lines. The margin line ends with a percent sign, joined on as a string. Inside quotes, "
        "the percent sign is just a character to print. It isn't mod.",
    pmi="Step six: check, with five hundred and four hundred.",
    pmc1="Line fifty. The user types five hundred: the selling price.",
    pmc2="Line fifty one. Four hundred: the cost price.",
    pmc3="Line fifty three. profit gets five hundred minus four hundred: one hundred.",
    pmc4="Line fifty four. Divide and multiply are worked out left to right. One hundred divided by five hundred "
         "is zero point two. Times a hundred: twenty point zero. A float, because of the division.",
    pmc5="Line fifty six. Selling Price equals R s dot five hundred.",
    pmc6="Line fifty seven. Cost Price equals R s dot four hundred.",
    pmc7="Line fifty eight. Profit equals R s dot one hundred.",
    pmc8="Line fifty nine. Profit Margin equals twenty point zero percent. The point zero is just how Python "
         "shows a float. Twenty, as we worked out by hand.",
    # profit bug hunt
    bpa="Last bug hunt. This version runs, and prints a margin. Let's run it with five hundred and four hundred.",
    bpb="Twenty five percent. Our hand working said twenty. No error message, so we compare with the hand working, "
        "and look at the margin line.",
    bpc="It divides by the cost price, not the selling price. The sheet says: as a percentage of the selling price. "
        "One hundred out of four hundred is twenty five percent. That's a real number in business, but it isn't "
        "the one the task asks for.",
    bpd="The fix: divide by selling price. Twenty point zero percent again.",
    # ---- recap
    rc1="Let's recap Lab 9A. One file, with a heading for each problem, and three quotes to switch off the ones "
        "you've finished while you work. Before you submit, remove them all, so every problem runs.",
    rc2="When a value can't come from the user, like the current year or the exchange rate, store it in a variable "
        "at the top, so it's easy to change.",
    rc3="A long message can be built in pieces, each in its own variable, then joined in one print.",
    rc4="round gives the nearest whole rupee, and an exact half goes to the even neighbour.",
    rc5="For days numbered one to seven: today minus one plus days, in brackets, mod seven, plus one.",
    rc6="Margin is the profit divided by the selling price, times a hundred. And always test more than one example.",
    rc6b="And when the sheet can be read in more than one way, know the options, then ask your TA or instructor.",
    rc7="That's the end of unit one. Next: unit two, comparisons, if and else.",
)

CAP = dict(
    lab6="One note on the file name. The sheet's heading says Lab 10, and its example starts with L10. "
         "But this is the Lab 9A sheet, so name your file L9A-<roll number>.",
    a5b="Then it asks for a number of days, like 54, and says which day of the week it will be after that many days. "
        "The output is: It will be xth day of the week after 54 days from today.",
    a5c="That 'xth' can be read two ways. Option A: print the number with 'th' after it, exactly like the template. "
        "That gives 6th, but also 1th, 2th and 3th, which isn't proper English. "
        "Option B: the proper endings, 1st, 2nd, 3rd. That needs if, from unit two.",
    b5o2="Option A: Sunday is 7, so the days run from 1 to 7. Then 0 is a bug, and the formula needs a fix. "
         "Option B: Sunday is 0, so the days run from 0 to 6. Then the card's formula already works, "
         "and this run prints '0th day of the week'.",
    a5j="It will be 6th day of the week after 54 days from today. Saturday. That matches the ring. Are we done?",
    a5c4="Line forty five. It will be 7th day of the week after 54 days from today. Sunday. Correct.",
    pmc5="Line fifty six. Selling Price = Rs. 500.", pmc6="Line fifty seven. Cost Price = Rs. 400.",
    pmc7="Line fifty eight. Profit = Rs. 100.",
    pmc8="Line fifty nine. Profit Margin = 20.0%. The .0 is just how Python shows a float. "
         "Twenty, as we worked out by hand.",
    b4b="ValueError: invalid literal for int() with base 10: '12.5'. "
        "int only understands whole numbers, so the text '12.5' makes it stop.",
    b2b="TypeError: can only concatenate str (not \"int\") to str. In plain words: plus can join a string to a string, "
        "but here it was asked to join an int onto a string.",
)

FILE = "L9A-2029-11-001.py"
HEAD = "# Name: Ali Khan\n# ID: 2029-11-001\n# Lab 9A\n\n"

A2 = """# Assignment 2: Age Is Just A Number
this_year = 2026
# get the birth year and a future year
birth_year = int(input('Enter your birth year:\\n'))
future_year = int(input('Enter a year in the future:\\n'))
# ages now and in the future
age_now = this_year - birth_year
age_future = future_year - birth_year
sentence1 = 'You are ' + str(age_now) + ' years old now.'
sentence2 = 'You will be ' + str(age_future) + ' years old'
print(sentence1 + ' ' + sentence2 + ' in ' + str(future_year))
# the year each stage starts: birth year + the stage's first age
toddler = birth_year + 1
child = birth_year + 5
teen = birth_year + 13
adult = birth_year + 20
middle_age = birth_year + 35
senior = birth_year + 50
part1 = 'You became a toddler in ' + str(toddler) + ', child in ' + str(child)
part2 = ', started teens in ' + str(teen) + ', turned adult in ' + str(adult)
part3 = ', will enter middle age in ' + str(middle_age)
part4 = ' and a respected senior citizen in ' + str(senior) + '.'
print(part1 + part2 + part3 + part4)
"""
A2_PLAN = """# Assignment 2: Age Is Just A Number
this_year = 2026
# get the birth year and a future year
# ages now and in the future
# the year each stage starts: birth year + the stage's first age
"""
A4 = """# Assignment 4: Currency Converter
rate = 277.19
dollars = float(input('Enter amount in USD:\\n'))
rupees = round(dollars * rate)
print('Amount in PKR = Rs. ' + str(rupees))
"""
A5_NAIVE = """# Assignment 5: Weekdays
today = int(input('What day is it today? (1 = Monday ... 7 = Sunday)\\n'))
days = int(input('Enter a number of days:\\n'))
# work out the day
later = (today + days) % 7
# show it
print('It will be ' + str(later) + 'th day of the week after ' + str(days) + ' days from today')
"""
A5 = A5_NAIVE.replace("later = (today + days) % 7", "later = (today - 1 + days) % 7 + 1")
PM = """# Profit Margin Analyzer
selling_price = int(input('Enter the selling price:\\n'))
cost_price = int(input('Enter the cost price:\\n'))
# calculate
profit = selling_price - cost_price
margin = profit / selling_price * 100
# show the results
print('Selling Price = Rs. ' + str(selling_price))
print('Cost Price = Rs. ' + str(cost_price))
print('Profit = Rs. ' + str(profit))
print('Profit Margin = ' + str(margin) + '%')
"""
PM_BUG = PM.replace("margin = profit / selling_price * 100", "margin = profit / cost_price * 100")


def off(block):
    return "'''\n" + block + "'''\n\n"


FILE_A2 = HEAD + A2
FILE_A4 = HEAD + off(A2) + A4
FILE_A5_NAIVE = HEAD + off(A2) + off(A4) + A5_NAIVE
FILE_A5 = HEAD + off(A2) + off(A4) + A5
FILE_PM = HEAD + off(A2) + off(A4) + off(A5) + PM
FILE_PM_BUG = HEAD + off(A2) + off(A4) + off(A5) + PM_BUG


def first_line(code, start):
    """Real line number of the first line starting with `start`."""
    for i, ln in enumerate(code.split("\n"), start=1):
        if ln.startswith(start):
            return i
    raise ValueError(start)


def last_line(code):
    return len(code.rstrip("\n").split("\n"))


A2_IN = ["2003", "2083"]
TOP = TOP_SAFE - 0.08


class S2Lab9AGuide(NarratedScene):
    def construct(self):
        self.tr = step_tracker(tucked=True)
        for title, part in [("Intro", self.intro), ("What's in this lab", self.the_lab),
                            ("A2: Age is just a number", self.a2), ("A2: build", self.a2_build),
                            ("A2: check", self.a2_check), ("A2 bug hunt: a missing str()", self.a2_bug),
                            ("A4: Currency converter", self.a4), ("A4 bug hunt: int() or float()?", self.a4_bug),
                            ("A5: Weekdays", self.a5), ("A5 bug hunt: day zero", self.a5_bug),
                            ("Profit margin analyzer", self.pm), ("Profit margin bug hunt", self.pm_bug),
                            ("Recap", self.recap)]:
            self.chapter(title)
            part()

    # ------------------------------------------------------------------ shared bits
    def clear(self, *mobs):
        self.play(FadeOut(Group(*mobs)))

    def at(self, t0, dur, text, phrase):
        """Wait until roughly when `phrase` is spoken in a beat that started at t0 (by its position in the text)."""
        left = t0 + dur * text.index(phrase) / len(text) - self.renderer.time
        if left > 0.05:
            self.wait(left)

    def clear_all(self, keep_tracker=True):
        mobs = [m for m in self.mobjects if not (keep_tracker and m is self.tr)]
        if mobs:
            self.play(*[FadeOut(m) for m in mobs])
        self.remove(*mobs)

    def step(self, i):
        if self.tr not in self.mobjects:
            self.tr.set_step_now(i)
            self.play(FadeIn(self.tr))
        else:
            self.tr.set_step(self, i)

    def head(self, text):
        return caption(text, 34, ACCENT).move_to([0, TOP - 0.35, 0])

    def points(self, title, pts):
        head = self.head(title)
        p = task_points(pts, fs=26, width=12.5).next_to(head, DOWN, buff=0.5).to_edge(LEFT, buff=0.7)
        return head, p

    def multi(self, wt, st, say, names, pause=0.6, cap=None):
        with self.voice(say, caption=cap):
            self.play(wt.ed.point_to(st.line), run_time=0.8)
            boxes = outline_vars(wt.mem, [n for n in names if n in wt.mem.rows])
            if len(boxes):
                self.play(Create(boxes), run_time=0.8)
            wt.step(st, pause=0.2)
            if len(boxes):
                self.play(FadeOut(boxes), run_time=0.4)
            self.wait(pause)

    def plan_editor(self, code, n_head, n_total, fs=24, width=11.0):
        ed = IdleEditor(code, FILE, width=width, font_size=fs, menu=True).move_to(DOWN * 0.3)
        ed.code.set_opacity(0)
        ed.numbers.set_opacity(0)
        ed.show_lines(1, n_head)
        return ed

    # ------------------------------------------------------------------ intro
    def intro(self):
        card = title_card("UNIT 1 · LAB GUIDE", "Section 2 Lab 9A", "Age · Currency · Weekdays · Profit margin")
        with self.voice(N["intro"]):
            self.play(FadeIn(card, shift=UP * 0.3), run_time=1.2)
        with self.voice(N["intro2"]):
            self.wait(1)
            self.play(FadeOut(card))
            self.tr.set_step_now(0)
            self.play(FadeIn(self.tr))
            for i in range(1, 7):
                self.tr.set_step(self, i, run_time=0.4)
            self.tr.set_step(self, 0, run_time=0.4)

    # ------------------------------------------------------------------ the lab
    def the_lab(self):
        head = self.head("Lab 9A: six problems")
        items = [("A1  Konnichiwa", "needs if / elif  →  Unit 2 guide", MUTED),
                 ("A2  Age is just a number", "this video", INK),
                 ("A3  Times tables", "needs a loop  →  Unit 4 guide", MUTED),
                 ("A4  Currency converter", "this video", INK),
                 ("A5  Weekdays", "this video", INK),
                 ("Profit Margin Analyzer", "this video", INK)]
        rows = VGroup()
        for name, note, col in items:
            a = caption(name, 30, col)
            b = caption(note, 26, ACCENT if note == "this video" else MUTED)
            rows.add(VGroup(a, b))
        for r in rows:
            r[0].move_to([-5.8, 0, 0], aligned_edge=LEFT)
            r[1].move_to([1.2, 0, 0], aligned_edge=LEFT)
        for i, r in enumerate(rows):
            r.shift(UP * (2.0 - i * 0.75))
        with self.voice(N["lab1"]):
            self.play(FadeIn(head))
            self.play(LaggedStart(*[FadeIn(r[0]) for r in rows], lag_ratio=0.2), run_time=1.5)
        with self.voice(N["lab2"]):
            self.play(FadeIn(rows[0][1]))
        with self.voice(N["lab3"]):
            self.play(FadeIn(rows[2][1]))
        with self.voice(N["lab4"]):
            self.play(*[FadeIn(rows[i][1]) for i in (1, 3, 4, 5)])
            self.play(*[Circumscribe(rows[i][0], color=ACCENT, buff=0.06) for i in (1, 3, 4, 5)])
        self.clear(head, rows)
        a2h, a4h = "# Assignment 2: Age Is Just A Number\n", "# Assignment 4: Currency Converter\n"
        on_code = HEAD + a2h + "this_year = 2026\n# (the rest of Assignment 2)\n\n" + a4h
        off_code = HEAD + "'''\n" + a2h + "this_year = 2026\n# (the rest of Assignment 2)\n'''\n\n" + a4h

        def demo_ed(code):
            e = IdleEditor(code, FILE, width=9.0, font_size=22, menu=True, min_lines=11)
            return e.move_to([0, 0, 0]).align_to([0, TOP - 0.75, 0], UP)
        ed = demo_ed(on_code)
        txt = N["lab5"]
        with self.voice(txt) as dur:
            t0 = self.renderer.time
            self.play(FadeIn(ed))
            self.at(t0, dur, txt, "your name and ID")
            self.play(Create(r := ed.span(1, 0, 16)), Create(r2 := ed.span(2, 0, 17)))
            self.at(t0, dur, txt, "Then a heading")
            self.play(FadeOut(VGroup(r, r2)), Create(r3 := VGroup(ed.span(5, 0, 36), ed.span(9, 0, 34))))
            self.at(t0, dur, txt, "switch it off")
            ed_off = demo_ed(off_code)
            self.play(FadeOut(r3), FadeOut(ed), FadeIn(ed_off))
            self.play(Create(q := VGroup(ed_off.span(5, 0, 3), ed_off.span(9, 0, 3))))
            self.at(t0, dur, txt, "Before you submit")
            ed_on = demo_ed(on_code)
            note = caption("Before you submit:  take out every  ''',  so every problem runs", 26, ACCENT)
            note.move_to([0, TOP - 0.35, 0])
            self.play(FadeOut(q), FadeOut(ed_off), FadeIn(ed_on), FadeIn(note, shift=DOWN * 0.2))
        ed = VGroup(ed_on, note)
        head2 = self.head("The file name")
        sheet = VGroup(caption("The sheet's heading:", 26, MUTED), caption("DISC 112 - Lab 10", 30, INK),
                       caption("its example:", 26, MUTED), Text("L10-2027-11-001", font=MONO, font_size=30, color=INK)
                       ).arrange(RIGHT, buff=0.3).move_to(UP * 1.4)
        if sheet.width > 12.6:
            sheet.scale_to_fit_width(12.6)
        this = caption("…but this is the Lab 9A sheet, so:", 28, RED).next_to(sheet, DOWN, buff=0.4)
        fname = Text("L9A-2029-11-001.py", font=MONO, font_size=38, color=ACCENT).next_to(this, DOWN, buff=0.6)
        with self.voice(N["lab6"], caption=CAP["lab6"]):
            self.play(FadeOut(ed))
            self.play(FadeIn(head2), FadeIn(sheet))
            self.play(FadeIn(this))
            self.play(FadeIn(fname, shift=UP * 0.2))
        self.wait(0.8)
        self.clear(head2, sheet, this, fname)

    # ================================================================== A2
    def a2(self):
        self.step(1)
        head, pts = self.points("A2 · Age Is Just A Number", [
            "Ask for the birth year, and any year in the future",
            "Print, e.g.: You are 23 years old now. You will be 75 years old in 2083",
            "Work out the year of each stage: toddler, child, teen, adult, middle age, senior",
            "Print: You became a toddler in 20xx, child in 20xx, ... senior citizen in 20xx."])
        with self.voice(N["a2a"]):
            self.play(FadeIn(head))
            self.play(FadeIn(pts[0]))
        with self.voice(N["a2b"]):
            self.play(FadeIn(pts[1]))
        with self.voice(N["a2c"]):
            self.play(FadeIn(pts[2]), FadeIn(pts[3]))
        self.play(FadeOut(pts))
        yr = VGroup(code_chip("this_year = 2026", 34), caption("no date tools yet: store the year", 26, MUTED))
        yr.arrange(DOWN, buff=0.3).move_to(UP * 0.8)
        with self.voice(N["a2d"]):
            self.play(FadeIn(yr))
        self.play(FadeOut(yr))
        bands = [("Toddler", "1–5"), ("Child", "5–12"), ("Teen", "13–19"), ("Adult", "20–35"),
                 ("Middle age", "35–50"), ("Senior", "50+")]
        tbl = VGroup()
        for i, (nm, rg) in enumerate(bands):
            row = VGroup(caption(nm, 28, INK), caption(rg, 28, INK))
            row[0].move_to([-3.6, 1.6 - i * 0.55, 0], aligned_edge=LEFT)
            row[1].move_to([-0.6, 1.6 - i * 0.55, 0], aligned_edge=LEFT)
            tbl.add(row)
        with self.voice(N["a2e"]):
            self.play(FadeIn(tbl))
            self.play(Circumscribe(VGroup(tbl[0][1], tbl[1][1]), color=RED, buff=0.06))
            self.play(Circumscribe(VGroup(tbl[3][1], tbl[4][1]), color=RED, buff=0.06))
            self.play(Circumscribe(VGroup(tbl[4][1], tbl[5][1]), color=RED, buff=0.06))
        starts_a = ["1", "5", "13", "20", "35", "50"]
        starts_b = ["1", "6", "13", "20", "36", "51"]
        hdr_y = tbl[0].get_y() + 0.62
        col_a = VGroup(caption("A: starts at", 24, ACCENT).move_to([1.3, hdr_y, 0], aligned_edge=LEFT),
                       *[caption(s, 28, ACCENT).move_to([1.9, tbl[i].get_y(), 0]) for i, s in enumerate(starts_a)])
        col_b = VGroup(caption("B: starts at", 24, ACCENT).move_to([3.6, hdr_y, 0], aligned_edge=LEFT),
                       *[caption(s, 28, ACCENT if s == a else RED).move_to([4.2, tbl[i].get_y(), 0])
                         for i, (s, a) in enumerate(zip(starts_b, starts_a))])
        with self.voice(N["a2f"]):
            self.play(FadeIn(col_a[0]))
            self.play(LaggedStart(*[FadeIn(f, shift=LEFT * 0.2) for f in col_a[1:]], lag_ratio=0.25), run_time=2)
        ex = caption("born 2003:  child in 2008 (A)  or  2009 (B)", 28, INK).next_to(tbl, DOWN, buff=0.45).set_x(0)
        with self.voice(N["a2f2"]):
            self.play(FadeIn(col_b[0]))
            self.play(LaggedStart(*[FadeIn(f, shift=LEFT * 0.2) for f in col_b[1:]], lag_ratio=0.25), run_time=2)
            self.wait(1.5)
            self.play(FadeIn(ex))
        ask = caption("Ask your TA or instructor which one.  This video uses A.", 28, ACCENT)
        ask.next_to(ex, DOWN, buff=0.3).set_x(0)
        with self.voice(N["a2f3"]):
            self.play(FadeIn(ask))
        self.clear(head, tbl, col_a, col_b, ex, ask)

        # ---- the timeline
        x0, x1 = -6.2, 6.2
        y = -0.3
        y_from, y_to = 2000, 2090
        X = lambda yr: x0 + (yr - y_from) / (y_to - y_from) * (x1 - x0)
        axis = Line([x0, y, 0], [x1, y, 0], color=MUTED, stroke_width=3)
        born = VGroup(Dot([X(2003), y, 0], color=ACCENT), caption("born 2003", 22, ACCENT).next_to([X(2003), y, 0], DOWN, buff=0.25))
        with self.voice(N["a2g"]):
            self.play(Create(axis))
            self.play(FadeIn(born))
        now = VGroup(Dot([X(2026), y, 0], color=TYPE_COL["int"]),
                     caption("2026: age 23", 24, TYPE_COL["int"]).next_to([X(2026), y, 0], UP, buff=0.9))
        lnow = Line([X(2026), y, 0], now[1].get_bottom(), color=TYPE_COL["int"], stroke_width=2)
        with self.voice(N["a2h"]):
            self.play(FadeIn(now), Create(lnow))
        fut = VGroup(Dot([X(2083), y, 0], color=TYPE_COL["int"]),
                     caption("2083: age 80", 24, TYPE_COL["int"]).next_to([X(2083), y, 0], UP, buff=0.9))
        lfut = Line([X(2083), y, 0], fut[1].get_bottom(), color=TYPE_COL["int"], stroke_width=2)
        with self.voice(N["a2i"]):
            self.play(FadeIn(fut), Create(lfut))
        stages = [("toddler", 1), ("child", 5), ("teen", 13), ("adult", 20), ("middle age", 35), ("senior", 50)]
        marks = VGroup()
        for i, (nm, a) in enumerate(stages):
            xx = X(2003 + a)
            tick = Line([xx, y - 0.12, 0], [xx, y + 0.12, 0], color=ACCENT, stroke_width=3)
            lab = VGroup(caption(nm, 20, INK), caption(f"+{a} = {2003 + a}", 20, ACCENT)).arrange(DOWN, buff=0.06)
            lab.next_to([xx, y, 0], DOWN, buff=0.75 + (i % 2) * 0.85)
            ln = Line([xx, y - 0.12, 0], lab.get_top(), color=MUTED, stroke_width=1)
            marks.add(VGroup(tick, ln, lab))
        with self.voice(N["a2j"]):
            self.play(FadeOut(born[1]))
            for m in marks:
                self.play(FadeIn(m), run_time=0.6)
                self.wait(1.6)
        self.wait(0.5)
        self.clear(axis, born, now, lnow, fut, lfut, marks)

        # ---- break down / patterns / plan
        self.step(2)
        flow = flow_boxes(["Get 2 years", "2 ages → print", "6 stage years → print"], fs=28).move_to(UP * 2.3)
        with self.voice(N["a2k"]):
            for i, b in enumerate(flow[0]):
                self.play(FadeIn(b, shift=UP * 0.2), *([GrowArrow(flow[1][i - 1])] if i else []), run_time=0.8)
        self.step(3)
        c1 = card_ipo(width=6.5, code_fs=20).next_to(flow, DOWN, buff=0.45).to_edge(LEFT, buff=0.4)
        c2 = card_formula(width=6.6, code_fs=20).next_to(flow, DOWN, buff=0.45).to_edge(RIGHT, buff=0.4)
        ex = code_chip("age_now = this_year - birth_year", 26).next_to(VGroup(c1, c2), DOWN, buff=0.4)
        with self.voice(N["a2l"]):
            self.play(FadeIn(c1, shift=UP * 0.3))
            self.play(FadeIn(c2, shift=UP * 0.3))
            self.play(FadeIn(ex))
        self.clear(flow, c1, c2, ex)
        self.step(4)
        ed = IdleEditor(HEAD + A2_PLAN, FILE, width=12.6, font_size=22, menu=True).move_to(DOWN * 0.3)
        ed.code.set_opacity(0)
        ed.numbers.set_opacity(0)
        ed.show_lines(1, 5)
        with self.voice(N["a2m"]):
            self.play(FadeIn(ed))
            ed.type_lines(self, 6, 9, cps=24)
        self.wait(0.5)
        self.play(FadeOut(ed))

    def a2_page1(self, code=FILE_A2, hidden=False):
        return lab_layout(self, code, FILE, first=1, last=15, mode="B", ed_w=8.1, ed_fs=15, mem_fs=16,
                          label_w=1.75, box_w=1.6, mem_h=3.0, sh_fs=14, top=TOP, hidden=hidden)

    def a2_page2(self, hidden=False):
        return lab_layout(self, FILE_A2, FILE, first=16, last=27, mode="C", ed_w=9.9, ed_fs=15, mem_fs=16,
                          label_w=1.75, box_w=0.9, sh_fs=15, top=TOP, hidden=hidden)

    def a2_build(self):
        self.step(5)
        ed, mem, sh, wt = self.a2_page1(hidden=True)
        for n in (1, 2, 3, 5, 6, 7, 10):
            ed.show_lines(n, n)
        with self.voice(N["a2n"]):
            self.play(FadeIn(ed), FadeIn(mem), FadeIn(sh))
            ed.type_lines(self, 8, 9, cps=20)
        with self.voice(N["a2o"]):
            ed.type_lines(self, 11, 12, cps=16)
        with self.voice(N["a2p"]):
            ed.type_lines(self, 13, 14, cps=16)
        steps = trace("\n".join(FILE_A2.split("\n")[:15]) + "\n", A2_IN, path="C:/DISC112 Labs/" + FILE)
        steps = only_vars(steps, ["this_year", "birth_year", "future_year", "age_now", "age_future"])
        with self.voice(N["a2q"]):
            ed.type_line(self, 15, cps=18)
            sh.restart(self, FILE)
            for st in steps:
                wt.step(st, pause=0.05)
            self.play(ed.clear_pointer())
        with self.voice(N["a2r"]):
            self.play(Circumscribe(VGroup(*sh.content[-2:]), color=TYPE_COL["str"], buff=0.05), run_time=1.5)
        self.play(FadeOut(VGroup(ed, mem, mem.contents(), sh, sh.content)))
        ed2, mem2, sh2, wt2 = self.a2_page2(hidden=True)
        ed2.show_lines(16, 16)
        with self.voice(N["a2s"]):
            self.play(FadeIn(ed2), FadeIn(mem2), FadeIn(sh2))
            ed2.type_lines(self, 17, 22, cps=24, gap=0.1)
        with self.voice(N["a2t"]):
            ed2.type_lines(self, 23, 27, cps=40, gap=0.1)
        self.wait(0.5)
        self.clear_all()

    def a2_check(self):
        self.step(6)
        ed, mem, sh, wt = self.a2_page1()
        full = trace(FILE_A2, A2_IN, path="C:/DISC112 Labs/" + FILE)
        p1 = only_vars([s for s in full if s.line <= 15],
                       ["this_year", "birth_year", "future_year", "age_now", "age_future"])
        with self.voice(N["a2u"]):
            self.play(FadeIn(ed), FadeIn(mem), FadeIn(sh))
        sh.restart(self, FILE)
        keys = ["a2c1", "a2c2", "a2c3", "a2c4", "a2c5", "a2c6", "a2c7", "a2c8"]
        uses = {"a2c4": ["this_year", "birth_year"], "a2c5": ["future_year", "birth_year"], "a2c6": ["age_now"],
                "a2c7": ["age_future"], "a2c8": ["future_year"]}
        for st, key in zip(p1, keys):
            if key in uses:
                self.multi(wt, st, N[key], uses[key], pause=0.3)
            else:
                wt.step(st, say=N[key], pause=0.4)
        self.play(ed.clear_pointer())
        out1 = [t for s in full if s.line <= 15 for k, t in s.output]
        ed2, mem2, sh2, wt2 = self.a2_page2()
        with self.voice(N["a2v"]):
            self.play(FadeOut(VGroup(ed, mem, mem.contents(), sh, sh.content)))
            self.play(FadeIn(ed2), FadeIn(mem2), FadeIn(sh2))
            self.play(mem2.set_var("birth_year", 2003))
        p2 = only_vars([s for s in full if s.line > 15],
                       ["birth_year", "toddler", "child", "teen", "adult", "middle_age", "senior"])
        sh2.restart(self, FILE)
        for k, t in [o for s in full if s.line <= 15 for o in s.output]:
            sh2.write(self, t, k, run_time=0.1)
        for st, key in zip(p2[:6], ["a2c9", "a2c10", "a2c11", "a2c12", "a2c13", "a2c14"]):
            self.multi(wt2, st, N[key], ["birth_year"], pause=0.2)
        with self.voice(N["a2c15"]):
            for st in p2[6:10]:
                wt2.step(st, pause=0.3)
        self.multi(wt2, p2[10], N["a2c16"], ["toddler", "child", "teen", "adult", "middle_age", "senior"], pause=0.3)
        with self.voice(N["a2w"]):
            self.play(ed2.clear_pointer())
            self.play(Circumscribe(VGroup(*sh2.content[-2:]), color=TYPE_COL["str"], buff=0.05), run_time=1.5)
        self.clear_all()

    def a2_bug(self):
        self.tr.set_step(self, 0)
        bug = FILE_A2.replace("'You are ' + str(age_now) + ' years old now.'", "'You are ' + age_now + ' years old now.'")
        ed, mem, sh, wt = lab_layout(self, bug, FILE, first=5, last=13, mode="C", ed_w=7.6, ed_fs=15, mem_fs=16,
                                     label_w=1.75, box_w=1.9, sh_fs=15, top=TOP)
        steps = trace(bug, A2_IN, path="C:/DISC112 Labs/" + FILE)
        steps = only_vars(steps, ["this_year", "birth_year", "future_year", "age_now", "age_future"])
        with self.voice(N["b2a"]):
            self.play(FadeIn(ed), FadeIn(mem), FadeIn(sh))
            sh.restart(self, FILE)
            for st in steps[:-1]:
                wt.step(st, pause=0.05)
        with self.voice(N["b2b"], caption=CAP["b2b"]):
            wt.step(steps[-1])
            self.play(Circumscribe(sh.content[-1], color=ACCENT, buff=0.05), run_time=1.5)
        with self.voice(N["b2c"]):
            # IDLE 3.12 prints no ^^^ lines: the last pieces are File line, source line, error message
            self.play(Circumscribe(VGroup(*sh.content[-3:-1]), color=ACCENT, buff=0.05), run_time=1.5)
            self.play(Create(s := ed.span_of(13, "age_now", color=RED)))
            self.play(Circumscribe(mem.row("age_now"), color=RED, buff=0.05), run_time=1.2)
        with self.voice(N["b2d"]):
            self.play(FadeOut(s), ed.clear_pointer())
            ed.replace_line(self, 13, "sentence1 = 'You are ' + str(age_now) + ' years old now.'")
            self.play(sh.reset(), mem.reset())
            sh.restart(self, FILE)
            good = only_vars(trace(FILE_A2, A2_IN), ["this_year", "birth_year", "future_year", "age_now",
                                                      "age_future"])
            for st in [s for s in good if s.line <= 13]:
                wt.step(st, pause=0.02, fly_inputs=False)
            self.play(ed.clear_pointer())
        self.wait(0.5)
        self.clear_all()

    # ================================================================== A4
    def a4(self):
        self.step(1)
        head, pts = self.points("A4 · Currency Converter", [
            "1 US dollar = Rs. 277.19 today: hard-code it in a variable",
            "Ask for an amount in dollars",
            "Show the amount in rupees, rounded to the nearest rupee"])
        with self.voice(N["a4a"]):
            self.play(FadeIn(head))
            self.play(FadeIn(pts[0]))
        with self.voice(N["a4b"]):
            self.play(FadeIn(pts[1]), FadeIn(pts[2]))
        self.clear(head, pts)
        a2_first = first_line(FILE_A4, "'''")
        ed = PagedEditor(FILE_A4, FILE, first=1, last=a2_first + 4, width=10.0, font_size=22, menu=True)
        ed.move_to(DOWN * 0.1)
        more = caption("…  the rest of A2, then  '''  on its own line", 24, MUTED).next_to(ed, DOWN, buff=0.3)
        with self.voice(N["a4c"]):
            self.play(FadeIn(ed))
            self.play(Create(r := ed.span(a2_first, 0, 3)))
            self.play(FadeIn(more))
            self.wait(1)
        self.clear(ed, r, more)
        # ---- by hand
        rate = VGroup(caption("$1", 40, INK), caption("=", 40, MUTED), caption("Rs. 277.19", 40, TYPE_COL["float"]))
        rate.arrange(RIGHT, buff=0.3).move_to(UP * 2.2)
        with self.voice(N["a4d"]):
            self.play(FadeIn(rate))
        work = VGroup(caption("25 × 277     =  6925", 32, INK), caption("25 × 0.19   =        4.75", 32, INK),
                      caption("total         =  6929.75", 32, INK)).arrange(DOWN, buff=0.25, aligned_edge=LEFT)
        work.next_to(rate, DOWN, buff=0.6)
        with self.voice(N["a4e"]):
            for w in work:
                self.play(FadeIn(w, shift=RIGHT * 0.2))
                self.wait(0.8)
        ans = caption("nearest rupee:  Rs. 6930", 34, ACCENT).next_to(work, DOWN, buff=0.45)
        with self.voice(N["a4f"]):
            self.play(FadeIn(ans))
        self.clear(rate, work, ans)
        self.step(2)
        flow = flow_boxes(["Store the rate", "Get dollars", "Convert, round", "Print"], fs=28).move_to(UP * 2.3)
        c1 = card_ipo(width=6.5, code_fs=20).next_to(flow, DOWN, buff=0.45).to_edge(LEFT, buff=0.4)
        c2 = card_formula(width=6.6, code_fs=20).next_to(flow, DOWN, buff=0.45).to_edge(RIGHT, buff=0.4)
        with self.voice(N["a4g"]):
            for i, b in enumerate(flow[0]):
                self.play(FadeIn(b, shift=UP * 0.2), *([GrowArrow(flow[1][i - 1])] if i else []), run_time=0.6)
            self.tr.set_step(self, 3)
            self.play(FadeIn(c1), FadeIn(c2))
        self.clear(flow, c1, c2)
        # ---- build
        self.step(4)
        a4 = first_line(FILE_A4, "# Assignment 4")
        last = last_line(FILE_A4)
        ed, mem, sh, wt = lab_layout(self, FILE_A4, FILE, first=a4, last=last, mode="C", ed_w=8.4, ed_fs=17,
                                     mem_fs=17, label_w=1.4, box_w=2.0, sh_fs=17, top=TOP, hidden=True)
        ed.show_lines(a4, a4)
        with self.voice(N["a4h"]):
            self.play(FadeIn(ed), FadeIn(mem), FadeIn(sh))
            self.tr.set_step(self, 5)
            ed.type_lines(self, a4 + 1, a4 + 2, cps=20)
        with self.voice(N["a4i"]):
            ed.type_lines(self, a4 + 3, a4 + 4, cps=20)
        # ---- check
        self.step(6)
        steps = [s for s in trace(FILE_A4, ["25"], path="C:/DISC112 Labs/" + FILE) if s.line >= a4]
        with self.voice(N["a4j"]):
            sh.restart(self, FILE)
        for st, key in zip(steps, ["a4c1", "a4c2", "a4c3", "a4c4"]):
            if key == "a4c3":
                self.multi(wt, st, N[key], ["dollars", "rate"], pause=0.3)
            else:
                wt.step(st, say=N[key], lookup="rupees" if key == "a4c4" else None, pause=0.4)
        self.play(ed.clear_pointer())
        # a second shell over the memory panel (drawn on top because it is added later; no z_index, so the
        # text it writes stays in front of its body)
        sh2 = IdleShell(width=mem.width, rows=5, font_size=17, menu=True)
        sh2.move_to(mem.get_corner(UR), aligned_edge=UR)
        trim_menu(sh2)
        with self.voice(N["a4k"]):
            self.add(sh2)
            self.play(FadeIn(sh2))
            sh2.ask(self, "150 * 277.19", "41578.5")
            sh2.ask(self, "round(41578.5)", "41578")
            self.play(Circumscribe(sh2.content[-1], color=ACCENT, buff=0.05))
            half = caption("An exact half: the sheet doesn't say.  Ask your TA or instructor.", 18, "#a04000")
            if half.width > sh2.width - 0.3:
                half.scale_to_fit_width(sh2.width - 0.3)
            half.move_to(sh2.get_bottom() + UP * 0.22).set_z_index(8)
            self.play(FadeIn(half))
        self.wait(0.5)
        self.clear_all()

    def a4_bug(self):
        self.tr.set_step(self, 0)
        bug = FILE_A4.replace("float(input('Enter amount in USD:\\n'))", "int(input('Enter amount in USD:\\n'))")
        a4 = first_line(bug, "# Assignment 4")
        ed, mem, sh, wt = lab_layout(self, bug, FILE, first=a4, last=last_line(bug), mode="C", ed_w=8.4,
                                     ed_fs=17, mem_fs=17, label_w=1.4, box_w=2.0, sh_fs=15, top=TOP)
        with self.voice(N["b4a"]):
            self.play(FadeIn(ed), FadeIn(mem), FadeIn(sh))
            self.play(Create(s := ed.span_of(a4 + 2, "int(", color=RED)))
            self.wait(0.5)
            self.play(FadeOut(s))
        steps = [s for s in trace(bug, ["12.5"], path="C:/DISC112 Labs/" + FILE) if s.line >= a4]
        with self.voice(N["b4b"], caption=CAP["b4b"]):
            sh.restart(self, FILE)
            for st in steps:
                wt.step(st, pause=0.1)
            self.play(Circumscribe(sh.content[-1], color=ACCENT, buff=0.05), run_time=1.5)
        with self.voice(N["b4c"]):
            self.play(ed.clear_pointer())
            ed.replace_line(self, a4 + 2, "dollars = float(input('Enter amount in USD:\\n'))")
            self.play(sh.reset(), mem.reset())
            sh.restart(self, FILE)
            for st in [s for s in trace(FILE_A4, ["12.5"]) if s.line >= a4]:
                wt.step(st, pause=0.05)
            self.play(ed.clear_pointer())
            self.play(Circumscribe(sh.content[-1], color=TYPE_COL["str"], buff=0.05))
        self.wait(0.5)
        self.clear_all()

    # ================================================================== A5
    def week_ring(self, center, r=1.7):
        days = ["Mon", "Tue", "Wed", "Thu", "Fri", "Sat", "Sun"]
        ring = VGroup()
        for i, d in enumerate(days):
            ang = PI / 2 - i * TAU / 7
            p = center + r * np.array([np.cos(ang), np.sin(ang), 0])
            c = Circle(radius=0.42, color=MUTED, stroke_width=2, fill_color=PANEL, fill_opacity=1).move_to(p)
            t = VGroup(Text(str(i + 1), font=MONO, font_size=26, color=INK), Text(d, font=UI, font_size=16, color=MUTED))
            t.arrange(DOWN, buff=0.02).move_to(c)
            ring.add(VGroup(c, t))
        return ring

    def a5(self):
        self.step(1)
        head, pts = self.points("A5 · Weekdays", [
            "Ask what day it is today: 1 means Monday, 2 means Tuesday, 5 means Friday etc.",
            "Ask for a number of days, e.g. 54",
            "Output: It will be xth day of the week after 54 days from today"])
        with self.voice(N["a5a"]):
            self.play(FadeIn(head))
            self.play(FadeIn(pts[0]))
        with self.voice(N["a5b"], caption=CAP["a5b"]):
            self.play(FadeIn(pts[1]), FadeIn(pts[2]))
        def opt(letter, how, shows):
            return VGroup(Text(letter, font=UI, font_size=28, color=ACCENT, weight=BOLD), caption(how, 26, INK),
                          Text(shows, font=MONO, font_size=26, color=INK))
        oa = opt("A", "the number + 'th'", "6th   1th   2th   3th")
        ob = opt("B", "proper endings (needs if: Unit 2)", "6th   1st   2nd   3rd")
        for i, o in enumerate((oa, ob)):
            o[0].move_to([-6.0, 0, 0])
            o[1].move_to([-5.5, 0, 0], aligned_edge=LEFT)
            o[2].move_to([0.9, 0, 0], aligned_edge=LEFT)
            o.shift(DOWN * i * 0.6)
        xth = VGroup(caption("“xth”: two readings", 28, ACCENT).move_to([-6.2, 0.75, 0], aligned_edge=LEFT), oa, ob)
        xth.next_to(pts, DOWN, buff=0.55).set_x(0)
        ask = caption("Ask your TA or instructor which one.  This video uses A.", 26, ACCENT)
        ask.next_to(xth, DOWN, buff=0.4).set_x(0)
        with self.voice(N["a5c"], caption=CAP["a5c"]):
            self.play(FadeIn(xth[0]))
            self.play(FadeIn(oa, shift=RIGHT * 0.2))
            self.wait(3)
            self.play(FadeIn(ob, shift=RIGHT * 0.2))
        with self.voice(N["a5x"]):
            self.play(FadeIn(ask))
        self.clear(head, pts, xth, ask)
        ring = self.week_ring(LEFT * 3.2 + DOWN * 0.3)
        with self.voice(N["a5d"]):
            self.play(LaggedStart(*[FadeIn(d, scale=0.7) for d in ring], lag_ratio=0.15), run_time=2)
            arc = CurvedArrow(ring[6].get_center() + UP * 0.45, ring[0].get_center() + LEFT * 0.45, angle=-PI / 3,
                              color=ACCENT)
            self.play(Create(arc))
        marker = Circle(radius=0.5, color=ACCENT, stroke_width=6).move_to(ring[0])
        work = VGroup(VGroup(code_chip("54 // 7", 28), caption("→ 7 full weeks: back to Monday", 26)).arrange(RIGHT, buff=0.25),
                      VGroup(code_chip("54 % 7", 28), caption("→ 5 extra days", 26)).arrange(RIGHT, buff=0.25)
                      ).arrange(DOWN, buff=0.4, aligned_edge=LEFT).move_to(RIGHT * 3.0 + UP * 0.6)
        with self.voice(N["a5e"]):
            self.play(Create(marker))
            self.play(Rotate(marker, angle=-TAU, about_point=ring.get_center()), run_time=2)
            self.play(FadeIn(work[0]))
        with self.voice(N["a5f"]):
            self.play(FadeIn(work[1]))
            for i in range(1, 6):
                self.play(marker.animate.move_to(ring[i]), run_time=0.6)
                self.wait(0.15)
            res = caption("Monday + 54 days  →  Saturday, day 6", 28, ACCENT).next_to(work, DOWN, buff=0.5)
            self.play(FadeIn(res))
        self.clear(ring, arc, marker, work, res)
        self.step(2)
        flow = flow_boxes(["Get today, days", "Work out the new day", "Print"], fs=28).move_to(UP * 2.3)
        c1 = card_ipo(width=6.0, code_fs=19).next_to(flow, DOWN, buff=0.4).to_edge(LEFT, buff=0.4)
        c2 = card_remainder(width=7.0, code_fs=19).next_to(flow, DOWN, buff=0.4).to_edge(RIGHT, buff=0.4)
        with self.voice(N["a5g"]):
            for i, b in enumerate(flow[0]):
                self.play(FadeIn(b, shift=UP * 0.2), *([GrowArrow(flow[1][i - 1])] if i else []), run_time=0.6)
            self.tr.set_step(self, 3)
            self.play(FadeIn(c1), FadeIn(c2))
            self.play(Circumscribe(c2.code[2], color=ACCENT, buff=0.05))
        self.clear(flow, c1, c2)
        self.step(4)
        first = first_line(FILE_A5_NAIVE, "# Assignment 5")
        ed, mem, sh, wt = lab_layout(self, FILE_A5_NAIVE, FILE, first=first, last=last_line(FILE_A5_NAIVE),
                                     mode="T", ed_fs=15, mem_fs=17, label_w=1.3, box_w=1.4, sh_fs=15, sh_w=7.9,
                                     top=TOP, hidden=True)
        for n in (first, first + 3, first + 5):
            ed.show_lines(n, n)
        with self.voice(N["a5h"]):
            self.play(FadeIn(ed), FadeIn(mem), FadeIn(sh))
            self.tr.set_step(self, 5)
            ed.type_lines(self, first + 1, first + 2, cps=30)
            ed.type_line(self, first + 4, cps=16)
            ed.type_line(self, first + 6, cps=40)
        steps = [s for s in trace(FILE_A5_NAIVE, ["1", "54"], path="C:/DISC112 Labs/" + FILE) if s.line > first]
        with self.voice(N["a5i"]):
            sh.restart(self, FILE)
            for st in steps:
                wt.step(st, pause=0.05)
            self.play(ed.clear_pointer())
        with self.voice(N["a5j"], caption=CAP["a5j"]):
            self.play(Circumscribe(sh.content[-1], color=TYPE_COL["str"], buff=0.05), run_time=1.5)
        self.step(6)
        with self.voice(N["a5k"]):
            self.play(sh.reset(), mem.reset())
            sh.restart(self, FILE)
            for st in [s for s in trace(FILE_A5_NAIVE, ["2", "54"]) if s.line > first]:
                wt.step(st, pause=0.05)
            self.play(ed.clear_pointer())
        with self.voice(N["a5l"]):
            self.play(Circumscribe(sh.content[-1], color=RED, buff=0.05), run_time=1.5)
            self.play(Circumscribe(mem.row("later"), color=RED, buff=0.05), run_time=1.2)
        self.a5_state = (ed, mem, sh, wt, first)

    def a5_bug(self):
        ed, mem, sh, wt, first = self.a5_state
        self.tr.set_step(self, 0)
        self.play(FadeOut(VGroup(ed, mem, mem.contents(), sh, sh.content)))
        paper = RoundedRectangle(corner_radius=0.12, width=12.6, height=5.9, fill_color="#fbf6e6", fill_opacity=1,
                                 stroke_color="#c9bf9f", stroke_width=2).move_to(DOWN * 0.45)
        ink = "#3a3020"

        def pl(t, fs=30, col=ink):
            return Text(t, font=MONO, font_size=fs, color=col)

        l1 = pl("(today + days) % 7      today = 2, days = 54")
        l2 = pl("(2 + 54) % 7  =  56 % 7  =  0    Sunday → 0", col="#b02020")
        g = VGroup(l1, l2).arrange(DOWN, buff=0.35, aligned_edge=LEFT).move_to(paper.get_top() + DOWN * 1.0)
        g.align_to(paper, LEFT).shift(RIGHT * 0.4)
        if g.width > paper.width - 0.8:
            g.scale_to_fit_width(paper.width - 0.8).align_to(paper, LEFT).shift(RIGHT * 0.4)
        with self.voice(N["b5a"]):
            self.play(FadeIn(paper))
            self.play(FadeIn(l1))
        with self.voice(N["b5b"]):
            self.play(FadeIn(l2))
        rng = pl("% 7  gives  0, 1, 2, 3, 4, 5, 6   (never 7)", 28).next_to(l2, DOWN, buff=0.45, aligned_edge=LEFT)
        with self.voice(N["b5c"]):
            self.play(FadeIn(rng))
            self.wait(1)
        self.play(FadeOut(VGroup(l1, l2, rng)))
        q = pl("Sheet: 1 means Monday ...  but which number is Sunday?", 28)
        oa = pl("A  Sunday = 7  (days 1 to 7):  0 is a bug, fix the formula", 26)
        ob = pl("B  Sunday = 0  (days 0 to 6):  (today + days) % 7 works", 26)
        ob2 = pl("and this run prints: It will be 0th day of the week ...", 26)
        ask = pl("Ask your TA or instructor.  This video uses A.", 28, "#8a5a00")
        opts = VGroup(q, oa, ob, ob2, ask).arrange(DOWN, buff=0.32, aligned_edge=LEFT)
        opts.move_to(paper.get_top() + DOWN * 0.45, aligned_edge=UP).align_to(paper, LEFT).shift(RIGHT * 0.4)
        ob2.align_to(ob, LEFT).shift(RIGHT * 3 * char_width(26))
        ask.shift(DOWN * 0.2)
        with self.voice(N["b5o1"]):
            self.play(FadeIn(q))
        with self.voice(N["b5o2"], caption=CAP["b5o2"]):
            self.play(FadeIn(oa, shift=RIGHT * 0.2))
            self.wait(3.5)
            self.play(FadeIn(ob, shift=RIGHT * 0.2))
            self.wait(2)
            self.play(FadeIn(ob2))
        with self.voice(N["b5o3"]):
            self.play(FadeIn(ask))
        self.play(FadeOut(opts))
        s1 = pl("1.  today - 1         Mon 1 → 0  ...  Sun 7 → 6")
        s2 = pl("2.  (... + days) % 7  →  0 to 6")
        s3 = pl("3.  ... + 1           →  1 to 7")
        steps3 = VGroup(s1, s2, s3).arrange(DOWN, buff=0.35, aligned_edge=LEFT).move_to(paper.get_top() + DOWN * 1.3)
        steps3.align_to(paper, LEFT).shift(RIGHT * 0.4)
        for key, m in (("b5d", s1), ("b5e", s2), ("b5f", s3)):
            with self.voice(N[key]):
                self.play(FadeIn(m, shift=RIGHT * 0.2))
        code = code_chip("later = (today - 1 + days) % 7 + 1", 32).next_to(steps3, DOWN, buff=0.45).set_x(0)
        with self.voice(N["b5g"]):
            self.play(FadeIn(code))
        c1 = pl("Tue:  (2 - 1 + 54) % 7 + 1  =  55 % 7 + 1  =  6 + 1  =  7", 26, "#206020")
        c2 = pl("Mon:  (1 - 1 + 54) % 7 + 1  =  54 % 7 + 1  =  5 + 1  =  6", 26, "#206020")
        VGroup(c1, c2).arrange(DOWN, buff=0.2, aligned_edge=LEFT).next_to(code, DOWN, buff=0.35).set_x(-0.3)
        k1 = Text("✓", font=UI, font_size=30, color="#206020").next_to(c1, RIGHT, buff=0.3)
        k2 = Text("✓", font=UI, font_size=30, color="#206020").next_to(c2, RIGHT, buff=0.3)
        with self.voice(N["b5h"]):
            self.play(FadeIn(c1), FadeIn(k1))
        with self.voice(N["b5i"]):
            self.play(FadeIn(c2), FadeIn(k2))
        self.wait(0.5)
        self.clear(paper, steps3, code, c1, c2, k1, k2)
        # ---- the full check with the fixed program
        self.step(6)
        ed, mem, sh, wt = lab_layout(self, FILE_A5, FILE, first=first, last=last_line(FILE_A5), mode="T",
                                     ed_fs=15, mem_fs=17, label_w=1.3, box_w=1.4, sh_fs=15, sh_w=7.9, top=TOP)
        steps = [s for s in trace(FILE_A5, ["2", "54"], path="C:/DISC112 Labs/" + FILE) if s.line > first]
        with self.voice(N["a5m"]):
            self.play(FadeIn(ed), FadeIn(mem), FadeIn(sh))
            sh.restart(self, FILE)
        wt.step(steps[0], say=N["a5c1"], pause=0.3)
        wt.step(steps[1], say=N["a5c2"], pause=0.3)
        self.multi(wt, steps[2], N["a5c3"], ["today", "days"], pause=0.3)
        self.multi(wt, steps[3], N["a5c4"], ["later", "days"], pause=0.3, cap=CAP["a5c4"])
        with self.voice(N["a5n"]):
            self.play(ed.clear_pointer())
            self.play(Circumscribe(sh.content[-1], color=TYPE_COL["str"], buff=0.05), run_time=1.5)
        self.clear_all()

    # ================================================================== profit margin
    def pm(self):
        self.step(1)
        head, pts = self.points("Profit Margin Analyzer", [
            "Ask for the selling price, then the cost price",
            "Profit = selling price − cost price",
            "Profit margin = profit as a percentage of the selling price",
            "Show all four values with labels"])
        with self.voice(N["pma"]):
            self.play(FadeIn(head))
            self.play(FadeIn(pts[0]))
        with self.voice(N["pmb"]):
            self.play(LaggedStart(*[FadeIn(p) for p in pts[1:]], lag_ratio=0.5), run_time=2)
        with self.voice(N["pmc"]):
            self.play(Circumscribe(pts[3], color=ACCENT, buff=0.06))
        self.clear(head, pts)
        # ---- by hand: a bar
        sell = Rectangle(width=10, height=0.8, fill_color=TYPE_COL["int"], fill_opacity=0.3, stroke_color=TYPE_COL["int"])
        sell.move_to(UP * 1.2)
        sl = caption("selling price  Rs. 500", 28, INK).next_to(sell, UP, buff=0.2)
        cost = Rectangle(width=8, height=0.8, fill_color=MUTED, fill_opacity=0.35, stroke_color=MUTED)
        cost.next_to(sell, DOWN, buff=0.4).align_to(sell, LEFT)
        prof = Rectangle(width=2, height=0.8, fill_color=TYPE_COL["str"], fill_opacity=0.4, stroke_color=TYPE_COL["str"])
        prof.next_to(cost, RIGHT, buff=0)
        cl = caption("cost price  Rs. 400", 26, INK).move_to(cost)
        pl_ = caption("profit 100", 24, INK).move_to(prof)
        with self.voice(N["pmd"]):
            self.play(FadeIn(sell), FadeIn(sl))
            self.play(FadeIn(cost), FadeIn(cl))
            self.play(FadeIn(prof), FadeIn(pl_))
        frac = VGroup(caption("100 ÷ 500 = 0.2", 32, INK), caption("0.2 × 100 = 20%", 32, ACCENT)).arrange(DOWN, buff=0.3)
        frac.next_to(cost, DOWN, buff=0.6)
        with self.voice(N["pme"]):
            self.play(FadeIn(frac[0]))
            self.play(FadeIn(frac[1]))
        self.clear(sell, sl, cost, prof, cl, pl_, frac)
        self.step(2)
        flow = flow_boxes(["Get 2 prices", "Profit, margin", "Print 4 lines"], fs=28).move_to(UP * 2.3)
        c1 = card_ipo(width=6.5, code_fs=20).next_to(flow, DOWN, buff=0.45).to_edge(LEFT, buff=0.4)
        c2 = card_formula(width=6.6, code_fs=20).next_to(flow, DOWN, buff=0.45).to_edge(RIGHT, buff=0.4)
        with self.voice(N["pmf"]):
            for i, b in enumerate(flow[0]):
                self.play(FadeIn(b, shift=UP * 0.2), *([GrowArrow(flow[1][i - 1])] if i else []), run_time=0.6)
            self.tr.set_step(self, 3)
            self.play(FadeIn(c1), FadeIn(c2))
        self.clear(flow, c1, c2)
        self.step(4)
        first = first_line(FILE_PM, "# Profit Margin")
        ed, mem, sh, wt = self.pm_layout(FILE_PM, first, hidden=True)
        for n in (first, first + 3, first + 6):
            ed.show_lines(n, n)
        with self.voice(N["pmg"]):
            self.play(FadeIn(ed), FadeIn(mem), FadeIn(sh))
            self.tr.set_step(self, 5)
            ed.type_lines(self, first + 1, first + 2, cps=26)
            ed.type_lines(self, first + 4, first + 5, cps=18)
        with self.voice(N["pmh"]):
            ed.type_lines(self, first + 7, first + 10, cps=32, gap=0.1)
        self.step(6)
        steps = [s for s in trace(FILE_PM, ["500", "400"], path="C:/DISC112 Labs/" + FILE) if s.line > first]
        with self.voice(N["pmi"]):
            sh.restart(self, FILE)
        keys = ["pmc1", "pmc2", "pmc3", "pmc4", "pmc5", "pmc6", "pmc7", "pmc8"]
        uses = {"pmc3": ["selling_price", "cost_price"], "pmc4": ["profit", "selling_price"]}
        looks = {"pmc5": "selling_price", "pmc6": "cost_price", "pmc7": "profit", "pmc8": "margin"}
        for st, key in zip(steps, keys):
            if key in uses:
                self.multi(wt, st, N[key], uses[key], pause=0.3)
            else:
                with self.voice(N[key], caption=CAP.get(key)):
                    wt.step(st, lookup=looks.get(key), pause=0.3)
        self.play(ed.clear_pointer())
        self.wait(0.5)
        self.clear_all()

    def pm_layout(self, code, first, hidden=False):
        return lab_layout(self, code, FILE, first=first, last=last_line(code), mode="B", ed_w=7.7, ed_fs=16,
                          mem_fs=16, label_w=2.0, box_w=1.5, mem_h=3.0, sh_fs=14, top=TOP, hidden=hidden)

    def pm_bug(self):
        self.tr.set_step(self, 0)
        first = first_line(FILE_PM_BUG, "# Profit Margin")
        ed, mem, sh, wt = self.pm_layout(FILE_PM_BUG, first)
        steps = [s for s in trace(FILE_PM_BUG, ["500", "400"], path="C:/DISC112 Labs/" + FILE) if s.line > first]
        with self.voice(N["bpa"]):
            self.play(FadeIn(ed), FadeIn(mem), FadeIn(sh))
            sh.restart(self, FILE)
            for st in steps:
                wt.step(st, pause=0.05)
            self.play(ed.clear_pointer())
        with self.voice(N["bpb"]):
            self.play(Circumscribe(sh.content[-1], color=RED, buff=0.05), run_time=1.5)
            self.play(Circumscribe(ed.line(first + 5), color=RED, buff=0.04))
        with self.voice(N["bpc"]):
            self.play(Create(s := ed.span_of(first + 5, "cost_price", color=RED)))
            self.play(Circumscribe(mem.row("cost_price"), color=RED, buff=0.05), run_time=1.2)
        with self.voice(N["bpd"]):
            self.play(FadeOut(s))
            ed.replace_line(self, first + 5, "margin = profit / selling_price * 100")
            self.play(sh.reset(), mem.reset())
            sh.restart(self, FILE)
            for st in [s for s in trace(FILE_PM, ["500", "400"]) if s.line > first]:
                wt.step(st, pause=0.02, fly_inputs=False)
            self.play(ed.clear_pointer())
            self.play(Circumscribe(sh.content[-1], color=TYPE_COL["str"], buff=0.05))
        self.wait(0.5)
        self.clear_all(keep_tracker=False)

    # ------------------------------------------------------------------ recap
    def recap(self):
        head = caption("Recap", 40, ACCENT).to_edge(UP, buff=0.5)
        rows = [
            VGroup(caption("One file:", 26), code_chip("L9A-2029-11-001.py", 22),
                   caption("a # heading per problem,", 26), code_chip("'''", 22), caption("to switch off", 26)),
            VGroup(caption("Before you submit:  remove every", 26, ACCENT), code_chip("'''", 22),
                   caption(",  so every problem runs", 26, ACCENT)),
            VGroup(code_chip("this_year = 2026", 22), code_chip("rate = 277.19", 22),
                   caption("fixed values in a box at the top", 26)),
            VGroup(code_chip("print(sentence1 + ' ' + sentence2)", 22), caption("long messages in pieces", 26)),
            VGroup(code_chip("round(41578.5)", 22), caption("→ 41578: an exact half goes to the even neighbour", 26)),
            VGroup(code_chip("(today - 1 + days) % 7 + 1", 22), caption("days numbered 1 to 7", 26)),
            VGroup(code_chip("profit / selling_price * 100", 22), caption("and test more than one example", 26)),
            VGroup(caption("Sheet unclear?  Know the options, then ask your TA or instructor", 26, ACCENT)),
        ]
        for r in rows:
            r.arrange(RIGHT, buff=0.25)
        rows = VGroup(*rows).arrange(DOWN, buff=0.22, aligned_edge=LEFT).next_to(head, DOWN, buff=0.35)
        if rows.width > 13.2:
            rows.scale_to_fit_width(13.2)
        self.play(FadeIn(head))
        for key, i in (("rc1", 0), ("rc2", 2), ("rc3", 3), ("rc4", 4), ("rc5", 5), ("rc6", 6), ("rc6b", 7)):
            with self.voice(N[key]) as dur:
                t0 = self.renderer.time
                self.play(FadeIn(rows[i], shift=RIGHT * 0.3), run_time=0.7)
                if key == "rc1":
                    self.at(t0, dur, N[key], "Before you submit")
                    self.play(FadeIn(rows[1], shift=RIGHT * 0.3), run_time=0.7)
        nxt = caption("Next:  Unit 2 · Comparisons, if and else", 30, MUTED).to_edge(DOWN, buff=0.5)
        with self.voice(N["rc7"]):
            self.play(FadeIn(nxt))
        self.wait(1.5)
        self.play(FadeOut(VGroup(head, rows, nxt)))


if __name__ == "__main__":
    for k, v in N.items():
        print(f"[{k}] {v}\n")
