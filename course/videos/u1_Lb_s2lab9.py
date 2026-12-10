"""Unit 1 · Lab guide L1b — Section 2 Lab 9: Concatenation, Calculator, Invoice.  Builds on: all of Unit 1 + L1.0.

One long video, chapters per task. Each task follows the six-step routine (step tracker from L1.0), then a bug hunt.
S2 Lab 9 is marked by automated checking: separate file per task (T1-L9-<roll>.py), prompt then input on the next
line (input('Prompt:\\n')), output must match the template exactly.

Honesty notes (also in the final report):
- Invoice: 100 * 0.08 is 8.0, so the program prints "Rs. 8.0" and "Rs. 108.0"; the sheet shows "Rs. 8" / "Rs. 108".
  Instructor ruling: don't pick one. The program keeps Python's own output; the chapter "Rs. 8.0 or Rs. 8?" shows
  the options (a) as is, (b) int(), (c) round(), on tax 8.0 and on a price of 120 (tax 9.6, where they differ),
  then tells students to ask their TA or instructor which output is expected.
  (Price 120, not 95: 95 * 0.08 is 7.6000000000000005, which would mix float noise into the comparison.)
- Task 1: the sheet gives test data but no sample output; the video says so and reads "appropriate spaces" as one
  space between each pair of words.
- Header: the sheet asks for your group partner's name and ID too; the video says to add them if you have a
  partner, and to ask the TA if unsure whether the lab is done in pairs.

Render:  ..\\.venv\\Scripts\\manim -qh u1_Lb_s2lab9.py S2Lab9Guide
"""
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent.parent))
from engine.idle import *              # noqa: E402,F403
from engine.tracer import trace        # noqa: E402
from engine.l1bc_helpers import *      # noqa: E402,F403
from engine.l1_helpers import step_tracker, rewrite_editor, TOP_SAFE   # noqa: E402
import engine.l1bc_helpers as _l1bc    # noqa: E402

N = dict(
    # ---- intro
    intro="This is the lab guide for Section 2, Lab 9. It has three tasks: joining five words into a sentence, "
          "a simple calculator, and an invoice generator.",
    intro2="Have a go at the lab yourself first. Then use this video to check your work, or to get unstuck. "
           "Each task has its own chapters, so you can jump straight to the part you need.",
    intro3="For every task, we'll follow the six steps from the video on how to tackle a lab task. "
           "Understand, break it down, spot the patterns, plan, build, and check. "
           "This strip shows which step we're on. And each task ends with a bug hunt.",
    # ---- the lab's rules
    r1="Before task one, some rules from the lab sheet. This lab is marked by automated checking. "
       "A program compares your output with the expected output, character by character.",
    r2="So one extra space, or one missing space, makes a line count as wrong, even when the maths is perfect. "
       "That's why the sheet keeps saying: watch out for spaces.",
    r3="Rule two: a separate file for each task, uploaded separately. Each file name is the task number, "
       "then L nine, then your roll number. For Ali Khan, task one is T one, dash, L nine, dash, "
       "two zero two nine, dash, one one, dash, zero zero one, dot p y.",
    r4="Rule three: at the very top of each file, comments with your name and ID. "
       "Then a comment with the task, before its code.",
    r4b="The sheet also mentions a group partner. If you work with a partner, add their name and ID as well. "
        "If you're not sure whether this lab is done in pairs, ask your TA.",
    r5="Rule four is about prompts. The sheet shows each prompt on its own line, and the user types the answer "
       "on the next line. To do that, end the prompt with backslash n, from video one point seven. "
       "Backslash n means: new line.",
    r6="Without backslash n, the answer is typed on the same line as the prompt. With it, the answer goes underneath, "
       "exactly like the sheet.",
    # ---- task 1
    t1a="Task one: string concatenation. Step one: understand. The program asks for five words, one at a time. "
        "Each time, the prompt is Enter Word, colon, and the word is typed on the next line.",
    t1b="Then it joins all five words into one string, with spaces in the right places, "
        "stores that in its own variable, and prints it.",
    t1c="The sheet gives two sets of test data. For this task, it doesn't show the expected output. "
        "It only says: appropriate spaces. Reading that as one space between each pair of words, "
        "the first set should give this: five prompts, five words, and then the sentence. "
        "Suleman Dawood School of Business.",
    t1d="Look closely at the spaces. There's exactly one space between each pair of words. "
        "None at the start, and none at the end.",
    t1e="Let's draw it. Five words, each one a separate string.",
    t1f="To make the sentence, we join them, left to right, and put a space in each gap. "
        "Five words means four gaps, so four spaces.",
    t1g="And the result is one string: the sentence.",
    t1h="Step two: break it down. Three small jobs. Get the five words. Join them. Print the result. "
        "Each one can be built and tested on its own.",
    t1i="Step three: spot the patterns. Get some values, work something out, show the result. "
        "That's the Input, process, output pattern, from video one point seven.",
    t1j="Here, the process is joining strings with plus, from video one point five. Remember: plus adds no spaces "
        "of its own. Suleman plus Dawood gives Suleman Dawood squashed together, with no gap.",
    t1k="Each space is a string you add yourself: quote, space, quote. Suleman, plus a space, plus Dawood, "
        "gives Suleman, space, Dawood.",
    t1l="Step four: plan. Under the header, write the steps as comments. Get five words. "
        "Join them, with a space between each pair. Print the sentence.",
    t1m="Step five: build, a bit at a time. We leave room under each comment for its code.",
    t1n="First, the five inputs. word1 gets input, with the prompt Enter Word, colon, backslash n.",
    t1o="The other four lines are the same. Copy the line, paste it four times, and change the number "
        "in each variable name.",
    t1p="Before writing anything else, run it. Save, press F5, and type the first set of test words.",
    t1q="Each prompt is on its own line, with the word typed underneath. And memory shows five boxes, "
        "each holding one word, as a string. This part works, so we move on.",
    t1r="Under the second comment, the join. sentence gets word1, plus a space, plus word2, plus a space, "
        "and so on, up to word5.",
    t1s="Count the spaces in the code: four, one in each gap. Nothing before the first word, and nothing after the last.",
    t1t="Under the last comment: print sentence. No quotes, because we want what's inside the box.",
    t1u="Step six: check. We run the whole program with the first test words, and follow it line by line.",
    t1c1="Line five. input shows the prompt, Enter Word, colon. Because of backslash n, the cursor moves to the next line. "
         "The user types Suleman, and it's stored in word1, as a string.",
    t1c2="Line six. The same prompt again. Dawood goes into word2.",
    t1c3="Line seven. School goes into word3.",
    t1c4="Line eight. The word of goes into word4.",
    t1c5="Line nine. Business goes into word5.",
    t1c6="Line eleven. Right side first. Python looks up all five words, and joins them, with a space in each gap. "
         "Then it stores the whole string in sentence.",
    t1c7="Line thirteen prints what's in sentence.",
    t1v="Now compare with what we expect, character by character. Same words, same capitals, "
        "and one space in each gap. It matches.",
    t1w="And the second set of test words: Salman bin Abdulaziz Al Saud. That matches too. Task one is done.",
    # ---- task 1 bug hunt
    b1a="Bug hunt. Here's a version many students write first. It runs without any error message. "
        "Can you spot the problem? Pause the video if you like.",
    b1b="Let's run it with the first test words.",
    b1c="Suleman Dawood School of Business, all squashed together. Plus joined the five strings exactly as they were, "
        "and none of them contains a space. The automated checker would mark this wrong.",
    b1d="The fix: a quote, space, quote, in each gap. Run it again, and now it matches.",
    b1e="A tip for later. Spaces are invisible, so when your output looks right but is marked wrong, "
        "look for a missing space, or an extra one at the start or the end.",
    # ---- task 2
    t2a="Task two: a simple calculator. Step one: understand. The program asks for two numbers. "
        "The prompts are First Number, colon, and Second Number, colon. Again, each answer goes on the next line.",
    t2b="Then it works out the sum, the difference, the product, the first number to the power of the second, "
        "the division, and the quotient and the remainder. Each one is stored in a variable with a meaningful name.",
    t2c="With nine and four, the output must be exactly these six lines.",
    t2d="Each line mixes fixed words with numbers. The words never change. The numbers come from the user, "
        "or from a calculation. And there's exactly one space on each side of every number.",
    t2e="Look at the last two lines. Nine divided by four is two point two five. And the same division, "
        "split into a whole part and a left-over part: quotient two, remainder one.",
    t2f="Here's a picture of that last line, like the sweets from video one point four. "
        "Nine sweets, packed into boxes of four.",
    t2g="Two full boxes. That's the quotient: how many whole fours fit into nine. In Python, nine, "
        "floor divided by four.",
    t2h="And one sweet left over. That's the remainder. In Python, nine, percent, four.",
    t2i="Ordinary division, nine slash four, gives the exact answer: two point two five. "
        "Slash always gives a float.",
    t2j="Step two: break it down. Get two numbers. Do seven calculations, one line each. Then print six lines.",
    t2k="Step three: the patterns. The whole task is Input, process, output, again.",
    t2l="And the quotient and remainder are the Remainder tricks pattern, from video one point four: "
        "floor division counts the full groups, and percent gives what's left over.",
    t2m="Here's every operator this task needs, with its answer for nine and four. "
        "Work them out by hand first, so you know what the program should say.",
    t2n="Step four: plan. Three comments under the header: get two numbers, calculate, and show the results.",
    t2o="Step five: build. First, the two inputs. input always gives a string, so we wrap it in int, "
        "to turn it into a whole number. That's from video one point seven.",
    t2p="Next, the seven calculations, one per line. Each name says what the box holds: "
        "total, difference, product, power, division, quotient, and remainder.",
    t2q="Run it now, with nine and four, before writing any print lines, and look at memory.",
    t2r="Every value matches our table. And look at the type tags. division is a float, two point two five, "
        "because slash always gives a float. The rest are ints.",
    t2s="Now the output. The file is getting long, so from here we look at its lower part. "
        "Line sixteen prints the first result line.",
    t2t="Read it piece by piece. The words The sum of, with a space at the end. Then str of num1, because a number "
        "must become a string before plus can join it. Then space, and, space. Then num2. Then space, is, space. "
        "And the total.",
    t2u="The other five lines have the same shape. Only the words and the variables change. "
        "The power and division lines start with the number itself, and the last line uses quotient and remainder.",
    t2v="Step six: check. Run it with nine and four, and follow every line.",
    t2c1="Line five. The prompt First Number, colon, appears. The user types nine. input gives the string nine, "
         "int turns it into the whole number nine, and it's stored in num1.",
    t2c2="Line six. Second Number. Four goes into num2, also as an int.",
    t2c3="Line eight. total gets nine plus four: thirteen.",
    t2c4="Line nine. difference gets nine minus four: five.",
    t2c5="Line ten. product gets nine times four: thirty six.",
    t2c6="Line eleven. power gets nine to the power of four. Nine times nine times nine times nine: "
         "six thousand five hundred and sixty one.",
    t2c7="Line twelve. division gets nine divided by four: two point two five. A float.",
    t2c8="Line thirteen. quotient gets nine floor divided by four: two.",
    t2c9="Line fourteen. remainder gets nine percent four: one.",
    t2w="Now the lower part of the file, with the print lines. Printing doesn't change any box, "
        "so memory stays as it is from here on.",
    t2c10="Line sixteen. Python looks up num1, num2 and total, turns each one into a string, "
          "joins all the pieces, and prints: The sum of nine and four is thirteen.",
    t2c11="Line seventeen. The difference of nine and four is five.",
    t2c12="Line eighteen. The product of nine and four is thirty six.",
    t2c13="Line nineteen. Nine raised to the power of four is six thousand five hundred and sixty one.",
    t2c14="Line twenty. str of the float two point two five is the string two point two five. "
          "So the line ends with two point two five, exactly as the sheet shows.",
    t2c15="Line twenty one. Where quotient is two, with a remainder of one.",
    t2x="Compare with the sheet, line by line. Every word, every space, and every number matches. Task two is done.",
    # ---- task 2 bug hunt
    b2a="Bug hunt. In this version, the two inputs have no int around them. Let's run it with nine and four.",
    b2b="Python stops, with an error. Read the last line first. TypeError: unsupported operand types for minus: "
        "str and str. Python can't subtract one string from another.",
    b2c="The lines above the message show where it stopped: line nine, the difference.",
    b2d="But line nine isn't where the mistake is. Look at memory. num1 and num2 hold strings, with quotes. "
        "And line eight ran without any error: plus glued the two strings together, so total holds the string "
        "nine four.",
    b2e="So the cause is on lines five and six, where int is missing. The error only showed up later, at the first "
        "line that can't work with strings. When you read an error, also ask: where did this value come from?",
    b2f="The fix: wrap each input in int. Run it again, and memory holds whole numbers.",
    # ---- task 3
    t3a="Task three: an invoice generator. Step one: understand. First, store the sales tax rate, eight percent, "
        "in a variable.",
    t3b="Then ask for the item cost, and the profit margin, each with its prompt, and the answer on the next line.",
    t3c="The item price is the cost plus the profit margin. The sales tax is the price times the tax rate. "
        "And the total invoice is the price plus the tax.",
    t3d="With a cost of eighty and a margin of twenty, the sheet expects these five lines.",
    t3e="Notice that the profit margin here is an amount in rupees, twenty rupees, not a percentage. "
        "And every line has the same shape: a label, space, equals, space, R s dot, space, and the amount.",
    t3f="Let's draw the invoice, and work it out by hand first.",
    t3g="The cost is eighty rupees. Add the twenty rupee margin, and the item price is one hundred.",
    t3h="Eight percent of one hundred: eight out of every hundred. So the tax is eight rupees.",
    t3i="And the customer pays the price plus the tax: one hundred and eight rupees.",
    t3j="Step two: break it down. Store the tax rate. Get the cost and the margin. Do three calculations. "
        "Print five lines.",
    t3k="Step three: the patterns. Input, process, output, once more.",
    t3l="And the calculations are sentences on the sheet, turned into code. That's the Formula from words pattern, "
        "from video one point eight. Work one example out by hand, write the formula, and check that the code "
        "gives the same answer. Eight percent becomes zero point zero eight.",
    t3m="Step four: plan. The sheet asks for the tax rate first, so it goes straight under the header. "
        "Then three comments: get the cost and the margin, calculate, and show the invoice.",
    t3n="Step five: build. tax rate gets zero point zero eight. Then the two inputs, each wrapped in int, "
        "because the sheet's sample uses whole rupees: eighty, and twenty.",
    t3o="Then the three formulas, straight from the hand working. price is cost plus margin. "
        "tax is price times tax rate. total is price plus tax.",
    t3p="Run it with eighty and twenty, before writing the prints.",
    t3q="Price one hundred, tax eight, total one hundred and eight: the same as our hand working. "
        "But look at the tags. tax and total are floats: eight point zero, and one hundred and eight point zero. "
        "Multiplying by a float, zero point zero eight, gives a float.",
    t3r="Now the five print lines. Each one is a label, joined to the number with str.",
    t3s="Run it.",
    t3t="Three lines match the sheet. But the sheet says R s dot eight, and we printed eight point zero. "
        "And one hundred and eight point zero, where the sheet says one hundred and eight.",
    # ---- 8.0 or 8?
    f1="So which is right? The maths is the same either way. The difference is the type. "
       "tax holds the float eight point zero, and str of eight point zero is the string eight point zero, "
       "decimal point and all.",
    f2="The sheet doesn't say how it wants the amounts shown. It only shows a sample. "
       "So let's look at the options you have, and what each one really prints. "
       "Option a: leave it as Python gives it. The tax line says R s dot eight point zero.",
    f3="Option b uses int. So far, you've used int on a string from input, like int of the string nine. "
       "int also works on a float. It keeps the whole part, and drops the decimals. "
       "int of eight point zero is eight. And int of nine point six is nine.",
    f4="Careful: int doesn't round. It just cuts off everything after the decimal point. "
       "Even nine point nine nine, which is nearly ten, becomes nine.",
    f5="So option b is str of int of tax. For the sheet's sample, it prints just eight, with no decimal point.",
    f6="Option c uses round, from video one point four. It goes to the nearest whole number. "
       "round of eight point zero is eight. And round of nine point six is ten. "
       "So option c is str of round of tax. For the sheet's sample, it also prints eight.",
    f7="For the sheet's sample, b and c look the same. But they aren't the same. Try a tax that isn't whole. "
       "A cost of one hundred, and a margin of twenty, make a price of one hundred and twenty. "
       "The tax is nine point six, and the total is one hundred and twenty nine point six.",
    f8="Now the options differ. Option a prints the real amounts: nine point six, "
       "and one hundred and twenty nine point six. Option b cuts off: nine, and one hundred and twenty nine. "
       "Option c rounds: ten, and one hundred and thirty.",
    f9="So each option has a trade-off. Option a always shows the real amounts, but for the sheet's sample "
       "it prints eight point zero, where the sheet shows eight. Options b and c match the sample, "
       "but with a tax like nine point six, the invoice no longer shows what the customer really owes, "
       "one hundred and twenty nine point six. b shows sixty paisa less, and c shows forty paisa more.",
    f10="So which one does the sheet want? It doesn't say. And some lab sheets were written by a different "
        "instructor, so nobody can promise which reading was meant. Ask your TA or instructor in the lab "
        "which output they expect, and use that one.",
    f11="For the rest of this video, the program keeps Python's own output, option a, just so you can see "
        "the real values. That isn't a ruling: use whichever one your TA asks for. If it's b or c, change only "
        "the last two print lines: put int, or round, around tax and total, inside str.",
    f12="Step six: check. Here's the finished program. Run it with eighty and twenty, and follow every line.",
    t3c1="Line four. tax rate gets zero point zero eight. A float.",
    t3c2="Line six. The prompt Item Cost, colon. The user types eighty, and int stores the whole number eighty in cost.",
    t3c3="Line seven. Profit Margin, colon. Twenty goes into margin.",
    t3c4="Line nine. price gets eighty plus twenty: one hundred.",
    t3c5="Line ten. tax gets one hundred times zero point zero eight: eight point zero. A float.",
    t3c6="Line eleven. total gets one hundred plus eight point zero: one hundred and eight point zero. "
         "An int plus a float gives a float.",
    t3c7="Line thirteen. Item Cost equals R s dot eighty.",
    t3c8="Line fourteen. Profit Margin equals R s dot twenty.",
    t3c9="Line fifteen. Item Price equals R s dot one hundred.",
    t3c10="Line sixteen. str of the float eight point zero is the string eight point zero. "
          "So it prints R s dot eight point zero.",
    t3c11="Line seventeen. Total Invoice equals R s dot one hundred and eight point zero.",
    f13="Now compare with the sheet. The first three lines match exactly. The last two match too, except for "
        "the decimals: eight point zero where the sheet shows eight, and one hundred and eight point zero "
        "where it shows one hundred and eight. That's the one thing to ask your TA about. "
        "If they want whole rupees, use option b or c in the last two lines. Task three is done.",
    # ---- task 3 bug hunt
    b3a="Last bug hunt. This version runs without an error, and every line has the right shape. "
        "Let's run it with eighty and twenty.",
    b3b="The tax line says R s dot six point four, and the total says one hundred and six point four. "
        "Our hand working said eight, and one hundred and eight. Something is wrong, "
        "but there's no error message to point at a line.",
    b3c="Is the tax line wrong, or a line before it? This is the time for a debug print, from video one point ten. "
        "Right after the tax line, print the tax, with the word DEBUG, so it's easy to spot, "
        "and easy to delete later.",
    b3d="Run it again. DEBUG tax: six point four, already wrong straight after line ten. By hand, "
        "the tax should be eight. So the bug is on the tax line, or above it.",
    b3e="And there it is. The tax is worked out from cost, eighty, instead of price, one hundred. "
        "The sheet says: multiply the price by the tax rate. Eight percent of eighty is six point four.",
    b3f="The fix: price times tax rate. Delete the debug print, run it once more, and the last two lines "
        "say eight point zero, and one hundred and eight point zero, matching the hand working again.",
    # ---- recap
    rc1="Let's recap Lab 9. Every task followed the same routine: understand, break it down, spot the patterns, "
        "plan, build a bit at a time, and check against the sheet.",
    rc2="One file per task, named with the task, the lab, and your roll number, with your name and ID at the top.",
    rc3="Backslash n at the end of a prompt puts the answer on the next line.",
    rc4="Plus joins strings exactly as they are. Every space is one you add yourself.",
    rc5="int before maths, and str before joining. Floor division gives the quotient, percent gives the remainder, "
        "and slash always gives a float.",
    rc6="Percent means out of a hundred. And when the sheet's sample doesn't match what Python prints, "
        "like eight point zero and eight, look at every option: as it is, int, or round. "
        "Then ask your TA or instructor which output they expect.",
    rc7="Next: the guide for Section 2, Lab 9A.",
)

CAP = dict(
    f1="So which is right? The maths is the same either way. The difference is the type. "
       "tax holds the float 8.0, and str(8.0) is the string '8.0', decimal point and all.",
    r3="Rule two: a separate file for each task, uploaded separately. Each file name is the task number, "
       "then L9, then your roll number. For Ali Khan, task one is T1-L9-2029-11-001.py.",
    t3e="Notice that the profit margin here is an amount in rupees, twenty rupees, not a percentage. "
        "And every line has the same shape: a label, space, equals, space, Rs., space, and the amount.",
    t3t="Three lines match the sheet. But the sheet says Rs. 8, and we printed 8.0. "
        "And 108.0, where the sheet says 108.",
    f2="The sheet doesn't say how it wants the amounts shown. It only shows a sample. "
       "So let's look at the options you have, and what each one really prints. "
       "Option a: leave it as Python gives it. The tax line says Rs. 8.0.",
    f3="Option b uses int. So far, you've used int on a string from input, like int('9'). "
       "int also works on a float. It keeps the whole part, and drops the decimals. "
       "int(8.0) is 8. And int(9.6) is 9.",
    f4="Careful: int doesn't round. It just cuts off everything after the decimal point. "
       "Even 9.99, which is nearly 10, becomes 9.",
    f5="So option b is str(int(tax)). For the sheet's sample, it prints just 8, with no decimal point.",
    f6="Option c uses round, from video 1.4. It goes to the nearest whole number. "
       "round(8.0) is 8. And round(9.6) is 10. So option c is str(round(tax)). "
       "For the sheet's sample, it also prints 8.",
    f7="For the sheet's sample, b and c look the same. But they aren't the same. Try a tax that isn't whole. "
       "A cost of 100, and a margin of 20, make a price of 120. The tax is 9.6, and the total is 129.6.",
    f8="Now the options differ. Option a prints the real amounts: 9.6, and 129.6. "
       "Option b cuts off: 9, and 129. Option c rounds: 10, and 130.",
    f9="So each option has a trade-off. Option a always shows the real amounts, but for the sheet's sample "
       "it prints 8.0, where the sheet shows 8. Options b and c match the sample, "
       "but with a tax like 9.6, the invoice no longer shows what the customer really owes, Rs. 129.6. "
       "b shows 60 paisa less, and c shows 40 paisa more.",
    f13="Now compare with the sheet. The first three lines match exactly. The last two match too, except for "
        "the decimals: 8.0 where the sheet shows 8, and 108.0 where it shows 108. "
        "That's the one thing to ask your TA about. If they want whole rupees, use option b or c "
        "in the last two lines. Task three is done.",
    t3c7="Line thirteen. Item Cost = Rs. 80.", t3c8="Line fourteen. Profit Margin = Rs. 20.",
    t3c9="Line fifteen. Item Price = Rs. 100.",
    t3c10="Line sixteen. str of the float 8.0 is the string '8.0'. So it prints Rs. 8.0.",
    t3c11="Line seventeen. Total Invoice = Rs. 108.0.",
    b3b="The tax line says Rs. 6.4, and the total says 106.4. Our hand working said 8, and 108. "
        "Something is wrong, but there's no error message to point at a line.",
    b3d="Run it again. DEBUG tax: 6.4, already wrong straight after line ten. By hand, "
        "the tax should be 8. So the bug is on the tax line, or above it.",
    b3e="And there it is. The tax is worked out from cost, 80, instead of price, 100. "
        "The sheet says: multiply the price by the tax rate. 8% of 80 is 6.4.",
    b3f="The fix: price times tax rate. Delete the debug print, run it once more, and the last two lines "
        "say 8.0, and 108.0, matching the hand working again.",
    rc6="Percent means out of a hundred. And when the sheet's sample doesn't match what Python prints, "
        "like 8.0 and 8, look at every option: as it is, int, or round. "
        "Then ask your TA or instructor which output they expect.",
    t1c4="Line eight. The word 'of' goes into word4.",
    b1c="SulemanDawoodSchoolofBusiness, all squashed together. Plus joined the five strings exactly as they were, "
        "and none of them contains a space. The automated checker would mark this wrong.",
    t1j="Here, the process is joining strings with plus, from video 1.5. Remember: plus adds no spaces "
        "of its own. 'Suleman' + 'Dawood' gives SulemanDawood, with no gap.",
    b2d="But line nine isn't where the mistake is. Look at memory. num1 and num2 hold strings, with quotes. "
        "And line eight ran without any error: plus glued the two strings together, so total holds the string '94'.",
)

F1 = "T1-L9-2029-11-001.py"
F2 = "T2-L9-2029-11-001.py"
F3 = "T3-L9-2029-11-001.py"
HEAD = "# Name: Ali Khan\n# ID: 2029-11-001\n"

T1_PLAN = HEAD + """# Task 1: String Concatenation
# get five words
# join them, with a space between each pair
# print the sentence
"""
T1 = HEAD + """# Task 1: String Concatenation
# get five words
word1 = input('Enter Word:\\n')
word2 = input('Enter Word:\\n')
word3 = input('Enter Word:\\n')
word4 = input('Enter Word:\\n')
word5 = input('Enter Word:\\n')
# join them, with a space between each pair
sentence = word1 + ' ' + word2 + ' ' + word3 + ' ' + word4 + ' ' + word5
# print the sentence
print(sentence)
"""
T1_BUG = T1.replace("sentence = word1 + ' ' + word2 + ' ' + word3 + ' ' + word4 + ' ' + word5",
                    "sentence = word1 + word2 + word3 + word4 + word5")
WORDS1 = ["Suleman", "Dawood", "School", "of", "Business"]
WORDS2 = ["Salman", "bin", "Abdulaziz", "Al", "Saud"]

T2_PLAN = HEAD + """# Task 2: Simple Calculator
# get two numbers
# calculate
# show the results
"""
T2 = HEAD + """# Task 2: Simple Calculator
# get two numbers
num1 = int(input('First Number:\\n'))
num2 = int(input('Second Number:\\n'))
# calculate
total = num1 + num2
difference = num1 - num2
product = num1 * num2
power = num1 ** num2
division = num1 / num2
quotient = num1 // num2
remainder = num1 % num2
# show the results
print('The sum of ' + str(num1) + ' and ' + str(num2) + ' is ' + str(total))
print('The difference of ' + str(num1) + ' and ' + str(num2) + ' is ' + str(difference))
print('The product of ' + str(num1) + ' and ' + str(num2) + ' is ' + str(product))
print(str(num1) + ' raised to the power of ' + str(num2) + ' is ' + str(power))
print(str(num1) + ' divided by ' + str(num2) + ' is ' + str(division))
print('Where quotient is ' + str(quotient) + ' with a remainder of ' + str(remainder))
"""
T2_BUG = T2.replace("int(input('First Number:\\n'))", "input('First Number:\\n')").replace(
    "int(input('Second Number:\\n'))", "input('Second Number:\\n')")
T2_OUT = ["The sum of 9 and 4 is 13", "The difference of 9 and 4 is 5", "The product of 9 and 4 is 36",
          "9 raised to the power of 4 is 6561", "9 divided by 4 is 2.25", "Where quotient is 2 with a remainder of 1"]

T3_PLAN = HEAD + """# Task 3: Invoice Generator
tax_rate = 0.08
# get the cost and the profit margin
# calculate
# show the invoice
"""
T3_RAW = HEAD + """# Task 3: Invoice Generator
tax_rate = 0.08
# get the cost and the profit margin
cost = int(input('Item Cost:\\n'))
margin = int(input('Profit Margin:\\n'))
# calculate
price = cost + margin
tax = price * tax_rate
total = price + tax
# show the invoice
print('Item Cost = Rs. ' + str(cost))
print('Profit Margin = Rs. ' + str(margin))
print('Item Price = Rs. ' + str(price))
print('8% Sales Tax = Rs. ' + str(tax))
print('Total Invoice = Rs. ' + str(total))
"""
T3 = T3_RAW          # instructor ruling: print the values as Python gives them (Rs. 8.0 / Rs. 108.0)
T3_BUG = T3.replace("tax = price * tax_rate", "tax = cost * tax_rate")
T3_DEBUG = T3_BUG.replace("tax = cost * tax_rate\n", "tax = cost * tax_rate\nprint('DEBUG tax: ' + str(tax))\n")
T3_OUT = ["Item Cost = Rs. 80", "Profit Margin = Rs. 20", "Item Price = Rs. 100", "8% Sales Tax = Rs. 8",
          "Total Invoice = Rs. 108"]
T3_REAL = ["Item Cost = Rs. 80", "Profit Margin = Rs. 20", "Item Price = Rs. 100", "8% Sales Tax = Rs. 8.0",
           "Total Invoice = Rs. 108.0"]     # what Python really prints (checked against the trace)

TOP = TOP_SAFE - 0.08        # walkthrough screens start below the tucked step tracker


class SentenceMemory(_l1bc.FitMemory):
    """FitMemory, except that `sentence` gets a full-width box on its own line under its label, so the whole
    string is readable (the engine's value_text would cut a value this long short with an ellipsis)."""
    WIDE = ("sentence",)

    def __init__(self, *a, **kw):
        super().__init__(*a, **kw)
        self.extra = 0                   # rows taken up by the second line of wide entries

    def _row_pos(self, i):
        return super()._row_pos(i + self.extra)

    def _full(self, v, box):
        val = Text(repr(v), font=MONO, font_size=self.fs, color=TYPE_COL.get(type(v).__name__, INK))
        if val.width > box.width - 0.2:
            val.scale_to_fit_width(box.width - 0.2)
        return val.move_to(box)

    def set_var(self, name, v):
        if name not in self.WIDE:
            return super().set_var(name, v)
        if name not in self.rows:
            pos = self._row_pos(len(self.rows))
            label = Text(name, font=MONO, font_size=self.fs, color=INK).move_to(pos, aligned_edge=LEFT)
            tag = self._make_tag(v).next_to(label, RIGHT, buff=0.2)
            box = RoundedRectangle(corner_radius=0.08, width=self.bg.width - 0.4, height=self.box_h,
                                   stroke_color=MUTED, stroke_width=2, fill_color=BG, fill_opacity=1)
            box.move_to([self.bg.get_left()[0] + 0.2, pos[1] - self.row_h, 0], aligned_edge=LEFT)
            val = self._full(v, box)
            self.rows[name] = dict(label=label, box=box, value=val, tag=tag, v=v)
            self.extra += 1
            return LaggedStart(FadeIn(label, shift=RIGHT * 0.2), Create(box), FadeIn(val), FadeIn(tag),
                               lag_ratio=0.25, run_time=1.5)
        r = self.rows[name]
        new_val = self._full(v, r["box"])
        anims = [FadeOut(r["value"], shift=UP * 0.3), FadeIn(new_val, shift=UP * 0.3),
                 ShowPassingFlash(SurroundingRectangle(r["box"], color=ACCENT, buff=0.04, stroke_width=5),
                                  time_width=0.6)]
        r["value"], r["v"] = new_val, v
        return AnimationGroup(*anims, run_time=1.3)

    def reset(self):
        self.extra = 0
        return super().reset()


_l1bc.FitMemory = SentenceMemory      # lab_layout builds its memory panel from this name


def outputs_of(steps):
    return [t for st in steps for k, t in st.output if k == "out"]


class S2Lab9Guide(NarratedScene):
    def construct(self):
        self.tr = step_tracker(tucked=True)
        for title, part in [("Intro", self.intro), ("The lab's rules", self.rules),
                            ("Task 1: String Concatenation", self.task1), ("Task 1: build and check", self.task1_build),
                            ("Task 1 bug hunt: missing spaces", self.task1_bug),
                            ("Task 2: Simple Calculator", self.task2), ("Task 2: build", self.task2_build),
                            ("Task 2: check", self.task2_check),
                            ("Task 2 bug hunt: a missing int()", self.task2_bug),
                            ("Task 3: Invoice Generator", self.task3), ("Task 3: build", self.task3_build),
                            ("Task 3: Rs. 8.0 or Rs. 8?", self.task3_round), ("Task 3: check", self.task3_check),
                            ("Task 3 bug hunt: tax on the wrong amount", self.task3_bug),
                            ("Recap", self.recap)]:
            self.chapter(title)
            part()

    # ------------------------------------------------------------------ shared bits
    def clear(self, *mobs):
        self.play(FadeOut(Group(*mobs)))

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

    def quick(self, wt, steps, fly_inputs=True, pause=0.1):
        """A plain run (not a dry run): the same pictures as Walkthrough.step, about twice as fast.
        Used where the students have already followed the lines one by one and just watch the program run."""
        s = self
        for st in steps:
            s.play(wt.ed.point_to(st.line), run_time=0.35)
            typed = None
            for kind, text in st.output:
                wt.sh.write(s, text, kind, type_speed=0.09, run_time=0.3)
                if kind == "in":
                    typed = wt.sh.last_written()
            if st.error:
                bar = wt.ed.flash_line(st.line)
                s.add(bar)
                for line in st.error_lines or ["Traceback (most recent call last):\n", st.error + "\n"]:
                    wt.sh.write(s, line, "err", run_time=0.4)
                s.play(FadeOut(bar))
                return
            changed = [k for k, v in st.after.items() if k not in st.before or st.before[k] != v
                       or type(st.before[k]) is not type(v)]
            for name in changed:
                anim = wt.mem.set_var(name, st.after[name])
                if fly_inputs and typed is not None and len(typed):
                    ghost = typed.copy()
                    s.add(ghost)
                    s.play(ghost.animate.move_to(wt.mem.box(name).get_center()).set_opacity(0), anim, run_time=0.9)
                    s.remove(ghost)
                    typed = None
                else:
                    s.play(anim, run_time=0.6)
            s.wait(pause)

    def head(self, text):
        return caption(text, 34, ACCENT).move_to([0, TOP - 0.35, 0])

    def understand(self, title, points, lines, keys, win_w=5.6, win_fs=17,
                   win_title="Sample run (from the lab sheet)"):
        """Step 1 screen: the task in a few bullet points (left) and the sample run (right)."""
        head = self.head(title)
        pts = task_points(points, fs=24, width=6.9)
        win = expected_window(lines, title=win_title, width=win_w, fs=win_fs)
        pts.next_to(head, DOWN, buff=0.5).to_edge(LEFT, buff=0.5)
        win.next_to(head, DOWN, buff=0.4).to_edge(RIGHT, buff=0.45)
        if win.get_bottom()[1] < -3.85:
            win.scale_to_fit_height(win.get_top()[1] + 3.85)
            win.next_to(head, DOWN, buff=0.4).to_edge(RIGHT, buff=0.45)
        return head, pts, win

    def multi(self, wt, st, say, names, pause=0.6, caption_text=None):
        """A walkthrough step for a line that reads several variables: outline all their boxes first."""
        with self.voice(say, caption=caption_text):
            self.play(wt.ed.point_to(st.line), run_time=0.8)
            boxes = outline_vars(wt.mem, [n for n in names if n in wt.mem.rows])
            self.play(Create(boxes), run_time=0.8)
            wt.step(st, pause=0.2)
            self.play(FadeOut(boxes), run_time=0.4)
            self.wait(pause)

    def compare(self, sh, expected, anchor_mob, side=DOWN, label="The sheet:", note=None):
        """The expected lines (from the sheet, or worked out from it) on a panel; `note` adds a line under them."""
        ex = VGroup(*[Text(t, font=MONO, font_size=20, color=INK) for t in expected]).arrange(DOWN, buff=0.12,
                                                                                            aligned_edge=LEFT)
        lab = caption(label, 22, MUTED)
        box = VGroup(lab, ex, *([note] if note is not None else [])).arrange(DOWN, buff=0.15, aligned_edge=LEFT)
        bg = SurroundingRectangle(box, buff=0.2, corner_radius=0.1, fill_color=PANEL, fill_opacity=1,
                                  stroke_color=TYPE_COL["str"], stroke_width=2)
        g = VGroup(bg, box).set_z_index(9)
        return g

    # ------------------------------------------------------------------ intro
    def intro(self):
        card = title_card("UNIT 1 · LAB GUIDE", "Section 2 Lab 9", "Concatenation · Calculator · Invoice")
        # the three tasks appear as the narration names them; then each one's chapters
        tasks = [("Task 1", "String Concatenation", ["String Concatenation", "build and check", "bug hunt"]),
                 ("Task 2", "Simple Calculator", ["Simple Calculator", "build", "check", "bug hunt"]),
                 ("Task 3", "Invoice Generator", ["Invoice Generator", "build", "Rs. 8.0 or Rs. 8?", "check",
                                                  "bug hunt"])]
        tiles, chaps = VGroup(), VGroup()
        for kicker, title, chs in tasks:
            txt = VGroup(caption(kicker, 24, ACCENT), caption(title, 28, INK)).arrange(DOWN, buff=0.12)
            bg = RoundedRectangle(corner_radius=0.12, width=4.0, height=1.25, fill_color=PANEL, fill_opacity=1,
                                  stroke_color=ACCENT, stroke_width=2)
            txt.move_to(bg)
            tiles.add(VGroup(bg, txt))
            chaps.add(VGroup(*[caption("·  " + c, 22, MUTED) for c in chs]).arrange(DOWN, buff=0.12,
                                                                                       aligned_edge=LEFT))
        tiles.arrange(RIGHT, buff=0.35).move_to(DOWN * 0.7)
        for t, c in zip(tiles, chaps):
            c.next_to(t, DOWN, buff=0.3).align_to(t, LEFT).shift(RIGHT * 0.25)
        chap_lab = caption("Chapters for each task:", 22, MUTED).next_to(tiles, UP, buff=0.25).align_to(tiles, LEFT)
        try_first = caption("Try the lab yourself first.  Then check your work here.", 26, INK)
        try_first.next_to(card, DOWN, buff=0.35).shift(UP * 2.4)    # under the card once it has moved up
        with self.voice(N["intro"]):
            self.play(FadeIn(card, shift=UP * 0.3), run_time=1.0)
            self.play(card.animate.shift(UP * 2.4), run_time=0.8)
            self.wait(2.4)
            self.play(FadeIn(tiles[0], shift=UP * 0.2), run_time=0.6)
            self.wait(2.2)
            self.play(FadeIn(tiles[1], shift=UP * 0.2), run_time=0.6)
            self.wait(0.9)
            self.play(FadeIn(tiles[2], shift=UP * 0.2), run_time=0.6)
        with self.voice(N["intro2"]):
            self.play(FadeIn(try_first), run_time=0.8)
            self.wait(4.4)
            self.play(FadeIn(chap_lab), LaggedStart(*[FadeIn(c, shift=DOWN * 0.15) for c in chaps], lag_ratio=0.3),
                      run_time=1.8)
        self.play(FadeOut(VGroup(tiles, chaps, chap_lab, try_first)), card.animate.shift(DOWN * 1.0).set_opacity(0.35))
        tr = step_tracker()
        tr.move_to(DOWN * 0.8)
        with self.voice(N["intro3"]):
            self.play(FadeIn(tr))
            for i in range(1, 7):
                tr.set_step(self, i, run_time=0.5)
                self.wait(0.35)
            self.wait(0.5)
            tr.set_step(self, 0)
            self.play(FadeOut(card), tr.animate.move_to([0, 3.93 - tr.height / 2, 0]))
        self.remove(tr)
        self.add(self.tr)        # the same strip, now tucked
        self.play(FadeOut(self.tr))

    # ------------------------------------------------------------------ rules
    def rules(self):
        head = caption("The lab's rules", 40, ACCENT).to_edge(UP, buff=0.45)
        fs = 30
        cw = char_width(fs)
        exp_s = "The sum of 9 and 4 is 13"
        you_s = "The sum of 9 and 4 is  13"
        lab_e = caption("expected:", 26, MUTED)
        lab_y = caption("your output:", 26, MUTED)
        x0 = -3.0
        a1 = np.array([x0, 1.2, 0])
        a2 = np.array([x0, 0.3, 0])
        exp = mono_markup([(exp_s, INK)], fs, a1)
        you = mono_markup([(you_s, INK)], fs, a2)
        lab_e.next_to(a1, LEFT, buff=0.3)
        lab_y.next_to(a2, LEFT, buff=0.3)
        with self.voice(N["r1"]):
            self.play(FadeIn(head))
            self.play(FadeIn(lab_e), FadeIn(exp))
            self.play(FadeIn(lab_y), FadeIn(you))
        # the extra space is column 22 of `you`
        c = 22
        gap = Rectangle(width=cw * 0.9, height=0.5, stroke_color=RED, stroke_width=3).move_to(
            [a2[0] + (c + 1) * cw, a2[1], 0])
        cross = Text("✗", font=UI, font_size=40, color=RED).next_to(you, RIGHT, buff=0.5)
        note = caption("one extra space  →  the line is wrong", 28, RED).next_to(you, DOWN, buff=0.6)
        with self.voice(N["r2"]):
            self.play(Create(gap))
            self.play(FadeIn(cross), FadeIn(note))
        self.play(FadeOut(VGroup(lab_e, exp, lab_y, you, gap, cross, note)))

        files = VGroup()
        for t in ("T1", "T2", "T3"):
            name = Text(f"{t}-L9-2029-11-001.py", font=MONO, font_size=28, color=INK)
            icon = VGroup(RoundedRectangle(corner_radius=0.05, width=0.36, height=0.46, fill_color=WHITE,
                                           fill_opacity=1, stroke_width=0),
                          Text("py", font=MONO, font_size=14, color="#2f6fd6"))
            icon[1].move_to(icon[0])
            files.add(VGroup(icon, name).arrange(RIGHT, buff=0.25))
        files.arrange(DOWN, buff=0.35, aligned_edge=LEFT).move_to(UP * 0.4)
        parts = VGroup(caption("task", 22, ACCENT), caption("lab", 22, ACCENT), caption("roll number", 22, ACCENT))
        nm = files[0][1]
        parts[0].next_to(nm[0:2], UP, buff=0.2)
        parts[1].next_to(nm[3:5], UP, buff=0.2)
        parts[2].next_to(nm[6:17], UP, buff=0.2)
        with self.voice(N["r3"], caption=CAP["r3"]):
            self.play(LaggedStart(*[FadeIn(f, shift=RIGHT * 0.2) for f in files], lag_ratio=0.4), run_time=1.6)
            self.play(LaggedStart(*[FadeIn(p) for p in parts], lag_ratio=0.5), run_time=1.5)
        self.play(FadeOut(VGroup(files, parts)))

        ed = IdleEditor(HEAD + "# Task 1: String Concatenation\n", F1, width=8.0, font_size=26, menu=True,
                        min_lines=3).move_to(UP * 0.3)
        with self.voice(N["r4"]):
            self.play(FadeIn(ed))
            self.play(Create(ed.span(1, 0, 16)), Create(ed.span(2, 0, 17)))
            self.play(Create(ed.span(3, 0, 30)))
        partner = VGroup(caption("Working with a partner?  Add their name and ID too.", 28, INK),
                         caption("Not sure if this lab is done in pairs?  Ask your TA.", 28, ACCENT))
        partner.arrange(DOWN, buff=0.2).next_to(ed, DOWN, buff=0.45)
        with self.voice(N["r4b"]):
            self.play(FadeIn(partner[0], shift=UP * 0.2))
            self.play(FadeIn(partner[1], shift=UP * 0.2))
        self.clear(*[m for m in self.mobjects if m is not head])

        left = IdleShell(width=6.2, rows=4, font_size=22, menu=True)
        right = IdleShell(width=6.2, rows=4, font_size=22, menu=True)
        VGroup(left, right).arrange(RIGHT, buff=0.5).shift(DOWN * 0.9)
        cl = code_chip("word1 = input('Enter Word:')", 24).next_to(left, UP, buff=0.35)
        cr = code_chip("word1 = input('Enter Word:\\n')", 24).next_to(right, UP, buff=0.35)
        xl = Text("✗", font=UI, font_size=36, color=RED).next_to(cl, LEFT, buff=0.2)
        xr = Text("✓", font=UI, font_size=36, color=TYPE_COL["str"]).next_to(cr, LEFT, buff=0.2)
        nl = cr[1][-4:-2]
        with self.voice(N["r5"]):
            self.play(FadeIn(right), FadeIn(cr))
            self.play(Circumscribe(nl, color=ACCENT, buff=0.04))
            play_outputs(self, right, trace("word1 = input('Enter Word:\\n')\n", ["Suleman"]))
        with self.voice(N["r6"]):
            self.play(FadeIn(left), FadeIn(cl))
            play_outputs(self, left, trace("word1 = input('Enter Word:')\n", ["Suleman"]))
            self.play(FadeIn(xl), FadeIn(xr))
        self.wait(0.6)
        self.clear_all(keep_tracker=False)

    # ================================================================== TASK 1
    def task1(self):
        lines = []
        for w in WORDS1:
            lines += [("Enter Word:", "out"), (w, "in")]
        lines.append(("Suleman Dawood School of Business", "out"))
        head, pts, win = self.understand(
            "Task 1 · String Concatenation",
            ["Ask for 5 words, one at a time", "Prompt: Enter Word:  (answer on the next line)",
             "Join them, with spaces, into one variable", "Print that variable"], lines, None,
            win_title="Expected run (our reading of the sheet)")
        self.step(1)
        with self.voice(N["t1a"]):
            self.play(FadeIn(head))
            self.play(FadeIn(pts[0]), FadeIn(pts[1]))
        with self.voice(N["t1b"]):
            self.play(FadeIn(pts[2]), FadeIn(pts[3]))
        test = VGroup(caption("Test data:", 22, MUTED),
                      caption("Suleman, Dawood, School, of, Business", 22, INK),
                      caption("Salman, bin, Abdulaziz, Al, Saud", 22, INK)).arrange(DOWN, buff=0.12, aligned_edge=LEFT)
        test.next_to(pts, DOWN, buff=0.6, aligned_edge=LEFT)
        with self.voice(N["t1c"]):
            self.play(FadeIn(test))
            self.play(FadeIn(win, shift=LEFT * 0.2))
            self.play(Circumscribe(win.lines[-1], color=ACCENT, buff=0.06))
        dots = Text("Suleman·Dawood·School·of·Business", font=MONO, font_size=26, color=INK)
        if dots.width > win.width:
            dots.scale_to_fit_width(win.width)
        dots.next_to(win, DOWN, buff=0.3)          # centred under the sample window, inside the frame
        for i, ch in enumerate("Suleman·Dawood·School·of·Business"):
            if ch == "·":
                dots[i].set_color(ACCENT).scale(1.6)
        with self.voice(N["t1d"]):
            self.play(FadeIn(dots))
            self.play(*[Circumscribe(dots[i], color=ACCENT, buff=0.04)
                        for i, ch in enumerate("Suleman·Dawood·School·of·Business") if ch == "·"])
        self.clear(head, pts, win, test, dots)

        # ---- picture
        def tile(t, col=TYPE_COL["str"], fs=34):
            txt = Text(t, font=MONO, font_size=fs, color=col)
            r = RoundedRectangle(corner_radius=0.1, width=txt.width + 0.35, height=0.75, stroke_color=col,
                                 stroke_width=2, fill_color=PANEL, fill_opacity=1)
            txt.move_to(r)
            return VGroup(r, txt)

        words = VGroup(*[tile(f"'{w}'") for w in WORDS1]).arrange(RIGHT, buff=0.35).shift(UP * 1.2)
        with self.voice(N["t1e"]):
            self.play(LaggedStart(*[FadeIn(w, shift=DOWN * 0.2) for w in words], lag_ratio=0.3), run_time=2)
        spaces = VGroup(*[tile("' '", ACCENT, 30) for _ in range(4)])
        row = VGroup()
        for i in range(5):
            row.add(words[i].copy())
            if i < 4:
                row.add(spaces[i])
        row.arrange(RIGHT, buff=0.12)
        if row.width > 13.4:
            row.scale_to_fit_width(13.4)
        row.shift(DOWN * 0.2)
        plus = caption("+  between every piece", 24, MUTED).next_to(row, DOWN, buff=0.3)
        count = caption("5 words  ·  4 gaps  ·  4 spaces", 28, ACCENT).next_to(plus, DOWN, buff=0.3)
        with self.voice(N["t1f"]):
            self.play(*[TransformFromCopy(words[i], row[2 * i]) for i in range(5)], run_time=1.2)
            self.play(LaggedStart(*[FadeIn(s, scale=1.3) for s in spaces], lag_ratio=0.3), run_time=1.5)
            self.play(FadeIn(plus))
            self.play(FadeIn(count))
        result = tile("'Suleman Dawood School of Business'", TYPE_COL["str"], 32).next_to(count, DOWN, buff=0.4)
        lab = caption("sentence", 26, INK).next_to(result, LEFT, buff=0.3)
        with self.voice(N["t1g"]):
            self.play(TransformFromCopy(row, result), run_time=1.2)
            self.play(FadeIn(lab))
        self.clear(words, row, plus, count, result, lab)

        # ---- break it down / patterns
        self.step(2)
        flow = flow_boxes(["Get 5 words", "Join them", "Print"], fs=30).move_to(UP * 1.6)
        with self.voice(N["t1h"]):
            for i, b in enumerate(flow[0]):
                self.play(FadeIn(b, shift=UP * 0.2), *([GrowArrow(flow[1][i - 1])] if i else []), run_time=0.8)
        self.step(3)
        card = card_ipo(used_in="all three tasks in this lab", width=8.0, code_fs=22)
        card.next_to(flow, DOWN, buff=0.45)
        with self.voice(N["t1i"]):
            self.play(FadeIn(card, shift=UP * 0.3))
            self.play(Circumscribe(card.name, color=ACCENT, buff=0.06))
        self.play(FadeOut(card))
        sh = IdleShell(width=9.0, rows=5, font_size=26, menu=True).next_to(flow, DOWN, buff=0.45)
        with self.voice(N["t1j"], caption=CAP["t1j"]):
            self.play(FadeIn(sh))
            sh.ask(self, "'Suleman' + 'Dawood'", "'SulemanDawood'")
        with self.voice(N["t1k"]):
            sh.ask(self, "'Suleman' + ' ' + 'Dawood'", "'Suleman Dawood'")
            self.play(Circumscribe(sh.content[-1], color=ACCENT, buff=0.05))
        self.clear(flow, sh, sh.content)

        # ---- plan
        self.step(4)
        ed = IdleEditor(T1_PLAN, F1, width=9.8, font_size=26, menu=True).move_to(DOWN * 0.2)
        ed.code.set_opacity(0)
        ed.numbers.set_opacity(0)
        ed.show_lines(1, 3)
        with self.voice(N["t1l"]):
            self.play(FadeIn(ed))
            ed.type_lines(self, 4, 6, cps=22)
        self.wait(0.5)
        self.play(FadeOut(ed))

    def task1_build(self):
        self.step(5)
        ed, mem, sh, wt = lab_layout(self, T1, F1, mode="C", ed_w=9.1, ed_fs=15, mem_fs=17, label_w=1.45,
                                     box_w=1.95, sh_fs=16, top=TOP, hidden=True)
        for n in (1, 2, 3, 4, 10, 12):
            ed.show_lines(n, n)
        self.t1 = (ed, mem, sh, wt)
        with self.voice(N["t1m"]):
            self.play(FadeIn(ed), FadeIn(mem), FadeIn(sh))
        with self.voice(N["t1n"]):
            ed.type_line(self, 5, cps=12)
            self.play(Create(nl := ed.span_of(5, "\\n")))
            self.wait(0.6)
            self.play(FadeOut(nl))
        with self.voice(N["t1o"]):
            ed.type_lines(self, 6, 9, cps=30, gap=0.1)
            self.play(*[Circumscribe(ed.line(n)[4], color=ACCENT, buff=0.03) for n in range(5, 10)])
        part = "\n".join(T1.split("\n")[:9]) + "\n"
        steps = trace(part, WORDS1, path="C:/DISC112 Labs/" + F1)
        with self.voice(N["t1p"]):
            sh.restart(self, F1)
            self.quick(wt, steps)
            self.play(ed.clear_pointer())
        with self.voice(N["t1q"]):
            self.play(Circumscribe(VGroup(*[mem.row(f"word{i}") for i in range(1, 6)]), color=ACCENT, buff=0.06),
                      run_time=1.5)
        with self.voice(N["t1r"]):
            ed.type_line(self, 11, cps=16)
        sp = VGroup(*[ed.span_of(11, "' '", occurrence=k) for k in range(4)])
        with self.voice(N["t1s"]):
            self.play(LaggedStart(*[Create(s) for s in sp], lag_ratio=0.4), run_time=1.6)
            self.wait(1)
            self.play(FadeOut(sp))
        with self.voice(N["t1t"]):
            ed.type_line(self, 13, cps=12)

        # ---- check
        self.step(6)
        with self.voice(N["t1u"]):
            self.play(sh.reset(), mem.reset())
        sh.restart(self, F1)
        steps = trace(T1, WORDS1, path="C:/DISC112 Labs/" + F1)
        for st, key in zip(steps[:5], ("t1c1", "t1c2", "t1c3", "t1c4", "t1c5")):
            if key == "t1c4":
                with self.voice(N[key], caption=CAP["t1c4"]):
                    wt.step(st, pause=0.3)
            else:
                wt.step(st, say=N[key], pause=0.4)
        self.multi(wt, steps[5], N["t1c6"], [f"word{i}" for i in range(1, 6)])
        wt.step(steps[6], say=N["t1c7"], lookup="sentence")
        sheet = self.compare(sh, ["Suleman Dawood School of Business"], sh, label="Expected:")
        sheet.next_to(sh.body, UP, buff=0.1).align_to(sh.body, RIGHT).shift(LEFT * 0.2)
        tick = Text("✓", font=UI, font_size=40, color=TYPE_COL["str"]).next_to(sheet, LEFT, buff=0.2).set_z_index(9)
        with self.voice(N["t1v"]):
            self.play(ed.clear_pointer())
            self.play(FadeIn(sheet))
            self.play(Circumscribe(sh.content[-1], color=ACCENT, buff=0.05), FadeIn(tick))
        self.play(FadeOut(VGroup(sheet, tick)))
        steps2 = trace(T1, WORDS2, path="C:/DISC112 Labs/" + F1)
        with self.voice(N["t1w"]):
            self.play(sh.reset(), mem.reset())
            sh.restart(self, F1)
            self.quick(wt, steps2)
            self.play(ed.clear_pointer())
            self.play(Circumscribe(sh.content[-1], color=TYPE_COL["str"], buff=0.05))
        self.wait(0.5)
        self.clear_all()

    def task1_bug(self):
        ed, mem, sh, wt = lab_layout(self, T1_BUG, F1, mode="C", ed_w=9.1, ed_fs=15, mem_fs=17, label_w=1.45,
                                     box_w=1.95, sh_fs=16, top=TOP, min_lines=13)
        bar = pause_bar(26).next_to(sh.body, UP, buff=0.1).align_to(sh.body, RIGHT).shift(LEFT * 0.3)
        bar.set_z_index(9)
        with self.voice(N["b1a"]):
            self.tr.set_step(self, 0)
            self.play(FadeIn(ed), FadeIn(mem), FadeIn(sh))
            self.play(FadeIn(bar))
        self.wait(2.5)
        self.play(FadeOut(bar))
        steps = trace(T1_BUG, WORDS1, path="C:/DISC112 Labs/" + F1)
        with self.voice(N["b1b"]):
            sh.restart(self, F1)
            self.quick(wt, steps)
            self.play(ed.clear_pointer())
        with self.voice(N["b1c"], caption=CAP["b1c"]):
            self.play(Circumscribe(sh.content[-1], color=RED, buff=0.05), run_time=1.5)
            self.play(Create(r := ed.span_of(11, "word1 + word2 + word3 + word4 + word5", color=RED)))
            self.wait(1)
        with self.voice(N["b1d"]):
            self.play(FadeOut(r))
            ed.replace_line(self, 11, "sentence = word1 + ' ' + word2 + ' ' + word3 + ' ' + word4 + ' ' + word5")
            self.play(sh.reset(), mem.reset())
            sh.restart(self, F1)
            self.quick(wt, trace(T1, WORDS1), fly_inputs=False)
            self.play(ed.clear_pointer())
            self.play(Circumscribe(sh.content[-1], color=TYPE_COL["str"], buff=0.05))
        self.say(N["b1e"])
        self.clear_all()

    # ================================================================== TASK 2
    def task2(self):
        lines = [("First Number:", "out"), ("9", "in"), ("Second Number:", "out"), ("4", "in")]
        lines += [(t, "out") for t in T2_OUT]
        head, pts, win = self.understand(
            "Task 2 · Simple Calculator",
            ["Prompts: First Number:  and  Second Number:", "Each answer on the next line",
             "Sum, difference, product, power, division", "Quotient (//) and remainder (%)",
             "Each in a variable with a meaningful name", "Print six lines exactly as shown"], lines, None,
            win_w=5.9, win_fs=17)
        self.step(1)
        with self.voice(N["t2a"]):
            self.play(FadeIn(head))
            self.play(FadeIn(pts[0]), FadeIn(pts[1]))
        with self.voice(N["t2b"]):
            self.play(LaggedStart(*[FadeIn(p) for p in pts[2:]], lag_ratio=0.5), run_time=2.5)
        with self.voice(N["t2c"]):
            self.play(FadeIn(win, shift=LEFT * 0.2))
            self.play(Circumscribe(VGroup(*win.lines[4:]), color=ACCENT, buff=0.06))
        # numbers in the expected lines, marked
        marks = VGroup()
        nums = [("9", 0), ("4", 0), ("13", 0), ("9", 0), ("4", 0), ("5", 0), ("9", 0), ("4", 0), ("36", 0)]
        cw = char_width(17)
        k = win.width / win.width
        for li, t in enumerate(T2_OUT):
            import re
            for mt in re.finditer(r"\d+(\.\d+)?", t):
                g = win.lines[4 + li]
                a, b = mt.start(), mt.end()
                marks.add(SurroundingRectangle(VGroup(*g[a - t[:a].count(" "):b - t[:b].count(" ")]),
                                               color=ACCENT, buff=0.03, stroke_width=2))
        with self.voice(N["t2d"]):
            self.play(LaggedStart(*[Create(m) for m in marks], lag_ratio=0.1), run_time=2)
        with self.voice(N["t2e"]):
            self.play(FadeOut(marks))
            self.play(Circumscribe(win.lines[8], color=ACCENT, buff=0.05))
            self.play(Circumscribe(win.lines[9], color=ACCENT, buff=0.05))
        self.clear(head, pts, win)

        # ---- picture: nine sweets, boxes of four
        sweets = VGroup(*[Circle(radius=0.22, fill_color="#ff8fb1", fill_opacity=1, stroke_color=WHITE, stroke_width=2)
                          for _ in range(9)]).arrange(RIGHT, buff=0.25).shift(UP * 1.8)
        with self.voice(N["t2f"]):
            self.play(LaggedStart(*[FadeIn(s, scale=0.5) for s in sweets], lag_ratio=0.15), run_time=1.6)
        boxes = VGroup(*[RoundedRectangle(corner_radius=0.12, width=2.5, height=0.8, stroke_color="#c8a06a",
                                          stroke_width=4) for _ in range(2)]).arrange(RIGHT, buff=0.6)
        boxes.shift(DOWN * 0.1 + LEFT * 1.3)
        with self.voice(N["t2g"]):
            self.play(Create(boxes))
            for b in range(2):
                grp = VGroup(*sweets[4 * b:4 * b + 4])
                self.play(grp.animate.arrange(RIGHT, buff=0.15).move_to(boxes[b]), run_time=0.9)
            q = VGroup(code_chip("9 // 4", 30), caption("→  2 full boxes", 30, TYPE_COL["int"])).arrange(RIGHT, buff=0.3)
            q.next_to(boxes, DOWN, buff=0.45)
            self.play(FadeIn(q))
        with self.voice(N["t2h"]):
            self.play(sweets[8].animate.next_to(boxes, RIGHT, buff=0.7))
            self.play(Circumscribe(sweets[8], shape=Circle, color=ACCENT, buff=0.08))
            r = VGroup(code_chip("9 % 4", 30), caption("→  1 left over", 30, TYPE_COL["int"])).arrange(RIGHT, buff=0.3)
            r.next_to(q, DOWN, buff=0.3, aligned_edge=LEFT)
            self.play(FadeIn(r))
        with self.voice(N["t2i"]):
            d = VGroup(code_chip("9 / 4", 30), caption("→  2.25", 30, TYPE_COL["float"]),
                       caption("(a float)", 26, MUTED)).arrange(RIGHT, buff=0.3)
            d.next_to(r, DOWN, buff=0.3, aligned_edge=LEFT)
            self.play(FadeIn(d))
        self.wait(0.5)
        self.clear(sweets, boxes, q, r, d)

        # ---- break down / patterns
        self.step(2)
        flow = flow_boxes(["Get 2 numbers", "7 calculations", "6 print lines"], fs=30).move_to(UP * 2.3)
        with self.voice(N["t2j"]):
            for i, b in enumerate(flow[0]):
                self.play(FadeIn(b, shift=UP * 0.2), *([GrowArrow(flow[1][i - 1])] if i else []), run_time=0.8)
        self.step(3)
        c1 = card_ipo(width=6.5, code_fs=20).next_to(flow, DOWN, buff=0.45).to_edge(LEFT, buff=0.4)
        c2 = card_remainder(width=6.6, code_fs=19).next_to(flow, DOWN, buff=0.45).to_edge(RIGHT, buff=0.4)
        with self.voice(N["t2k"]):
            self.play(FadeIn(c1, shift=UP * 0.3))
        with self.voice(N["t2l"]):
            self.play(FadeIn(c2, shift=UP * 0.3))
            self.play(Circumscribe(VGroup(*c2.code[0], *c2.code[1]), color=ACCENT, buff=0.05))
        self.play(FadeOut(VGroup(c1, c2)))
        ops = [("sum", "9 + 4", "13"), ("difference", "9 - 4", "5"), ("product", "9 * 4", "36"),
               ("power", "9 ** 4", "6561"), ("division", "9 / 4", "2.25"), ("quotient", "9 // 4", "2"),
               ("remainder", "9 % 4", "1")]
        rows = VGroup()
        for word, expr, ans in ops:
            col = TYPE_COL["float"] if "." in ans else TYPE_COL["int"]
            rows.add(VGroup(caption(word, 26, INK), code_chip(expr, 26), caption(ans, 28, col)))
        for r in rows:
            r[1].move_to([-0.2, 0, 0], aligned_edge=LEFT)
            r[0].move_to([-0.6, 0, 0], aligned_edge=RIGHT)
            r[2].move_to([2.0, 0, 0], aligned_edge=LEFT)
        for i, r in enumerate(rows):
            r.shift(UP * (1.15 - i * 0.62))
        with self.voice(N["t2m"]):
            self.play(LaggedStart(*[FadeIn(r, shift=RIGHT * 0.2) for r in rows], lag_ratio=0.35), run_time=3)
        self.wait(0.5)
        self.clear(flow, rows)

        # ---- plan
        self.step(4)
        ed = IdleEditor(T2_PLAN, F2, width=9.8, font_size=26, menu=True).move_to(DOWN * 0.2)
        ed.code.set_opacity(0)
        ed.numbers.set_opacity(0)
        ed.show_lines(1, 3)
        with self.voice(N["t2n"]):
            self.play(FadeIn(ed))
            ed.type_lines(self, 4, 6, cps=22)
        self.wait(0.5)
        self.play(FadeOut(ed))

    def t2_page1(self, code=T2, hidden=False):
        return lab_layout(self, code, F2, first=1, last=14, mode="B", ed_w=6.9, ed_fs=17, mem_fs=17,
                          label_w=1.65, box_w=1.5, mem_h=4.45, sh_fs=15, top=TOP, hidden=hidden)

    def t2_page2(self, mem, sh):
        """Lower part of the file across the top; memory and shell move underneath."""
        ed = PagedEditor(T2, F2, first=15, last=21, width=13.4, font_size=16, menu=True)
        ed.move_to([-FRAME_W / 2 + 0.4, TOP, 0], aligned_edge=UL)
        return ed

    def task2_build(self):
        self.step(5)
        ed, mem, sh, wt = self.t2_page1(hidden=True)
        for n in (1, 2, 3, 4, 7):
            ed.show_lines(n, n)
        with self.voice(N["t2o"]):
            self.play(FadeIn(ed), FadeIn(mem), FadeIn(sh))
            ed.type_lines(self, 5, 6, cps=18)
            self.play(Create(s := VGroup(ed.span_of(5, "int("), ed.span_of(6, "int("))))
            self.wait(0.5)
            self.play(FadeOut(s))
        with self.voice(N["t2p"]):
            ed.type_lines(self, 8, 14, cps=26, gap=0.1)
        part = "\n".join(T2.split("\n")[:14]) + "\n"
        steps = trace(part, ["9", "4"], path="C:/DISC112 Labs/" + F2)
        with self.voice(N["t2q"]):
            sh.restart(self, F2)
            self.quick(wt, steps)
            self.play(ed.clear_pointer())
        with self.voice(N["t2r"]):
            self.play(Circumscribe(mem.row("division"), color=TYPE_COL["float"], buff=0.05), run_time=1.5)
            self.play(Circumscribe(mem.tag("division"), color=ACCENT, buff=0.04))
        # ---- page 2: the print lines
        ed2 = PagedEditor(T2, F2, first=15, last=21, width=13.4, font_size=16, menu=True, hidden=True)
        ed2.move_to([-FRAME_W / 2 + 0.4, TOP, 0], aligned_edge=UL)
        ed2.show_lines(15, 15)
        with self.voice(N["t2s"]):
            self.play(FadeOut(VGroup(ed, mem, mem.contents(), sh, sh.content)))
            self.play(FadeIn(ed2))
            ed2.type_line(self, 16, cps=22)
        sp = [ed2.span_of(16, "'The sum of '"), ed2.span_of(16, "str(num1)"), ed2.span_of(16, "' and '"),
              ed2.span_of(16, "str(num2)"), ed2.span_of(16, "' is '"), ed2.span_of(16, "str(total)")]
        out = Text("The sum of 9 and 4 is 13", font=MONO, font_size=30, color=IDLE["stdout"])
        outbg = SurroundingRectangle(out, buff=0.18, fill_color=WHITE, fill_opacity=1, stroke_width=0)
        outg = VGroup(outbg, out).next_to(ed2, DOWN, buff=0.6)
        # each piece is outlined while the narration names it (start times in seconds from the start of t2t)
        starts = [1.7, 5.0, 10.8, 12.4, 13.1, 14.7]
        with self.voice(N["t2t"]):
            self.play(FadeIn(outg))
            now = 1.0
            for i, s in enumerate(sp):
                if starts[i] > now:
                    self.wait(starts[i] - now)
                    now = starts[i]
                self.play(Create(s), run_time=0.3)
                end = starts[i + 1] if i + 1 < len(sp) else starts[i] + 1.5
                hold = max(0.2, end - now - 0.3 - 0.2)
                self.wait(hold)
                self.play(FadeOut(s), run_time=0.2)
                now += 0.3 + hold + 0.2
        with self.voice(N["t2u"]):
            self.play(FadeOut(outg))
            ed2.type_lines(self, 17, 21, cps=40, gap=0.1)
        self.wait(0.5)
        self.clear_all()

    def task2_check(self):
        self.step(6)
        ed, mem, sh, wt = self.t2_page1()
        steps = trace(T2, ["9", "4"], path="C:/DISC112 Labs/" + F2)
        with self.voice(N["t2v"]):
            self.play(FadeIn(ed), FadeIn(mem), FadeIn(sh))
        sh.restart(self, F2)
        keys = ["t2c1", "t2c2", "t2c3", "t2c4", "t2c5", "t2c6", "t2c7", "t2c8", "t2c9"]
        for st, key in zip(steps[:9], keys):
            if key in ("t2c1", "t2c2"):
                wt.step(st, say=N[key], pause=0.4)
            else:
                self.multi(wt, st, N[key], ["num1", "num2"], pause=0.3)
        # page 2: editor across the top, memory and shell underneath
        ed2 = self.t2_page2(mem, sh)
        self.play(ed.clear_pointer())
        mem_g = VGroup(mem, mem.contents())
        sh2 = IdleShell(width=7.4, rows=9, font_size=16, menu=True)
        bottom_top = ed2.get_bottom()[1] - 0.2
        sh2.move_to([FRAME_W / 2 - 0.4, -FRAME_H / 2 + 0.3, 0], aligned_edge=DR)

        class _Quiet:          # write the earlier shell lines without animating them
            def play(self, *a, **k):
                pass

            def wait(self, *a, **k):
                pass

            def add(self, *a):
                pass

            def remove(self, *a):
                pass

        sh2.restart(_Quiet(), F2)
        for st in steps[:2]:
            for kind, text in st.output:
                sh2.write(_Quiet(), text, kind)
        with self.voice(N["t2w"]):
            self.play(FadeOut(ed), FadeOut(sh), FadeOut(sh.content))
            target_h = bottom_top - (-FRAME_H / 2 + 0.3)
            self.play(mem_g.animate.scale(target_h / mem.height).move_to(
                [-FRAME_W / 2 + 0.4, -FRAME_H / 2 + 0.3, 0], aligned_edge=DL))
            self.play(FadeIn(ed2), FadeIn(sh2), FadeIn(sh2.content))
        wt2 = Walkthrough(self, ed2, mem, sh2)
        used = [["num1", "num2", "total"], ["num1", "num2", "difference"], ["num1", "num2", "product"],
                ["num1", "num2", "power"], ["num1", "num2", "division"], ["quotient", "remainder"]]
        for st, key, names in zip(steps[9:], ["t2c10", "t2c11", "t2c12", "t2c13", "t2c14", "t2c15"], used):
            self.multi(wt2, st, N[key], names, pause=0.3)
        sheet = self.compare(sh2, T2_OUT, sh2)
        sheet.scale_to_fit_width(min(sheet.width * 0.95, 5.6)).next_to(sh2, LEFT, buff=0.25).align_to(sh2, DOWN)
        with self.voice(N["t2x"]):
            self.play(ed2.clear_pointer())
            self.play(FadeIn(sheet))
            self.play(Circumscribe(VGroup(*sh2.content[-6:]), color=TYPE_COL["str"], buff=0.06), run_time=1.5)
        self.wait(0.5)
        self.clear_all()

    def task2_bug(self):
        self.tr.set_step(self, 0)
        ed, mem, sh, wt = lab_layout(self, T2_BUG, F2, first=4, last=9, mode="C", ed_w=7.6, ed_fs=17, mem_fs=18,
                                     label_w=1.6, box_w=2.2, sh_fs=16, top=TOP)
        steps = trace(T2_BUG, ["9", "4"], path="C:/DISC112 Labs/" + F2)
        with self.voice(N["b2a"]):
            self.play(FadeIn(ed), FadeIn(mem), FadeIn(sh))
            self.play(Create(s := VGroup(ed.span_of(5, "input("), ed.span_of(6, "input("))))
            self.wait(0.5)
            self.play(FadeOut(s))
            sh.restart(self, F2)
            self.quick(wt, steps[:-1])
        with self.voice(N["b2b"]):
            start = len(sh.content)
            wt.step(steps[-1])
            err = list(sh.content)[start:]        # the traceback pieces (works with or without caret lines)
            self.play(Circumscribe(sh.content[-1], color=ACCENT, buff=0.05), run_time=1.5)
        with self.voice(N["b2c"]):
            self.play(Circumscribe(VGroup(*err[:-1]), color=ACCENT, buff=0.05), run_time=1.5)
            self.play(Circumscribe(ed.line(9), color=RED, buff=0.04))
        with self.voice(N["b2d"], caption=CAP["b2d"]):
            self.play(Circumscribe(VGroup(mem.row("num1"), mem.row("num2")), color=ACCENT, buff=0.05), run_time=1.4)
            self.play(Circumscribe(mem.row("total"), color=RED, buff=0.05), run_time=1.4)
        with self.voice(N["b2e"]):
            self.play(Create(s := VGroup(ed.span_of(5, "input('First Number:\\n')", color=RED),
                                         ed.span_of(6, "input('Second Number:\\n')", color=RED))))
            self.wait(1.5)
            self.play(FadeOut(s))
        with self.voice(N["b2f"]):
            self.play(ed.clear_pointer())
            ed.replace_line(self, 5, "num1 = int(input('First Number:\\n'))")
            ed.replace_line(self, 6, "num2 = int(input('Second Number:\\n'))")
            self.play(sh.reset(), mem.reset())
            sh.restart(self, F2)
            self.quick(wt, trace("\n".join(T2.split("\n")[:9]) + "\n", ["9", "4"]))
            self.play(ed.clear_pointer())
        self.wait(0.5)
        self.clear_all()

    # ================================================================== TASK 3
    def task3(self):
        lines = [("Item Cost:", "out"), ("80", "in"), ("Profit Margin:", "out"), ("20", "in")]
        lines += [(t, "out") for t in T3_OUT]
        head, pts, win = self.understand(
            "Task 3 · Invoice Generator",
            ["Store the sales tax rate: 8%", "Prompts: Item Cost:  and  Profit Margin:",
             "Price = cost + profit margin", "Tax = price × tax rate", "Total = price + tax",
             "Print five labelled lines"], lines, None, win_w=5.4, win_fs=18)
        self.step(1)
        with self.voice(N["t3a"]):
            self.play(FadeIn(head))
            self.play(FadeIn(pts[0]))
        with self.voice(N["t3b"]):
            self.play(FadeIn(pts[1]))
        with self.voice(N["t3c"]):
            self.play(LaggedStart(*[FadeIn(p) for p in pts[2:5]], lag_ratio=0.6), run_time=2.5)
        with self.voice(N["t3d"]):
            self.play(FadeIn(pts[5]), FadeIn(win, shift=LEFT * 0.2))
            self.play(Circumscribe(VGroup(*win.lines[4:]), color=ACCENT, buff=0.06))
        with self.voice(N["t3e"], caption=CAP["t3e"]):
            self.play(Circumscribe(win.lines[5], color=ACCENT, buff=0.05))
            self.play(Circumscribe(VGroup(*win.lines[5][-6:]), color=ACCENT, buff=0.04))
        self.clear(head, pts, win)

        # ---- picture: the invoice, worked by hand
        paper = RoundedRectangle(corner_radius=0.12, width=6.0, height=5.4, fill_color="#fbf6e6", fill_opacity=1,
                                 stroke_color="#c9bf9f", stroke_width=2).shift(LEFT * 2.6 + DOWN * 0.4)
        ink = "#3a3020"
        title = Text("INVOICE", font=UI, font_size=30, color=ink, weight=BOLD).next_to(paper.get_top(), DOWN, buff=0.3)

        def line(label, amt, y):
            a = Text(label, font=UI, font_size=26, color=ink).move_to([paper.get_left()[0] + 0.4, y, 0],
                                                                     aligned_edge=LEFT)
            b = Text(amt, font=MONO, font_size=26, color=ink).move_to([paper.get_right()[0] - 0.4, y, 0],
                                                                      aligned_edge=RIGHT)
            return VGroup(a, b)

        y0 = title.get_bottom()[1] - 0.55
        l1 = line("Item Cost", "Rs. 80", y0)
        l2 = line("+ Profit Margin", "Rs. 20", y0 - 0.6)
        r1 = Line(paper.get_left() + RIGHT * 0.4, paper.get_right() + LEFT * 0.4, color=ink, stroke_width=1.5).set_y(y0 - 0.95)
        l3 = line("Item Price", "Rs. 100", y0 - 1.3)
        l4 = line("8% Sales Tax", "Rs. 8", y0 - 1.9)
        r2 = r1.copy().set_y(y0 - 2.25)
        l5 = line("Total Invoice", "Rs. 108", y0 - 2.6)
        l5[0].set_weight = None
        notes = VGroup(caption("80 + 20 = 100", 28, ACCENT), caption("8% of 100 = 8 ÷ 100 × 100 = 8", 28, ACCENT),
                       caption("100 + 8 = 108", 28, ACCENT))
        notes[0].move_to([3.6, l3.get_y(), 0])
        notes[1].move_to([3.6, l4.get_y(), 0])
        notes[2].move_to([3.6, l5.get_y(), 0])
        notes[1].become(caption("8 out of every 100  →  8", 28, ACCENT).move_to([3.6, l4.get_y(), 0]))
        with self.voice(N["t3f"]):
            self.play(FadeIn(paper), FadeIn(title))
        with self.voice(N["t3g"]):
            self.play(FadeIn(l1), FadeIn(l2))
            self.play(Create(r1))
            self.play(FadeIn(l3), FadeIn(notes[0]))
        with self.voice(N["t3h"]):
            self.play(FadeIn(l4), FadeIn(notes[1]))
        with self.voice(N["t3i"]):
            self.play(Create(r2))
            self.play(FadeIn(l5), FadeIn(notes[2]))
            self.play(Circumscribe(l5, color=ACCENT, buff=0.08))
        self.clear(paper, title, l1, l2, r1, l3, l4, r2, l5, notes)

        # ---- break down / patterns
        self.step(2)
        flow = flow_boxes(["Store tax rate", "Get cost, margin", "3 calculations", "5 print lines"], fs=28)
        flow.move_to(UP * 2.3)
        with self.voice(N["t3j"]):
            for i, b in enumerate(flow[0]):
                self.play(FadeIn(b, shift=UP * 0.2), *([GrowArrow(flow[1][i - 1])] if i else []), run_time=0.7)
        self.step(3)
        c1 = card_ipo(width=6.5, code_fs=20).next_to(flow, DOWN, buff=0.45).to_edge(LEFT, buff=0.4)
        c2 = card_formula(width=6.6, code_fs=20).next_to(flow, DOWN, buff=0.45).to_edge(RIGHT, buff=0.4)
        with self.voice(N["t3k"]):
            self.play(FadeIn(c1, shift=UP * 0.3))
        with self.voice(N["t3l"]):
            self.play(FadeIn(c2, shift=UP * 0.3))
            conv = VGroup(caption("8%", 30, INK), caption("→", 30, MUTED), caption("8 ÷ 100", 30, INK),
                          caption("→", 30, MUTED), code_chip("0.08", 30)).arrange(RIGHT, buff=0.3)
            conv.next_to(VGroup(c1, c2), DOWN, buff=0.4)
            self.play(FadeIn(conv))
        self.wait(0.5)
        self.clear(flow, c1, c2, conv)

        # ---- plan
        self.step(4)
        ed = IdleEditor(T3_PLAN, F3, width=9.8, font_size=26, menu=True).move_to(DOWN * 0.2)
        ed.code.set_opacity(0)
        ed.numbers.set_opacity(0)
        ed.show_lines(1, 3)
        with self.voice(N["t3m"]):
            self.play(FadeIn(ed))
            ed.type_lines(self, 4, 7, cps=22)
        self.wait(0.5)
        self.play(FadeOut(ed))

    def t3_layout(self, code, hidden=False, min_lines=17):
        return lab_layout(self, code, F3, mode="B", ed_w=7.2, ed_fs=17, mem_fs=17, label_w=1.6, box_w=2.0,
                          mem_h=3.55, sh_fs=15, top=TOP, hidden=hidden, min_lines=min_lines)

    def task3_build(self):
        self.step(5)
        ed, mem, sh, wt = self.t3_layout(T3_RAW, hidden=True)
        for n in (1, 2, 3, 5, 8, 12):
            ed.show_lines(n, n)
        with self.voice(N["t3n"]):
            self.play(FadeIn(ed), FadeIn(mem), FadeIn(sh))
            ed.type_line(self, 4, cps=14)
            ed.type_lines(self, 6, 7, cps=18)
        with self.voice(N["t3o"]):
            ed.type_lines(self, 9, 11, cps=14, gap=0.4)
        part = "\n".join(T3_RAW.split("\n")[:11]) + "\n"
        steps = trace(part, ["80", "20"], path="C:/DISC112 Labs/" + F3)
        with self.voice(N["t3p"]):
            sh.restart(self, F3)
            self.quick(wt, steps)
            self.play(ed.clear_pointer())
        with self.voice(N["t3q"]):
            self.play(Circumscribe(VGroup(mem.row("price"), mem.row("tax"), mem.row("total")), color=ACCENT,
                                   buff=0.05), run_time=1.5)
            self.play(Circumscribe(mem.tag("tax"), color=ACCENT, buff=0.04), Circumscribe(mem.tag("total"), color=ACCENT, buff=0.04))
        with self.voice(N["t3r"]):
            ed.type_lines(self, 13, 17, cps=30, gap=0.1)
        steps = trace(T3_RAW, ["80", "20"], path="C:/DISC112 Labs/" + F3)
        with self.voice(N["t3s"]):
            self.play(sh.reset(), mem.reset())
        sh.restart(self, F3)
        self.quick(wt, steps)
        self.play(ed.clear_pointer())
        sheet = self.compare(sh, T3_OUT, sh).scale(0.95)
        sheet.move_to(mem)          # over the memory panel, so the code and the shell stay visible
        with self.voice(N["t3t"], caption=CAP["t3t"]):
            self.play(FadeOut(mem.contents()), FadeIn(sheet))
            self.play(Circumscribe(VGroup(*sh.content[-5:-2]), color=TYPE_COL["str"], buff=0.05))
            self.play(Circumscribe(VGroup(*sh.content[-2:]), color=RED, buff=0.05),
                      Circumscribe(VGroup(*sheet[1][1][-2:]), color=RED, buff=0.05))
        self.t3 = (ed, mem, sh, wt, sheet)

    def task3_round(self):
        ed, mem, sh, wt, sheet = self.t3
        self.play(FadeOut(VGroup(ed, mem, sh, sh.content, sheet)))     # memory's rows already faded under the sheet
        head = self.head("Rs. 8.0 or Rs. 8?")
        shell = IdleShell(width=6.0, rows=9, font_size=24, menu=True)
        shell.move_to([-FRAME_W / 2 + 0.4, head.get_bottom()[1] - 0.3, 0], aligned_edge=UL)
        trim_menu(shell)

        # ---- the options card (right): what each option prints, for price 100 and for price 120
        L, T = -0.35, shell.get_top()[1]
        cx = [L + 3.85, L + 5.1, L + 6.3]                  # value columns: tax (100) | tax (120) | total (120)
        ys = [T - 1.95, T - 2.6, T - 3.25]                 # rows a, b, c
        bg = RoundedRectangle(corner_radius=0.12, width=7.0, height=3.75, fill_color=PANEL, fill_opacity=1,
                              stroke_color=ACCENT, stroke_width=2).move_to([L + 3.5, T - 1.875, 0])
        title = caption("Options for the tax and total lines", 24, ACCENT).move_to([L + 3.5, T - 0.4, 0])
        p100 = caption("price 100", 20, MUTED).move_to([cx[0], T - 0.95, 0])
        p120 = caption("price 120", 20, MUTED).move_to([(cx[1] + cx[2]) / 2, T - 0.95, 0])
        under = Line([cx[1] - 0.45, T - 1.13, 0], [cx[2] + 0.5, T - 1.13, 0], color=MUTED, stroke_width=1.5)
        sub = [caption(t, 20, MUTED).move_to([x, T - 1.35, 0]) for t, x in zip(("tax", "tax", "total"), cx)]

        def opt(letter, code, y):
            lab = caption(f"({letter})", 24, ACCENT).move_to([L + 0.25, y, 0], aligned_edge=LEFT)
            chip = code_chip(code, 20).move_to([L + 0.75, y, 0], aligned_edge=LEFT)
            return VGroup(lab, chip)

        def val(t, col_i, y):
            return Text(t, font=MONO, font_size=24, color=INK).move_to([cx[col_i], y, 0])

        rows = [opt("a", "str(tax)", ys[0]), opt("b", "str(int(tax))", ys[1]), opt("c", "str(round(tax))", ys[2])]
        v100 = [val("8.0", 0, ys[0]), val("8", 0, ys[1]), val("8", 0, ys[2])]
        v120 = [VGroup(val("9.6", 1, ys[0]), val("129.6", 2, ys[0])),
                VGroup(val("9", 1, ys[1]), val("129", 2, ys[1])),
                VGroup(val("10", 1, ys[2]), val("130", 2, ys[2]))]

        with self.voice(N["f1"], caption=CAP["f1"]):
            self.play(FadeIn(head), FadeIn(shell))
            shell.ask(self, "100 * 0.08", "8.0")
            shell.ask(self, "str(100 * 0.08)", "'8.0'")
        with self.voice(N["f2"], caption=CAP["f2"]):
            self.play(FadeIn(bg), FadeIn(title))
            self.play(FadeIn(p100), FadeIn(sub[0]))
            self.play(FadeIn(rows[0]), FadeIn(v100[0]))
        # ---- new idea: int() on a float
        new = caption("New:  int() on a float", 26, ACCENT)
        new.next_to(shell, DOWN, buff=0.3).align_to(shell, LEFT)
        rule = caption("int() cuts off the decimals. It does not round.", 24, INK)
        rule.next_to(new, DOWN, buff=0.18).align_to(shell, LEFT)
        with self.voice(N["f3"], caption=CAP["f3"]):
            self.play(shell.reset(), FadeIn(new))
            shell.ask(self, "int('9')", "9")
            shell.ask(self, "int(8.0)", "8")
            shell.ask(self, "int(9.6)", "9")
        with self.voice(N["f4"], caption=CAP["f4"]):
            shell.ask(self, "int(9.99)", "9")
            self.play(Circumscribe(shell.content[-1], color=ACCENT, buff=0.05))
            self.play(FadeIn(rule))
        with self.voice(N["f5"], caption=CAP["f5"]):
            self.play(FadeIn(rows[1]))
            self.play(FadeIn(v100[1]))
        with self.voice(N["f6"], caption=CAP["f6"]):
            self.play(shell.reset(), FadeOut(new), FadeOut(rule))
            shell.ask(self, "round(8.0)", "8")
            shell.ask(self, "round(9.6)", "10")
            self.play(FadeIn(rows[2]))
            self.play(FadeIn(v100[2]))
        # ---- a tax that isn't whole: price 120
        with self.voice(N["f7"], caption=CAP["f7"]):
            self.play(shell.reset())
            shell.ask(self, "120 * 0.08", "9.6")
            shell.ask(self, "120 + 120 * 0.08", "129.6")
            self.play(FadeIn(p120), Create(under), FadeIn(sub[1]), FadeIn(sub[2]))
        with self.voice(N["f8"], caption=CAP["f8"]):
            self.play(FadeIn(v120[0]))
            shell.ask(self, "int(129.6)", "129")
            self.play(FadeIn(v120[1]))
            shell.ask(self, "round(129.6)", "130")
            self.play(FadeIn(v120[2]))
        # the trade-off of each option, in the same neutral colour (no option is recommended)
        owes = VGroup(caption("(a)  the real amounts, but 8.0 where the sheet shows 8", 22, INK),
                      VGroup(caption("(b), (c)  match the sheet's sample,", 22, INK),
                             caption("but the real Rs. 129.6 becomes 129 or 130", 22, INK))).arrange(
            DOWN, buff=0.15, aligned_edge=LEFT)
        owes[1][1].next_to(owes[1][0], DOWN, buff=0.12).align_to(owes[1][0][7], LEFT)    # under "match"
        if owes.width > bg.width:
            owes.scale_to_fit_width(bg.width)
        owes.next_to(bg, DOWN, buff=0.3)
        with self.voice(N["f9"], caption=CAP["f9"]):
            self.play(Circumscribe(VGroup(rows[0], v100[0]), color=ACCENT, buff=0.06), run_time=1.5)
            self.play(FadeIn(owes[0]))
            self.wait(3.5)
            self.play(Circumscribe(VGroup(rows[1], v100[1], v120[1]), color=ACCENT, buff=0.06),
                      Circumscribe(VGroup(rows[2], v100[2], v120[2]), color=ACCENT, buff=0.06), run_time=1.5)
            self.play(FadeIn(owes[1]))
        ask = caption("The sheet doesn't say which.  Ask your TA or instructor in the lab.", 30, ACCENT)
        if ask.width > FRAME_W - 1.4:
            ask.scale_to_fit_width(FRAME_W - 1.4)
        abg = SurroundingRectangle(ask, buff=0.22, corner_radius=0.1, fill_color=PANEL, fill_opacity=1,
                                   stroke_color=ACCENT, stroke_width=2.5)
        askg = VGroup(abg, ask).set_z_index(9).move_to([0, -3.3, 0])
        with self.voice(N["f10"]):
            self.play(FadeIn(askg, shift=UP * 0.2))
            self.play(Circumscribe(askg, color=ACCENT, buff=0.06), run_time=1.5)
        with self.voice(N["f11"]):
            self.play(Circumscribe(VGroup(rows[0], v100[0], v120[0]), color=TYPE_COL["str"], buff=0.06),
                      run_time=1.5)
            self.wait(6.0)          # "If it's b or c, ..."
            self.play(Circumscribe(VGroup(rows[1][1], rows[2][1]), color=ACCENT, buff=0.06), run_time=1.5)
        self.play(FadeOut(VGroup(head, shell, shell.content, bg, title, p100, p120, under, *sub, *rows, *v100,
                                 *v120, owes, askg)))
        self.t3 = (ed, mem, sh, wt)

    def task3_check(self):
        ed, mem, sh, wt = self.t3
        self.step(6)
        mem.reset()          # their old rows / lines are already off screen: just forget them
        sh.reset()
        with self.voice(N["f12"]):
            self.play(FadeIn(VGroup(ed, mem, sh)))
        sh.restart(self, F3)
        steps = trace(T3, ["80", "20"], path="C:/DISC112 Labs/" + F3)
        assert outputs_of(steps)[-5:] == [t + "\n" for t in T3_REAL], outputs_of(steps)
        keys = ["t3c1", "t3c2", "t3c3", "t3c4", "t3c5", "t3c6", "t3c7", "t3c8", "t3c9", "t3c10", "t3c11"]
        uses = {"t3c4": ["cost", "margin"], "t3c5": ["price", "tax_rate"], "t3c6": ["price", "tax"]}
        looks = {"t3c7": "cost", "t3c8": "margin", "t3c9": "price", "t3c10": "tax", "t3c11": "total"}
        for st, key in zip(steps, keys):
            if key in uses:
                self.multi(wt, st, N[key], uses[key], pause=0.3)
            else:
                with self.voice(N[key], caption=CAP.get(key)):
                    wt.step(st, lookup=looks.get(key), pause=0.3)
        note = caption("8.0 and 108.0: ask your TA", 20, ACCENT)
        sheet = self.compare(sh, T3_OUT, sh, note=note).scale(0.95)
        sheet.move_to(mem)          # over the memory panel, so the code and the shell stay visible
        with self.voice(N["f13"], caption=CAP["f13"]):
            self.play(ed.clear_pointer())
            self.play(FadeOut(mem.contents()), FadeIn(sheet))
            self.play(Circumscribe(VGroup(*sh.content[-5:-2]), color=TYPE_COL["str"], buff=0.05), run_time=1.5)
            self.play(Circumscribe(VGroup(*sh.content[-2:]), color=ACCENT, buff=0.05),
                      Circumscribe(VGroup(*sheet[1][1][-2:]), color=ACCENT, buff=0.05), run_time=1.5)
            self.play(Circumscribe(note, color=ACCENT, buff=0.05))
        self.wait(0.5)
        self.clear_all()

    def task3_bug(self):
        self.tr.set_step(self, 0)
        ed, mem, sh, wt = self.t3_layout(T3_BUG, min_lines=18)
        steps = trace(T3_BUG, ["80", "20"], path="C:/DISC112 Labs/" + F3)
        with self.voice(N["b3a"]):
            self.play(FadeIn(ed), FadeIn(mem), FadeIn(sh))
            sh.restart(self, F3)
            self.quick(wt, steps)
            self.play(ed.clear_pointer())
        hand = VGroup(caption("by hand:", 24, MUTED), caption("tax 8,  total 108", 26, ACCENT)).arrange(DOWN, buff=0.1,
                                                                                                  aligned_edge=LEFT)
        hand.move_to(sh.body.get_corner(DR) + np.array([-0.25, 0.25, 0]), aligned_edge=DR).set_z_index(9)   # empty right of the shell
        with self.voice(N["b3b"], caption=CAP["b3b"]):
            self.play(Circumscribe(VGroup(*sh.content[-2:]), color=RED, buff=0.05), run_time=1.5)
            self.play(FadeIn(hand))
        with self.voice(N["b3c"]):
            self.play(FadeOut(hand))
            new = rewrite_editor(self, ed, T3_DEBUG, cps=20)
            wt.ed = new
        steps = trace(T3_DEBUG, ["80", "20"], path="C:/DISC112 Labs/" + F3)
        with self.voice(N["b3d"]):
            self.play(sh.reset(), mem.reset())
            sh.restart(self, F3)
            self.quick(wt, steps[:7])
            dbg = sh.content[-1]
            self.play(Circumscribe(dbg, color=ACCENT, buff=0.05), run_time=1.5)
        with self.voice(N["b3e"]):
            self.play(Create(s := new.span(10, 6, 10, color=RED)))
            self.play(Circumscribe(mem.row("cost"), color=RED, buff=0.05), run_time=1.2)
            self.wait(1)
        with self.voice(N["b3f"]):
            self.play(FadeOut(s), new.clear_pointer())
            ed2 = rewrite_editor(self, new, T3, cps=20)
            wt.ed = ed2
            self.play(sh.reset(), mem.reset())
            sh.restart(self, F3)
            self.quick(wt, trace(T3, ["80", "20"]), fly_inputs=False)
            self.play(ed2.clear_pointer())
            self.play(Circumscribe(VGroup(*sh.content[-2:]), color=TYPE_COL["str"], buff=0.05))
        self.wait(0.5)
        self.clear_all(keep_tracker=False)

    # ------------------------------------------------------------------ recap
    def recap(self):
        head = caption("Recap", 40, ACCENT).to_edge(UP, buff=0.5)
        rows = [
            VGroup(caption("Understand · Break it down · Spot the patterns · Plan · Build · Check", 26)),
            VGroup(caption("One file per task:", 26), code_chip("T1-L9-2029-11-001.py", 22),
                   caption("with name and ID at the top", 26)),
            VGroup(code_chip("input('Enter Word:\\n')", 22), caption("answer on the next line", 26)),
            VGroup(code_chip("word1 + ' ' + word2", 22), caption("every space is one you add", 26)),
            VGroup(code_chip("int(input(...))", 22), caption("before maths ·", 26), code_chip("str(total)", 22),
                   caption("before joining", 26)),
            VGroup(code_chip("9 // 4", 22), caption("2 ·", 26), code_chip("9 % 4", 22), caption("1 ·", 26),
                   code_chip("9 / 4", 22), caption("2.25  (always a float)", 26)),
            VGroup(caption("8%", 26), code_chip("0.08", 22), caption("·  Rs. 8.0 or Rs. 8?", 26),
                   code_chip("tax", 22), code_chip("int(tax)", 22), code_chip("round(tax)", 22),
                   caption("ask your TA which", 26)),
        ]
        for r in rows:
            r.arrange(RIGHT, buff=0.25)
        rows = VGroup(*rows).arrange(DOWN, buff=0.32, aligned_edge=LEFT).next_to(head, DOWN, buff=0.45)
        if rows.width > 13.2:
            rows.scale_to_fit_width(13.2)
        self.play(FadeIn(head))
        for key, idx in (("rc1", [0]), ("rc2", [1]), ("rc3", [2]), ("rc4", [3]), ("rc5", [4, 5]), ("rc6", [6])):
            with self.voice(N[key]):
                for i in idx:
                    self.play(FadeIn(rows[i], shift=RIGHT * 0.3), run_time=0.7)
        nxt = caption("Next:  Section 2 Lab 9A guide", 30, MUTED).to_edge(DOWN, buff=0.5)
        with self.voice(N["rc7"]):
            self.play(FadeIn(nxt))
        self.wait(1.5)
        self.play(FadeOut(VGroup(head, rows, nxt)))


if __name__ == "__main__":   # print the narration as a readable script
    for k, v in N.items():
        print(f"[{k}] {v}\n")
