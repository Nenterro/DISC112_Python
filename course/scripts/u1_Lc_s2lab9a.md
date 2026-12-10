# Script — Unit 1 · Lab Guide L1c: Section 2 Lab 9A (Age, Currency, Weekdays, Profit Margin)

Guide for S2 Lab 9A Assignments 2, 4, 5 and the Profit Margin Analyzer (A1 and A3 are covered in the Unit 2 and Unit 4 guides).

Each [tag] is one narration beat in the video.

[intro] This is the lab guide for Section 2, Lab 9A. Four business tasks: an age calculator, a currency converter, a weekday calculator, and a profit margin analyzer.

[intro2] As always, try the lab yourself first, then use this guide to check your work, or to get unstuck. Each task has its own chapters, and each one follows the six steps, with a bug hunt at the end.

[lab1] Lab 9A has six problems. Unit one covers four of them.

[lab2] Assignment one, Konnichiwa, chooses a greeting based on the language the user types. That needs if and elif, so it's in the unit two guide.

[lab3] Assignment three, times tables, repeats a line ten times. That needs a loop, so it's in the unit four guide.

[lab4] That leaves assignments two, four and five, and the profit margin analyzer. Those are this video.

[lab5] This lab uses one file for everything. At the top, your name and ID. Then a heading comment for each problem. When a problem is finished, switch it off with three quotes before it and three after it, so it doesn't run while you work on the next one.

[lab6] One thing on this sheet is unclear: the file name. The sheet's heading says Lab 10, and its example file name starts with L ten. But this is the Lab 9A sheet.

[lab7] So there are two options. L ten, dash, your roll number, as the sheet's example shows. Or L nine A, dash, your roll number, after the lab's name. Ask your TA or instructor which one to use. In this video, we call ours L nine A.

[a2a] Assignment two: age is just a number. Step one: understand. The program asks for the user's birth year, and any year in the future.

[a2b] Then it prints how old the user is now, and how old they'll be in that future year. The sheet says to assume the birthday has already passed in both years. That keeps the maths simple: just subtract the years.

[a2c] Then it works out the year the user became a toddler, a child, a teen, an adult, middle aged, and a senior citizen, and prints them in one sentence.

[a2d] Two things need a decision before we start. First: what year is it now? We haven't learnt how to ask the computer for today's date. So we store the current year in a box: this year gets twenty twenty six. Next year, you change one line.

[a2e] Second: look at the age bands. They overlap. Toddler is one to five, and child is five to twelve. Five is in both. Adult ends at thirty five, where middle age starts. And middle age ends at fifty, where senior starts.

[a2f] So when do you become a child: at five, or at six? The sheet allows two readings. Option A: each stage starts at the first age in its band. One, five, thirteen, twenty, thirty five, and fifty.

[a2f2] Option B: a shared age stays in the earlier band. Then child starts at six, middle age at thirty six, and senior at fifty one. For someone born in two thousand and three, option A says child in two thousand and eight, and option B says two thousand and nine.

[a2f3] The sheet doesn't say which one it means, so ask your TA or instructor in the lab. In this video, we use option A. For option B, you'd change just those three numbers.

[a2g] Let's draw it as a timeline, for someone born in two thousand and three.

[a2h] Now is twenty twenty six. Twenty twenty six minus two thousand and three: twenty three years old.

[a2i] In twenty eighty three, they'll be twenty eighty three minus two thousand and three: eighty. The sheet's example sentence just shows the wording. Its two ages don't come from the same birth year, so don't try to match those numbers.

[a2j] And each stage starts at the birth year plus the stage's first age. Toddler: plus one, two thousand and four. Child: plus five, two thousand and eight. Teen: plus thirteen, twenty sixteen. Adult: plus twenty, twenty twenty three. Middle age: plus thirty five, twenty thirty eight. Senior: plus fifty, twenty fifty three.

[a2k] Step two: break it down. Get the two years. Work out the two ages and print them. Then work out the six stage years, and print them.

[a2l] Step three: the patterns. Input, process, output, of course. And every calculation is a sentence turned into a formula: age is this year minus the birth year. That's Formula from words.

[a2m] Step four: plan. Under the heading, the current year. Then three comments: get the birth year and a future year; ages now and in the future; and the year each stage starts.

[a2n] Step five: build. The two inputs, each wrapped in int, because we need to do maths with them. The sheet doesn't give the prompts' words, so any clear prompt is fine.

[a2o] Then the two ages, as subtractions.

[a2p] The message is long, so we build it in pieces, each stored in its own variable. sentence1 is You are, the age now, and years old now, with a full stop. sentence2 is You will be, the future age, and years old.

[a2q] Then the print joins the pieces. sentence1, a space, sentence2, then space, in, space, and the future year. Run it now, with two thousand and three and twenty eighty three.

[a2r] You are twenty three years old now. You will be eighty years old in twenty eighty three. That matches our timeline.

[a2s] Now the six stage years, each one the birth year plus that stage's first age.

[a2t] And the sentence, in four parts. Parts two and three start with a comma and a space. Part four starts with a space and the word and, like the sheet's sentence, and it ends with the full stop.

[a2u] Step six: check. Run the finished program with two thousand and three and twenty eighty three, and follow it line by line.

[a2c1] Line six. this year gets twenty twenty six.

[a2c2] Line eight. The prompt appears, the user types two thousand and three, and int stores it in birth year.

[a2c3] Line nine. Twenty eighty three goes into future year.

[a2c4] Line eleven. Age now: twenty twenty six minus two thousand and three. Twenty three.

[a2c5] Line twelve. Age future: twenty eighty three minus two thousand and three. Eighty.

[a2c6] Line thirteen. str turns twenty three into a string, and plus joins the pieces. sentence1 holds: You are twenty three years old now.

[a2c7] Line fourteen. sentence2 holds: You will be eighty years old.

[a2c8] Line fifteen prints the whole first sentence.

[a2v] Now the lower part of the file. Memory only shows the boxes this part uses: the birth year, and the six stage years.

[a2c9] Line seventeen. toddler gets two thousand and three plus one: two thousand and four.

[a2c10] Line eighteen. child: plus five, two thousand and eight.

[a2c11] Line nineteen. teen: plus thirteen, twenty sixteen.

[a2c12] Line twenty. adult: plus twenty, twenty twenty three.

[a2c13] Line twenty one. middle age: plus thirty five, twenty thirty eight.

[a2c14] Line twenty two. senior: plus fifty, twenty fifty three.

[a2c15] Lines twenty three to twenty six build the four parts of the sentence. They're long strings, so we haven't drawn their boxes.

[a2c16] Line twenty seven joins the four parts and prints them. It's one long line. The shell window wraps it, so it fits on the screen.

[a2w] Every year matches our timeline. Assignment two is done.

[b2a] Bug hunt. In this version, one str is missing. Let's run it.

[b2b] TypeError: can only concatenate str, not int, to str. In plain words: plus can join a string to a string, but here it was asked to join an int onto a string.

[b2c] The line above shows where: line thirteen, and the marks underneath point at the plus, next to age now. Memory shows that age now holds twenty three, an int.

[b2d] The fix: str of age now. Run it again, and the first sentence prints.

[a4a] Assignment four: a currency converter. Step one: understand. The sheet says one US dollar is two hundred and seventy seven point one nine rupees today, and to hard-code that rate in a variable.

[a4b] The user enters an amount in dollars, and the program shows the amount in rupees, rounded to the nearest rupee.

[a4c] Before the code, switch off assignment two. Three quotes on the line before its heading, and three more after its last line. Now it's green, and it won't run.

[a4d] Let's work out an example by hand. Twenty five dollars, at two hundred and seventy seven point one nine rupees each.

[a4e] Twenty five times two hundred and seventy seven is six thousand nine hundred and twenty five. Twenty five times zero point one nine is four point seven five. Altogether, six thousand nine hundred and twenty nine point seven five rupees.

[a4f] To the nearest rupee, that's six thousand nine hundred and thirty.

[a4g] Steps two and three. Store the rate, get the dollars, convert and round, print. Input, process, output, and the formula comes from the words: rupees are dollars times the rate.

[a4h] Steps four and five: plan and build. rate gets two hundred and seventy seven point one nine. The dollars come from input, with float, because a customer might change twelve dollars fifty.

[a4i] rupees gets round of dollars times rate. Inside the brackets first, then round. And the print joins a label to the rupees, with str.

[a4j] Step six: check, with twenty five dollars.

[a4c1] Line thirty two. rate gets two hundred and seventy seven point one nine.

[a4c2] Line thirty three. The user types twenty five, and float stores twenty five point zero in dollars.

[a4c3] Line thirty four. Twenty five point zero times the rate is six thousand nine hundred and twenty nine point seven five. round gives six thousand nine hundred and thirty. An int.

[a4c4] Line thirty five prints it. It matches the hand working.

[a4k] One detail about round, from video one point four. When an amount lands exactly on a half, round goes to the even neighbour. One hundred and fifty dollars is forty one thousand five hundred and seventy eight point five rupees, and round gives forty one thousand five hundred and seventy eight, not seventy nine. It only happens on an exact half. The sheet doesn't say which way a half should go, so if it matters, ask your TA.

[b4a] Bug hunt. Here, someone used int instead of float for the dollars. It works for twenty five. But a customer changes twelve dollars fifty.

[b4b] ValueError: invalid literal for int, with base ten: twelve point five. int only understands whole numbers, so the text twelve point five makes it stop.

[b4c] The fix is float, which understands a decimal point. Now twelve fifty gives three thousand four hundred and sixty five rupees.

[a5a] Assignment five: weekdays. Step one: understand. The program asks what day of the week it is today, as a number. One means Monday, two means Tuesday, five means Friday, and so on.

[a5b] Then it asks for a number of days, like fifty four, and says which day of the week it will be after that many days. The output is: It will be, x t h day of the week, after fifty four days from today.

[a5c] That x t h can be read two ways. Option A: print the number with t h after it, exactly like the template. That gives six t h, but also one t h, two t h and three t h, which isn't proper English. Option B: the proper endings, first, second, third. That needs if, from unit two.

[a5x] Ask your TA or instructor which one they expect. In this video, we use option A.

[a5d] Picture the week as a ring, like the clock from video one point four. Seven days, numbered one to seven, and after Sunday it goes round to Monday again.

[a5e] Say today is Monday, day one, and we jump fifty four days. Every seven days brings us back to Monday. Fifty four floor divided by seven is seven: seven full weeks, back to Monday.

[a5f] Fifty four mod seven is five: five extra days. Tuesday, Wednesday, Thursday, Friday, Saturday. Day six.

[a5g] Steps two and three. Get today and the number of days, work out the new day, print it. Input, process, output. And going round the week is the Remainder tricks pattern. The card's weekday line is: today plus days, in brackets, mod seven.

[a5h] Steps four and five: plan, and build. Two inputs, with int. Then the card's formula: later gets today plus days, in brackets, mod seven. And the print.

[a5i] Run it with Monday, day one, and fifty four days.

[a5j] It will be sixth day of the week after fifty four days from today. Saturday. That matches the ring. Are we done?

[a5k] Step six says: check, with more than one example. Try the edges. What about a day that lands on Sunday? Today is Tuesday, day two, and again fifty four days. Seven weeks, plus five days, from Tuesday: Wednesday, Thursday, Friday, Saturday, Sunday. If Sunday is day seven, we expect seven.

[a5l] Day zero. If Sunday is day seven, there is no day zero.

[b5a] Bug hunt. Let's dry run the formula by hand, on paper. Today is two, days is fifty four.

[b5b] Two plus fifty four is fifty six. Fifty six mod seven: fifty six is exactly eight weeks, so nothing is left over. Zero.

[b5c] That's the problem. Mod seven always gives an answer from zero to six. It can never give seven. So Sunday, which should be seven, comes out as zero. The card's formula works for days numbered zero to six, as in video one point four. Our lab numbers them one to seven.

[b5o1] But is zero really wrong? Look at the sheet again. It says one means Monday, but it never says which number Sunday gets.

[b5o2] Option A: Sunday is seven, so the days run from one to seven. Then zero is a bug, and the formula needs a fix. Option B: Sunday is zero, so the days run from zero to six. Then the card's formula already works, and this run prints zero t h day of the week.

[b5o3] Ask your TA or instructor which numbering they expect. In this video, we use option A, so let's fix it.

[b5d] The fix has three small steps. First, take one off today. Monday becomes zero, Tuesday becomes one, and so on, up to Sunday, which becomes six. Now the days are numbered zero to six, just like in video one point four.

[b5e] Second, add the days, and take mod seven, exactly as the card does. With days numbered zero to six, that works, and the answer is from zero to six.

[b5f] Third, add one back, to return to the lab's numbering. Zero becomes one, Monday, and six becomes seven, Sunday. So the answer is from one to seven again.

[b5g] In one line: later gets, open bracket, today minus one plus days, close bracket, mod seven, plus one. The brackets matter: mod goes before plus and minus, so the brackets make Python finish the sum first.

[b5h] Check by hand. Tuesday: two minus one plus fifty four is fifty five. Fifty five mod seven is six. Plus one: seven. Sunday.

[b5i] And Monday: one minus one plus fifty four is fifty four. Mod seven is five. Plus one: six. Still Saturday.

[a5m] Now the full check, in the program. Today two, fifty four days.

[a5c1] Line forty. The user types two, for Tuesday. int stores it in today.

[a5c2] Line forty one. Fifty four goes into days.

[a5c3] Line forty three. Inside the brackets: two minus one plus fifty four, fifty five. Mod seven: six. Plus one: seven.

[a5c4] Line forty five. It will be seventh day of the week after fifty four days from today. Sunday. Correct.

[a5n] Assignment five is done. And this is why step six asks you to test more than the first example.

[pma] Last task: the profit margin analyzer. Step one: understand. The program asks for the selling price, then the cost price.

[pmb] It works out the profit, which is the selling price minus the cost price. And the profit margin, as a percentage of the selling price. Then it shows all four values, with labels.

[pmc] There's no sample output on the sheet, so we choose labels in the same style as the invoice in Lab 9. Any clear labels are fine. If you're unsure, ask your TA.

[pmd] By hand first. A shop sells a bag for five hundred rupees. It cost the shop four hundred. The profit is one hundred.

[pme] As a percentage of the selling price: one hundred out of five hundred. Divide by the selling price, then multiply by a hundred. Twenty percent.

[pmf] Steps two and three. Get two prices, work out the profit and the margin, print four lines. Input, process, output, and two formulas from words.

[pmg] Steps four and five: plan and build. Two inputs with int, for whole rupees. If your prices can have paisa, use float instead. profit is selling price minus cost price. margin is profit divided by selling price, times a hundred.

[pmh] And four print lines. The margin line ends with a percent sign, joined on as a string. Inside quotes, the percent sign is just a character to print. It isn't mod.

[pmi] Step six: check, with five hundred and four hundred.

[pmc1] Line fifty. The user types five hundred: the selling price.

[pmc2] Line fifty one. Four hundred: the cost price.

[pmc3] Line fifty three. profit gets five hundred minus four hundred: one hundred.

[pmc4] Line fifty four. Divide and multiply are worked out left to right. One hundred divided by five hundred is zero point two. Times a hundred: twenty point zero. A float, because of the division.

[pmc5] Line fifty six. Selling Price equals R s dot five hundred.

[pmc6] Line fifty seven. Cost Price equals R s dot four hundred.

[pmc7] Line fifty eight. Profit equals R s dot one hundred.

[pmc8] Line fifty nine. Profit Margin equals twenty point zero percent. The point zero is just how Python shows a float. Twenty, as we worked out by hand.

[bpa] Last bug hunt. This version runs, and prints a margin. Let's run it with five hundred and four hundred.

[bpb] Twenty five percent. Our hand working said twenty. No error message, so we compare with the hand working, and look at the margin line.

[bpc] It divides by the cost price, not the selling price. The sheet says: as a percentage of the selling price. One hundred out of four hundred is twenty five percent. That's a real number in business, but it isn't the one the task asks for.

[bpd] The fix: divide by selling price. Twenty point zero percent again.

[rc1] Let's recap Lab 9A. One file, with a heading for each problem, and three quotes to switch off the ones you've finished.

[rc2] When a value can't come from the user, like the current year or the exchange rate, store it in a variable at the top, so it's easy to change.

[rc3] A long message can be built in pieces, each in its own variable, then joined in one print.

[rc4] round gives the nearest whole rupee, and an exact half goes to the even neighbour.

[rc5] For days numbered one to seven: today minus one plus days, in brackets, mod seven, plus one.

[rc6] Margin is the profit divided by the selling price, times a hundred. And always test more than one example.

[rc6b] And when the sheet can be read in more than one way, know the options, then ask your TA or instructor.

[rc7] That's the end of unit one. Next: unit two, comparisons, if and else.
