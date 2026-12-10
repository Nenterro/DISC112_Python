# Script — Unit 1 · Video 1.8: Business formulas in code

Prepares for S2 Lab 9 (Invoice) and S2 Lab 9A (Currency): turning percentages, tax, discounts, profit margin and currency conversion into formulas, and checking one example by hand with the Formula from words pattern.

Each [tag] is one narration beat in the video.

[intro] Last video, your programs started asking the user for values: input, process, output. This video is about the middle step, process. That's where the business maths happens.

[intro2] You'll learn to turn a sentence like 'add seventeen percent sales tax' into a line of Python, and the habit that catches most mistakes: work one example out by hand, before you trust the code.

[fw1] Lab sheets describe calculations in words, like these. Python only understands formulas, so your job is to translate.

[fw2] A few words come up again and again. Percent means out of a hundred, so a percentage is divided by a hundred. And 'of' usually means multiply. Eight percent of the price is the price, times eight, divided by a hundred.

[fw3] Per means for each. If one dollar costs two hundred and eighty rupees, you multiply the dollars by the rate.

[fw4] Plus, and add, mean the plus sign. Off, less, and minus mean subtract.

[fw5] And 'as a percentage of' something means: divide by that something, then multiply by a hundred.

[pc1] Translating words into a formula is our next pattern: Formula from words. The idea: turn the words into a line of code, and check it by hand.

[pc2] The skeleton has three steps. First, work one example out by hand, on paper, and write down the answer. Second, write the formula in Python: a box for the answer, then the values the words tell you to combine. The star is only an example. Use whichever operator the words ask for.

[pc3] Third, run the code with the same numbers, and check it gives the same answer as your hand working. If it doesn't, you've caught a mistake before your marker does.

[pc3b] The bottom line lists where you'll use it.

[pc4] It fills the middle step of input, process, output. The values come in, the formula processes them, and you print the result.

[p1] Let's start with percentages, because almost every business formula uses one.

[p2] There are two ways to write eight percent of a price: times zero point zero eight, or times eight, divided by a hundred. Let's try both in the shell, with a price of four hundred and fifty.

[p3] By hand, eight percent of four fifty is thirty six. Python agrees, but it shows thirty six point zero.

[p4] That's because zero point zero eight is a float, and when a float is part of a calculation, the answer is a float too. And dividing with a single slash always gives a float. So the point zero appears, even when the answer is a whole number.

[p5] To turn a percentage into a decimal, divide it by a hundred. That moves the decimal point two places to the left. Fifteen percent is zero point one five. Seventeen percent is zero point one seven.

[p6] Careful with the small ones. Five percent is zero point zero five, not zero point five. Zero point five would be fifty percent.

[t1] Now a real job. A shop sells an item for fifteen hundred rupees, and adds seventeen percent sales tax. What does the customer pay?

[t2] Step one: by hand. Draw the invoice. The price is fifteen hundred.

[t3] Seventeen percent of fifteen hundred. One percent is fifteen, so seventeen percent is seventeen times fifteen: two hundred and fifty five.

[t4] The total is fifteen hundred plus two fifty five: one thousand, seven hundred and fifty five.

[t5] Step two: the code. The tax rate goes in its own variable, with a name that says what it is. The price comes from the user, as a whole number. Then tax is price times tax rate, total is price plus tax, and three prints.

[t6] Step three: run it, with the same price, fifteen hundred.

[w1] Line one: tax rate gets zero point one seven. A float.

[w2] Line two: the prompt appears, the user types fifteen hundred, and int stores it as a whole number.

[w3] Line three: tax gets price times tax rate. Look closely at the box. Two hundred and fifty five, point, a long row of zeros, and a three at the very end.

[w4] Line four: total gets price plus tax. One thousand seven hundred and fifty five point zero.

[w5] Line five prints the price.

[w6] Line six prints the tax.

[w7] And line seven prints the total.

[t7] Now compare with the hand working. The price and the total match. But the tax has that long tail: thirteen zeros, and a three.

[f1] Is the formula wrong? No, it's exactly right. The difference is a three in the fourteenth decimal place: far less than one paisa.

[f2] It happens because the computer stores numbers in binary, and most decimals, like zero point one seven, can't be stored exactly. It's like writing one third as a decimal: zero point three three three, and you have to stop somewhere. So Python stores the closest value it can.

[f3] You can see it in the shell too. Zero point one plus zero point two gives zero point three, then a row of zeros, and a four.

[f4] So when an answer has a long tail like this, compare its first few digits with your hand working. If they match, your formula is right.

[f5] If you want a tidier answer, there are three ways, and they don't all do the same thing. One: multiply the price by seventeen first, and then divide by a hundred. Here, Python gives exactly two fifty five point zero. The order matters: seventeen divided by a hundred, on its own, is just zero point one seven again.

[f6] Two: round to the nearest rupee, with round, from video one point four. Round of fifteen hundred times zero point one seven is two hundred and fifty five: a whole number.

[f6b] But round does more than tidy. It changes the value whenever the answer isn't whole. If the tax were two hundred and fifty five point six, round would give two hundred and fifty six: a different amount. So round only when the task asks for it, for example, to the nearest rupee.

[f6c] Three: leave the answer as Python gives it. The formula is right, so the value is right.

[f7] Which one should you use? Match the form that your lab sheet's sample output shows. If the sheet doesn't make the expected form clear, ask your TA or instructor in the lab.

[d1] Next, discounts. A jacket costs twelve hundred rupees, and the tag says fifteen percent off. What's the sale price?

[d2] By hand. Ten percent of twelve hundred is a hundred and twenty. Five percent is half of that, sixty. So fifteen percent is one hundred and eighty.

[d3] Twelve hundred minus one eighty is one thousand and twenty.

[d4] In code, there are two correct ways. Way one follows the hand working: work out the discount, then subtract it.

[d5] Way two thinks about what's left. Fifteen percent off means you pay eighty five percent: one, minus zero point one five. So the sale price is price times, open bracket, one minus zero point one five, close bracket.

[d6] Both ways give one thousand and twenty point zero, and both match the hand working.

[d7] The brackets in way two matter. Without them, Python multiplies first, because of the order of operations from video one point three. Price times one is twelve hundred, then it takes away zero point one five: a discount of fifteen paisa!

[d8] Use the way that matches the lab's steps. If the lab asks you to store the discount, use way one.

[m1] Now, profit. A shop buys a pair of shoes for nineteen hundred rupees. That's the cost price. It sells them for twenty five hundred. That's the selling price.

[m2] Profit is what's left after paying for the item: selling price minus cost price. Twenty five hundred minus nineteen hundred is six hundred.

[m3] The profit margin is the profit as a percentage of the selling price. 'As a percentage of' means: divide by the selling price, then multiply by a hundred.

[m4] Six hundred divided by twenty five hundred is zero point two four. Times a hundred, that's twenty four. A twenty four percent margin.

[m5] Read the words carefully. 'Of the selling price' puts the selling price on the bottom. Dividing by the cost price gives about thirty one point six, and that's not what the task asks for.

[m6] Here's the program: two inputs, two formulas, two prints. We'll run it with the same numbers.

[m7] Line one: the prompt, the user types twenty five hundred, and int stores it in selling.

[m8] Line two: the cost price, nineteen hundred, goes into cost.

[m9] Line three: profit gets selling minus cost. Six hundred. Both are ints, so the answer is an int.

[m10] Line four. Division and multiplication have the same priority, so Python works left to right. Profit divided by selling is zero point two four. Then times a hundred: twenty four point zero. A float, because of the division.

[m11] Line five prints the profit.

[m12] Line six joins three pieces: the label, the margin turned into text, and a percent sign.

[m13] Six hundred, and twenty four: both match the hand working. The point zero is just how Python shows a float.

[c1] Last formula: currency conversion. Say one US dollar costs two hundred and eighty point two five rupees. A customer changes thirty five dollars. How many rupees is that, to the nearest rupee?

[c2] By hand. Thirty five times two hundred and eighty is nine thousand eight hundred. Thirty five times zero point two five is eight point seven five.

[c3] Altogether, nine thousand eight hundred and eight point seven five. To the nearest rupee, that's nine thousand eight hundred and nine.

[c4] In code, the rate goes in a variable. The dollars come in with float, because a customer might change twelve dollars fifty. And rupees is dollars times rate, rounded, because this task asks for the nearest rupee.

[c5] Line one: rate gets two hundred and eighty point two five.

[c6] Line two: the user types thirty five, and float stores it as thirty five point zero.

[c7] Line three. Inside the brackets first: thirty five point zero times the rate is nine thousand eight hundred and eight point seven five. Then round gives the nearest whole number: nine thousand eight hundred and nine. An int.

[c8] Line four prints it: nine thousand eight hundred and nine rupees. It matches the hand working.

[b1] Bug hunt. Here's the invoice program again, with one small change. Let's run it with fifteen hundred.

[b2] No error message. But compare with the hand working. We expected two hundred and fifty five rupees of tax. Python says twenty five thousand five hundred.

[b3] A quick sense check makes it obvious. A seventeen percent tax can never be bigger than the price itself.

[b4] Can you spot the bug? It's on line one. Seventeen percent is zero point one seven, or seventeen divided by a hundred, never just seventeen. With the fix, we're back to the answer we checked earlier.

[b5] Here's another one. Someone skipped the profit variable, and wrote the margin in one line. Same inputs: twenty five hundred and nineteen hundred.

[b6] A profit margin of two thousand four hundred and twenty four percent? The hand working says twenty four.

[b7] Python followed the order of operations: division and multiplication before subtraction. So it divided the cost by the selling price first, multiplied by a hundred, and only then subtracted the result from the selling price.

[b8] The fix: brackets around selling minus cost, so the profit is worked out first. Now the margin is twenty four point zero. The hand check caught the bug again.

[pr1] Your turn. A shop has twenty five percent off everything. Work out exactly what this program prints. Watch the types.

[pr2] Pause the video now.

[pr3] Let's check. Line one: price gets two thousand. An int.

[pr4] Line two: two thousand times zero point two five is five hundred. A float is part of the calculation, so it's five hundred point zero.

[pr5] Line three: two thousand minus five hundred point zero is fifteen hundred point zero. Still a float.

[pr6] Line four: You save Rs. five hundred point zero.

[pr7] Line five: You pay Rs. fifteen hundred point zero.

[pr8] If you wrote five hundred and fifteen hundred without the point zero, your maths was right, but the output wasn't. Python shows a float with its decimal point, every time.

[rc1] Let's recap. Formula from words: work one example out by hand, write the formula, run it with the same numbers, and check the answers match.

[rc2] Percent means out of a hundred. Eight percent is times zero point zero eight, or times eight, divided by a hundred.

[rc3] Tax is price times the rate. A discount is subtracted from the price, or you multiply by one minus the rate, in brackets.

[rc4] Profit is selling price minus cost price. Margin is the profit divided by the selling price, times a hundred.

[rc5] Currency: amount times rate. Round only when the task asks for the nearest rupee, because round changes the value.

[rc6] A float can be a tiny bit off. Check its first digits against your hand working. And if the sheet doesn't make the expected form clear, ask your TA or instructor.

[rc7] In the next video: what to do when Python stops, and shows you an error message.
