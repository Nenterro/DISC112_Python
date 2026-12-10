# Script — Unit 1 · Lab Guide L1b: Section 2 Lab 9 (Concatenation, Calculator, Invoice)

Guide for S2 Lab 9 Tasks 1–3: the six-step routine on each task, a dry run against the sheet's output, the options when the sheet's sample differs from Python (ask your TA), and a bug hunt for each task.

Each [tag] is one narration beat in the video.

[intro] This is the lab guide for Section 2, Lab 9. It has three tasks: joining five words into a sentence, a simple calculator, and an invoice generator.

[intro2] Have a go at the lab yourself first. Then use this video to check your work, or to get unstuck. Each task has its own chapters, so you can jump straight to the part you need.

[intro3] For every task, we'll follow the six steps from the video on how to tackle a lab task. Understand, break it down, spot the patterns, plan, build, and check. This strip shows which step we're on. And each task ends with a bug hunt.

[r1] Before task one, some rules from the lab sheet. This lab is marked by automated checking. A program compares your output with the expected output, character by character.

[r2] So one extra space, or one missing space, makes a line count as wrong, even when the maths is perfect. That's why the sheet keeps saying: watch out for spaces.

[r3] Rule two: a separate file for each task, uploaded separately. Each file name is the task number, then L nine, then your roll number. For Ali Khan, task one is T one, dash, L nine, dash, two zero two nine, dash, one one, dash, zero zero one, dot p y.

[r4] Rule three: at the very top of each file, comments with your name and ID. Then a comment with the task, before its code.

[r4b] The sheet also mentions a group partner. If you work with a partner, add their name and ID as well. If you're not sure whether this lab is done in pairs, ask your TA.

[r5] Rule four is about prompts. The sheet shows each prompt on its own line, and the user types the answer on the next line. To do that, end the prompt with backslash n, from video one point seven. Backslash n means: new line.

[r6] Without backslash n, the answer is typed on the same line as the prompt. With it, the answer goes underneath, exactly like the sheet.

[t1a] Task one: string concatenation. Step one: understand. The program asks for five words, one at a time. Each time, the prompt is Enter Word, colon, and the word is typed on the next line.

[t1b] Then it joins all five words into one string, with spaces in the right places, stores that in its own variable, and prints it.

[t1c] The sheet gives two sets of test data. For this task, it doesn't show the expected output. It only says: appropriate spaces. Reading that as one space between each pair of words, the first set should give this: five prompts, five words, and then the sentence. Suleman Dawood School of Business.

[t1d] Look closely at the spaces. There's exactly one space between each pair of words. None at the start, and none at the end.

[t1e] Let's draw it. Five words, each one a separate string.

[t1f] To make the sentence, we join them, left to right, and put a space in each gap. Five words means four gaps, so four spaces.

[t1g] And the result is one string: the sentence.

[t1h] Step two: break it down. Three small jobs. Get the five words. Join them. Print the result. Each one can be built and tested on its own.

[t1i] Step three: spot the patterns. Get some values, work something out, show the result. That's the Input, process, output pattern, from video one point seven.

[t1j] Here, the process is joining strings with plus, from video one point five. Remember: plus adds no spaces of its own. Suleman plus Dawood gives Suleman Dawood squashed together, with no gap.

[t1k] Each space is a string you add yourself: quote, space, quote. Suleman, plus a space, plus Dawood, gives Suleman, space, Dawood.

[t1l] Step four: plan. Under the header, write the steps as comments. Get five words. Join them, with a space between each pair. Print the sentence.

[t1m] Step five: build, a bit at a time. We leave room under each comment for its code.

[t1n] First, the five inputs. word1 gets input, with the prompt Enter Word, colon, backslash n.

[t1o] The other four lines are the same. Copy the line, paste it four times, and change the number in each variable name.

[t1p] Before writing anything else, run it. Save, press F5, and type the first set of test words.

[t1q] Each prompt is on its own line, with the word typed underneath. And memory shows five boxes, each holding one word, as a string. This part works, so we move on.

[t1r] Under the second comment, the join. sentence gets word1, plus a space, plus word2, plus a space, and so on, up to word5.

[t1s] Count the spaces in the code: four, one in each gap. Nothing before the first word, and nothing after the last.

[t1t] Under the last comment: print sentence. No quotes, because we want what's inside the box.

[t1u] Step six: check. We run the whole program with the first test words, and follow it line by line.

[t1c1] Line five. input shows the prompt, Enter Word, colon. Because of backslash n, the cursor moves to the next line. The user types Suleman, and it's stored in word1, as a string.

[t1c2] Line six. The same prompt again. Dawood goes into word2.

[t1c3] Line seven. School goes into word3.

[t1c4] Line eight. The word of goes into word4.

[t1c5] Line nine. Business goes into word5.

[t1c6] Line eleven. Right side first. Python looks up all five words, and joins them, with a space in each gap. Then it stores the whole string in sentence.

[t1c7] Line thirteen prints what's in sentence.

[t1v] Now compare with what we expect, character by character. Same words, same capitals, and one space in each gap. It matches.

[t1w] And the second set of test words: Salman bin Abdulaziz Al Saud. That matches too. Task one is done.

[b1a] Bug hunt. Here's a version many students write first. It runs without any error message. Can you spot the problem? Pause the video if you like.

[b1b] Let's run it with the first test words.

[b1c] Suleman Dawood School of Business, all squashed together. Plus joined the five strings exactly as they were, and none of them contains a space. The automated checker would mark this wrong.

[b1d] The fix: a quote, space, quote, in each gap. Run it again, and now it matches.

[b1e] A tip for later. Spaces are invisible, so when your output looks right but is marked wrong, look for a missing space, or an extra one at the start or the end.

[t2a] Task two: a simple calculator. Step one: understand. The program asks for two numbers. The prompts are First Number, colon, and Second Number, colon. Again, each answer goes on the next line.

[t2b] Then it works out the sum, the difference, the product, the first number to the power of the second, the division, and the quotient and the remainder. Each one is stored in a variable with a meaningful name.

[t2c] With nine and four, the output must be exactly these six lines.

[t2d] Each line mixes fixed words with numbers. The words never change. The numbers come from the user, or from a calculation. And there's exactly one space on each side of every number.

[t2e] Look at the last two lines. Nine divided by four is two point two five. And the same division, split into a whole part and a left-over part: quotient two, remainder one.

[t2f] Here's a picture of that last line, like the sweets from video one point four. Nine sweets, packed into boxes of four.

[t2g] Two full boxes. That's the quotient: how many whole fours fit into nine. In Python, nine, floor divided by four.

[t2h] And one sweet left over. That's the remainder. In Python, nine, percent, four.

[t2i] Ordinary division, nine slash four, gives the exact answer: two point two five. Slash always gives a float.

[t2j] Step two: break it down. Get two numbers. Do seven calculations, one line each. Then print six lines.

[t2k] Step three: the patterns. The whole task is Input, process, output, again.

[t2l] And the quotient and remainder are the Remainder tricks pattern, from video one point four: floor division counts the full groups, and percent gives what's left over.

[t2m] Here's every operator this task needs, with its answer for nine and four. Work them out by hand first, so you know what the program should say.

[t2n] Step four: plan. Three comments under the header: get two numbers, calculate, and show the results.

[t2o] Step five: build. First, the two inputs. input always gives a string, so we wrap it in int, to turn it into a whole number. That's from video one point seven.

[t2p] Next, the seven calculations, one per line. Each name says what the box holds: total, difference, product, power, division, quotient, and remainder.

[t2q] Run it now, with nine and four, before writing any print lines, and look at memory.

[t2r] Every value matches our table. And look at the type tags. division is a float, two point two five, because slash always gives a float. The rest are ints.

[t2s] Now the output. The file is getting long, so from here we look at its lower part. Line sixteen prints the first result line.

[t2t] Read it piece by piece. The words The sum of, with a space at the end. Then str of num1, because a number must become a string before plus can join it. Then space, and, space. Then num2. Then space, is, space. And the total.

[t2u] The other five lines have the same shape. Only the words and the variables change. The power and division lines start with the number itself, and the last line uses quotient and remainder.

[t2v] Step six: check. Run it with nine and four, and follow every line.

[t2c1] Line five. The prompt First Number, colon, appears. The user types nine. input gives the string nine, int turns it into the whole number nine, and it's stored in num1.

[t2c2] Line six. Second Number. Four goes into num2, also as an int.

[t2c3] Line eight. total gets nine plus four: thirteen.

[t2c4] Line nine. difference gets nine minus four: five.

[t2c5] Line ten. product gets nine times four: thirty six.

[t2c6] Line eleven. power gets nine to the power of four. Nine times nine times nine times nine: six thousand five hundred and sixty one.

[t2c7] Line twelve. division gets nine divided by four: two point two five. A float.

[t2c8] Line thirteen. quotient gets nine floor divided by four: two.

[t2c9] Line fourteen. remainder gets nine percent four: one.

[t2w] Now the lower part of the file, with the print lines. Printing doesn't change any box, so memory stays as it is from here on.

[t2c10] Line sixteen. Python looks up num1, num2 and total, turns each one into a string, joins all the pieces, and prints: The sum of nine and four is thirteen.

[t2c11] Line seventeen. The difference of nine and four is five.

[t2c12] Line eighteen. The product of nine and four is thirty six.

[t2c13] Line nineteen. Nine raised to the power of four is six thousand five hundred and sixty one.

[t2c14] Line twenty. str of the float two point two five is the string two point two five. So the line ends with two point two five, exactly as the sheet shows.

[t2c15] Line twenty one. Where quotient is two, with a remainder of one.

[t2x] Compare with the sheet, line by line. Every word, every space, and every number matches. Task two is done.

[b2a] Bug hunt. In this version, the two inputs have no int around them. Let's run it with nine and four.

[b2b] Python stops, with an error. Read the last line first. TypeError: unsupported operand types for minus: str and str. Python can't subtract one string from another.

[b2c] The lines above the message show where it stopped: line nine, the difference.

[b2d] But line nine isn't where the mistake is. Look at memory. num1 and num2 hold strings, with quotes. And line eight ran without any error: plus glued the two strings together, so total holds the string nine four.

[b2e] So the cause is on lines five and six, where int is missing. The error only showed up later, at the first line that can't work with strings. When you read an error, also ask: where did this value come from?

[b2f] The fix: wrap each input in int. Run it again, and memory holds whole numbers.

[t3a] Task three: an invoice generator. Step one: understand. First, store the sales tax rate, eight percent, in a variable.

[t3b] Then ask for the item cost, and the profit margin, each with its prompt, and the answer on the next line.

[t3c] The item price is the cost plus the profit margin. The sales tax is the price times the tax rate. And the total invoice is the price plus the tax.

[t3d] With a cost of eighty and a margin of twenty, the sheet expects these five lines.

[t3e] Notice that the profit margin here is an amount in rupees, twenty rupees, not a percentage. And every line has the same shape: a label, space, equals, space, R s dot, space, and the amount.

[t3f] Let's draw the invoice, and work it out by hand first.

[t3g] The cost is eighty rupees. Add the twenty rupee margin, and the item price is one hundred.

[t3h] Eight percent of one hundred: eight out of every hundred. So the tax is eight rupees.

[t3i] And the customer pays the price plus the tax: one hundred and eight rupees.

[t3j] Step two: break it down. Store the tax rate. Get the cost and the margin. Do three calculations. Print five lines.

[t3k] Step three: the patterns. Input, process, output, once more.

[t3l] And the calculations are sentences on the sheet, turned into code. That's the Formula from words pattern, from video one point eight. Work one example out by hand, write the formula, and check that the code gives the same answer. Eight percent becomes zero point zero eight.

[t3m] Step four: plan. The sheet asks for the tax rate first, so it goes straight under the header. Then three comments: get the cost and the margin, calculate, and show the invoice.

[t3n] Step five: build. tax rate gets zero point zero eight. Then the two inputs, each wrapped in int, because the sheet's sample uses whole rupees: eighty, and twenty.

[t3o] Then the three formulas, straight from the hand working. price is cost plus margin. tax is price times tax rate. total is price plus tax.

[t3p] Run it with eighty and twenty, before writing the prints.

[t3q] Price one hundred, tax eight, total one hundred and eight: the same as our hand working. But look at the tags. tax and total are floats: eight point zero, and one hundred and eight point zero. Multiplying by a float, zero point zero eight, gives a float.

[t3r] Now the five print lines. Each one is a label, joined to the number with str.

[t3s] Run it.

[t3t] Three lines match the sheet. But the sheet says R s dot eight, and we printed eight point zero. And one hundred and eight point zero, where the sheet says one hundred and eight.

[f1] So which is right? The maths is the same either way. The difference is the type. tax holds the float eight point zero, and str of eight point zero is the string eight point zero, decimal point and all.

[f2] The sheet doesn't say how it wants the amounts shown. It only shows a sample. So let's look at the options you have, and what each one really prints. Option a: leave it as Python gives it. The tax line says R s dot eight point zero.

[f3] Option b uses int. So far, you've used int on a string from input, like int of the string nine. int also works on a float. It keeps the whole part, and drops the decimals. int of eight point zero is eight. And int of nine point six is nine.

[f4] Careful: int doesn't round. It just cuts off everything after the decimal point. Even nine point nine nine, which is nearly ten, becomes nine.

[f5] So option b is str of int of tax. For the sheet's sample, it prints just eight, with no decimal point.

[f6] Option c uses round, from video one point four. It goes to the nearest whole number. round of eight point zero is eight. And round of nine point six is ten. So option c is str of round of tax. For the sheet's sample, it also prints eight.

[f7] For the sheet's sample, b and c look the same. But they aren't the same. Try a tax that isn't whole. A cost of one hundred, and a margin of twenty, make a price of one hundred and twenty. The tax is nine point six, and the total is one hundred and twenty nine point six.

[f8] Now the options differ. Option a prints the real amounts: nine point six, and one hundred and twenty nine point six. Option b cuts off: nine, and one hundred and twenty nine. Option c rounds: ten, and one hundred and thirty.

[f9] So each option has a trade-off. Option a always shows the real amounts, but for the sheet's sample it prints eight point zero, where the sheet shows eight. Options b and c match the sample, but with a tax like nine point six, the invoice no longer shows what the customer really owes, one hundred and twenty nine point six. b shows sixty paisa less, and c shows forty paisa more.

[f10] So which one does the sheet want? It doesn't say. And some lab sheets were written by a different instructor, so nobody can promise which reading was meant. Ask your TA or instructor in the lab which output they expect, and use that one.

[f11] For the rest of this video, the program keeps Python's own output, option a, just so you can see the real values. That isn't a ruling: use whichever one your TA asks for. If it's b or c, change only the last two print lines: put int, or round, around tax and total, inside str.

[f12] Step six: check. Here's the finished program. Run it with eighty and twenty, and follow every line.

[t3c1] Line four. tax rate gets zero point zero eight. A float.

[t3c2] Line six. The prompt Item Cost, colon. The user types eighty, and int stores the whole number eighty in cost.

[t3c3] Line seven. Profit Margin, colon. Twenty goes into margin.

[t3c4] Line nine. price gets eighty plus twenty: one hundred.

[t3c5] Line ten. tax gets one hundred times zero point zero eight: eight point zero. A float.

[t3c6] Line eleven. total gets one hundred plus eight point zero: one hundred and eight point zero. An int plus a float gives a float.

[t3c7] Line thirteen. Item Cost equals R s dot eighty.

[t3c8] Line fourteen. Profit Margin equals R s dot twenty.

[t3c9] Line fifteen. Item Price equals R s dot one hundred.

[t3c10] Line sixteen. str of the float eight point zero is the string eight point zero. So it prints R s dot eight point zero.

[t3c11] Line seventeen. Total Invoice equals R s dot one hundred and eight point zero.

[f13] Now compare with the sheet. The first three lines match exactly. The last two match too, except for the decimals: eight point zero where the sheet shows eight, and one hundred and eight point zero where it shows one hundred and eight. That's the one thing to ask your TA about. If they want whole rupees, use option b or c in the last two lines. Task three is done.

[b3a] Last bug hunt. This version runs without an error, and every line has the right shape. Let's run it with eighty and twenty.

[b3b] The tax line says R s dot six point four, and the total says one hundred and six point four. Our hand working said eight, and one hundred and eight. Something is wrong, but there's no error message to point at a line.

[b3c] Is the tax line wrong, or a line before it? This is the time for a debug print, from video one point ten. Right after the tax line, print the tax, with the word DEBUG, so it's easy to spot, and easy to delete later.

[b3d] Run it again. DEBUG tax: six point four, already wrong straight after line ten. By hand, the tax should be eight. So the bug is on the tax line, or above it.

[b3e] And there it is. The tax is worked out from cost, eighty, instead of price, one hundred. The sheet says: multiply the price by the tax rate. Eight percent of eighty is six point four.

[b3f] The fix: price times tax rate. Delete the debug print, run it once more, and the last two lines say eight point zero, and one hundred and eight point zero, matching the hand working again.

[rc1] Let's recap Lab 9. Every task followed the same routine: understand, break it down, spot the patterns, plan, build a bit at a time, and check against the sheet.

[rc2] One file per task, named with the task, the lab, and your roll number, with your name and ID at the top.

[rc3] Backslash n at the end of a prompt puts the answer on the next line.

[rc4] Plus joins strings exactly as they are. Every space is one you add yourself.

[rc5] int before maths, and str before joining. Floor division gives the quotient, percent gives the remainder, and slash always gives a float.

[rc6] Percent means out of a hundred. And when the sheet's sample doesn't match what Python prints, like eight point zero and eight, look at every option: as it is, int, or round. Then ask your TA or instructor which output they expect.

[rc7] Next: the guide for Section 2, Lab 9A.
