# Script — Unit 1 · Video 3: Arithmetic: + − * / and order of operations

Prepares for S2 Lab 9 (Calculator) and Lab 8: int and float, the four operators, order of operations and brackets.

Each [tag] is one narration beat in the video.

[intro] In the last video, you stored values in boxes, and you had a first look at the types of value. In this video, we put numbers to work.

[intro2] You'll add, subtract, multiply and divide, and see exactly what type of number each calculation gives you. You'll learn the order Python works out a long calculation in, and how brackets let you choose the order. And we'll catch a classic bug that gives a wrong answer, with no error message at all.

[n1] Back in video one point two, you met two types of number. Let's look at them properly now.

[n2] An int is a whole number, with no decimal point. Like a quantity: three shirts. Or a price in whole rupees, like one hundred and twenty, or fifteen hundred.

[n3] A float is a number with a decimal point. Like a price with paisa, forty nine point nine nine. Or a tax rate, zero point zero eight.

[n4] Watch out for this pair. Five is an int. Five point zero is the same amount, but it's written with a decimal point, so its type is float. The decimal point decides the type, not the size of the number.

[n5] One more thing about writing numbers: never use a comma. Fifteen hundred is written one, five, zero, zero. In Python, a comma means something else, so one comma five hundred is not fifteen hundred.

[op1] You can do arithmetic straight in the shell. Type a calculation at the prompt, press Enter, and the shell shows the answer. Seven plus three: ten.

[op2] Minus is the ordinary minus sign. Seven minus three: four.

[op3] For multiplication, Python doesn't use the letter x. It uses the star, also called an asterisk. On most keyboards it's shift and eight. Seven times three: twenty one.

[op4] And for division, Python uses the forward slash. Ten divided by four: two point five.

[op5] Notice the spaces around each operator. Python doesn't need them, but they make code much easier to read, so we'll always use them.

[op6] The shell shows answers by itself, but a program file doesn't. In a program, you print. print can show a calculation directly: Python works out what's inside the brackets first, then prints the answer.

[dv1] Now something that surprises almost everyone. What do you think ten divided by two gives?

[dv2] Not five. Five point zero. Division with a slash always gives a float, even when the answer is a whole number.

[dv3] Nine divided by three: three point zero. And if we ask type, Python confirms it. Ten divided by two is a float.

[dv4] Why does this matter? In your labs, the output has to match the sample exactly. If the sample shows five, and your program shows five point zero, that's a mismatch. In the next video, you'll meet a different kind of division, for whole numbers.

[mx1] What about the other three operators? With two ints, plus, minus and times all give an int. Seven plus three is ten, an int.

[mx2] But if either number is a float, the answer is a float. Seven plus two point five: nine point five.

[mx3] Even when the answer looks whole. Two times one point five is three point zero. It's a float, because one point five is a float.

[mx4] So here's the whole rule. Plus, minus and times: an int with an int gives an int. If a float is involved, you get a float. And division always gives a float.

[sc1] In the last video, the right side of an equals sign was always a plain value. Now it can be a calculation. Here's a line from our shop: total gets one hundred and twenty times three.

[sc2] Remember: right side first. Python works out the whole right side before it touches any box.

[sc2b] Under the code, we'll show Python's working: the calculation as it's written, then each step, down to the answer. This isn't part of IDLE. We draw it so you can see the steps Python takes.

[sc3] Line one. One hundred and twenty times three is three hundred and sixty. Only then does Python store the result. The total box now holds three hundred and sixty, an int.

[sc4] The box holds the answer, not the calculation. Python doesn't remember that the three hundred and sixty came from a multiplication.

[sc5] Line two: print total. Python looks in the total box, and shows three hundred and sixty.

[cb1] A calculation can use boxes too. Here, the price and the quantity each get their own box, and the subtotal is worked out from them.

[cb2] Line one: the price box gets one hundred and twenty.

[cb3] Line two: the quantity box gets three.

[cb4] Line three. Right side first: price times quantity. Python looks in the price box, and copies one hundred and twenty. Then it looks in the quantity box, and copies three. One hundred and twenty times three is three hundred and sixty. That goes into a new box, subtotal.

[cb5] Line four: print subtotal. Three hundred and sixty.

[cb6] Now the price goes up to one hundred and fifty. We change line one, and run the program again.

[cb7] Same formula, new answer: four hundred and fifty. That's why we calculate with boxes. The formula is written once, and it works for any values in the boxes.

[bo1] When a calculation has more than one operator, which part does Python work out first? Here's a bill: a delivery charge of fifty rupees, plus two items at one hundred and twenty rupees each.

[bo2] If you worked strictly left to right, you'd do fifty plus two, that's fifty two, then times one hundred and twenty: six thousand two hundred and forty. That's not what we meant, and it's not what Python does.

[bo3] Python follows the same rules as maths class, which you may know as BODMAS, or PEMDAS. Brackets first. Then multiplication and division. Then addition and subtraction.

[bo4] So in this bill, the multiplication goes first: two times one hundred and twenty is two hundred and forty. Then fifty plus two hundred and forty: two hundred and ninety. The shell agrees.

[bo5] When operators are on the same level, Python works left to right. Twelve divided by two, times three. Divide and multiply are on the same level, so it's left to right: twelve divided by two is six point zero, then times three is eighteen point zero.

[bo6] Careful here. In BODMAS, the D comes before the M, but that doesn't mean division goes first. They're equal partners: whichever comes first, reading left to right.

[bo7] The same goes for plus and minus. Ten minus four minus three: ten minus four is six, then six minus three is three.

[br1] To choose a different order, use brackets. Python always works out what's inside brackets first. Here's a sale: the price is one hundred and twenty, we take twenty rupees off each item, and the customer buys three.

[br2] Without brackets, Python multiplies first: twenty times three is sixty. One hundred and twenty minus sixty: sixty rupees for three items. A very cheap sale.

[br3] With brackets around the price minus the discount, that part is worked out first: one hundred. Then one hundred times three: three hundred. That's the bill we meant.

[br4] So when in doubt, add brackets. Extra brackets never change a correct answer, and they make your meaning clear to anyone reading your code.

[fp1] One honest warning about floats. Let's try zero point one plus zero point two in the shell.

[fp2] You might expect zero point three. Python shows zero point three, then a long row of zeros, and a four at the end. This isn't a mistake in your code.

[fp3] Computers store decimals in binary, and some decimals can't be stored exactly. It's like one third, which can't be written exactly as a decimal: zero point three three three goes on forever. The difference is tiny, but sometimes it shows when you print. In the next video, you'll learn round, which tidies numbers like this.

[bg1] Bug hunt. Our shop sold six hundred rupees' worth in January, nine hundred in February, and three hundred in March. This program should print the average sales per month.

[bg2] Before running anything, work out the answer you expect, by hand. Six hundred plus nine hundred plus three hundred is eighteen hundred. Divided by three months: six hundred.

[bg3] Now let's dry run it. Line one: jan gets six hundred.

[bg4] Line two: feb gets nine hundred.

[bg5] Line three: mar gets three hundred.

[bg6] Line four. Right side first. Python looks up the three boxes: six hundred, nine hundred, and three hundred.

[bg6b] Now the order of operations. The first two operators are both plus. Same level, so left to right: six hundred plus nine hundred is fifteen hundred.

[bg6c] Next comes plus three hundred divided by three. Division comes before addition, so Python divides before it adds. And the division takes only the number right next to it, the three hundred. Three hundred divided by three: one hundred point zero.

[bg6d] Then fifteen hundred plus one hundred point zero: sixteen hundred point zero. The average box now holds sixteen hundred point zero.

[bg7] Line five prints sixteen hundred point zero. There's no error message. Just a wrong answer.

[bg8] A quick sense check catches it. An average can never be bigger than all of the values it's the average of. Sixteen hundred is bigger than every single month.

[bg9] The fix is brackets. Add up the three months first, then divide. Let's run it again.

[bg9b] Lines one to three fill the same three boxes as before.

[bg10] Line four. Python looks up the same three boxes.

[bg10b] Now the brackets go first: six hundred plus nine hundred plus three hundred is eighteen hundred.

[bg10c] Then divided by three: six hundred point zero. It's a float, because division always gives a float.

[bg11] Line five prints six hundred point zero, which matches our answer by hand. This bug is so common it's worth remembering: an average needs brackets around the total.

[pr1] Your turn. Dry run this program on paper. Keep track of each box, and write down exactly what the shell shows. Be careful with line three, and with the type of each answer.

[pr2] Pause the video now.

[pr3] Let's check. Line one: price gets two hundred and fifty.

[pr4] Line two: quantity gets four.

[pr5] Line three. Right side first. Times comes before plus: two hundred and fifty times four is one thousand. Then one hundred and fifty plus one thousand: eleven hundred and fifty. Two ints, so it's an int.

[pr6] Line four prints eleven hundred and fifty.

[pr7] Line five. Eleven hundred and fifty divided by four is two hundred and eighty seven point five. Division, so it's a float.

[pr8] Line six prints two hundred and eighty seven point five.

[pr9] Eleven hundred and fifty, then two hundred and eighty seven point five. If you got both, including the order of operations on line three, well done.

[rc1] Let's recap. Python has two kinds of number: int, a whole number, and float, which has a decimal point.

[rc2] Plus, minus and times on two ints give an int. If a float is involved, you get a float. And division with a slash always gives a float.

[rc3] The right side of an equals sign can be a calculation, using values and boxes. Python works it out first, then stores the answer in the box on the left.

[rc4] Python follows BODMAS: brackets, then multiply and divide, then add and subtract. Operators on the same level go left to right.

[rc5] Use brackets to choose the order you mean, like the brackets around the total when you work out an average.

[rc6] In the next video: more operators. Whole number division, remainders, powers, and rounding.
