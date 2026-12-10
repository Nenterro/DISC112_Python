# Script — Unit 1 · Video 4: More operators: // % ** and round()

Prepares for S2 Lab 9 (Calculator) and S2 Lab 9A (Currency, Weekdays): quotient and remainder, the first pattern card, powers and rounding.

Each [tag] is one narration beat in the video.

[intro] In the last video, you used plus, minus, times and divide. In this video, four more tools for numbers.

[intro2] Whole number division and the remainder, which answer questions like 'how many full boxes, and how many left over?'. Powers. And rounding, to the nearest rupee. You'll also meet your first pattern card.

[sw1] Here's a problem from our shop. We have nine sweets, and we pack them into boxes of four. How many boxes can we fill? And how many sweets are left over?

[sw2] Let's pack them. Four sweets fill the first box.

[sw3] Four more fill the second box.

[sw4] Only one sweet is left. That's not enough for another box. So: two full boxes, and one left over.

[sw5] Ordinary division doesn't answer this. Nine divided by four is two point two five. But you can't sell a quarter of a box.

[sw6] Python has two operators made for this. Two slashes is called floor division, or integer division. It gives the number of whole times four fits into nine. That's the quotient: two. Two full boxes.

[sw7] The percent sign is called modulus, or mod for short. It gives the remainder: what's left over after the full boxes. Nine mod four is one.

[sw8] Careful: in Python, the percent sign has nothing to do with percentages. To work out eight percent, you multiply by zero point zero eight. You'll do that in video one point eight.

[sw9] This is exactly what your lab calculator asks for. With nine and four, the lab's sample output says: quotient is two, with a remainder of one.

[sw10] Here's a handy check. Full boxes times the box size, plus what's left over, gives back what you started with. Two times four, plus one, is nine.

[sw11] With two ints, both of these operators give an int, so there's no point zero to worry about.

[dw1] Now a bigger order. We have two hundred and fifty pens, and each box holds twelve. Let's dry run it.

[dw2] Line one: pens gets two hundred and fifty.

[dw3] Line two: per box gets twelve.

[dw4] Line three. Right side first: pens, floor divided by per box. Two hundred and fifty, two slashes, twelve. Twenty twelves make two hundred and forty, and twenty one twelves would be too many. So twelve fits in twenty whole times. The boxes box gets twenty.

[dw5] Line four: pens mod per box. Twenty full boxes use two hundred and forty pens, so ten are left over. The left over box gets ten.

[dw6] Line five prints twenty.

[dw7] And line six prints ten. Twenty full boxes, and ten pens left over. Check: twenty times twelve is two hundred and forty, plus ten is two hundred and fifty.

[ck1] The remainder has another very useful job: anything that goes round in a cycle, like the days of the week. It works like a clock. What matters is what's left over after the full rounds.

[ck2] Let's number the days, starting at zero. Monday is zero, Tuesday is one, and so on, up to Sunday, which is six. After six, it wraps round to zero again.

[ck3] Today is Thursday, day three. What day will it be fifty four days from now?

[ck4] Every seven days, we come back to the same day. So full weeks don't change anything. Fifty four, floor divided by seven, is seven: that's seven full weeks, and they bring us right back round to Thursday.

[ck5] Fifty four mod seven is five: five extra days. From Thursday, count five: Friday, Saturday, Sunday, Monday, Tuesday.

[ck6] In Python, we do it in one line: today plus days, in brackets, then mod seven. Three plus fifty four is fifty seven. Fifty seven mod seven is one. Day one: Tuesday.

[ck7] Mod seven takes away all the full weeks and keeps what's left over, so the answer is always from zero to six: always a real day.

[ck8] Notice the brackets. Mod is on the same level as times and divide, so it goes before plus. Without the brackets, Python works out fifty four mod seven first, which is five, then adds three, and gets eight. There's no day eight.

[ck9] Your lab numbers the days from one to seven, instead of zero to six. That needs one small extra step, and we'll work it out together in the lab guide.

[ck10] One more remainder trick: mod two tells you whether a whole number is even or odd. An even number splits into pairs with nothing left over, so mod two gives zero. An odd number always has one left over. You'll use this in unit four.

[pt1] Before we go on, a new tool. You've now seen the same small trick solve three different problems: sweets in boxes, pens in boxes, and days of the week. That's what we call a pattern.

[pt2] A pattern is a reusable way of solving a common kind of problem. Most lab tasks turn out to be a few patterns in different clothes. Once you recognise the pattern, you already know the shape of the code.

[pt3] In this course, each pattern gets a card like this one. At the top, the pattern's name: remainder tricks.

[pt4] Under it, the idea in one line. Floor division counts the full groups. Mod gives what's left over.

[pt5] Then a code skeleton: the shape of the code. The three underscores are blanks. You fill them in with the values or boxes from your own problem.

[pt6] Full boxes: something, floor divided by the group size. Left over: the same two, with mod. The day: today plus days, in brackets, mod seven. And even or odd: mod two.

[pt7] At the bottom: where you'll use it. Your lab calculator, the weekdays task, and odd and even numbers later on.

[pt8] Whenever a pattern comes back, in a lab guide or a later video, its card comes back too. By the end of the course, these cards are your toolbox.

[pw1] Next, powers. Two stars means 'to the power of'. Nine to the power of four means four nines, multiplied together: nine times nine times nine times nine.

[pw2] That's six thousand five hundred and sixty one. It's the exact line in your lab calculator: nine raised to the power of four is six five six one.

[pw3] If you use Excel, you might reach for the caret, the little hat symbol. Don't. In Python, the caret means something completely different. Nine caret four gives thirteen. No error message, just a wrong answer. For powers, always use two stars.

[pw4] Powers come before times and divide. That's the O in BODMAS: orders, which means powers. So two times three to the power of two is two times nine: eighteen.

[rd1] Last video, you saw that floats can show tiny surprises. Here's one from a real lab task: converting dollars to rupees. The rate is two hundred and seventy seven point one nine rupees to the dollar, and the customer has twelve dollars.

[rd2] Three thousand three hundred and twenty six point two seven nine nine nine, and so on. That's the tiny float surprise. The exact answer is point two eight. And nobody pays in such tiny fractions.

[rd3] round, with one number in its brackets, rounds to the nearest whole number. Here, the nearest rupee: three thousand three hundred and twenty six. The answer is an int.

[rd4] round can take a second number, after a comma: how many decimal places to keep. round of rupees, comma, two keeps two decimal places: three thousand three hundred and twenty six point two eight. Rupees and paisa.

[rd5] round gives you a new value. It doesn't change the box. The rupees box still holds the long number. To keep the rounded value, store it in a box: rounded gets round of rupees.

[ih1] How do you remember what goes inside round's brackets? You don't have to memorise it. IDLE gives you two hints while you type. They're real IDLE features, so you'll see them on your own screen too. Here's a new shell, with rupees stored again.

[ih2] The first hint is the Tab key. Type the start of a name, r o u, and press Tab. Only one name starts with r o u, so IDLE fills in the rest: round.

[ih3] The second hint appears when you type the open bracket. IDLE pops up a small yellow box under the line. It's called a calltip. It reminds you what goes in the brackets.

[ih4] Read it like a reminder card. The first word, number, is the value you want to round.

[ih5] Then, after a comma, n digits: how many decimal places to keep. Equals None means you're allowed to leave it out. That's why round of rupees, on its own, worked.

[ih6] Under that is the first line of Python's own description of round.

[ih7] Now the value to round. Type r, and press Tab. More than one name starts with r, so IDLE opens a list of every name it knows, in alphabetical order, and jumps to the first one that starts with r.

[ih8] Type u, and the list jumps to rupees. Your own names are in the list too, once they've been stored, like rupees here. Press Enter, and IDLE writes rupees in full. You can also pick with the arrow keys.

[ih9] Now a comma, and one decimal place. When you type the closing bracket, the calltip closes. Press Enter: three thousand three hundred and twenty six point three.

[ih10] So you never need to memorise how round is written. The calltip reminds you what goes in the brackets, and Tab spells names exactly.

[rd6] One more thing to know. When a number is exactly halfway, like two point five, Python rounds to the even neighbour. round of two point five gives two, and round of three point five gives four. It only happens at exactly point five, and it rarely matters in a lab. But now it won't surprise you.

[bh1] Bug hunt. This program should print how many full boxes the pens fill, and how many pens are left over. We already know the answers: twenty and ten. Let's dry run it.

[bh2] Line one: pens gets two hundred and fifty.

[bh3] Line two: per box gets twelve.

[bh4] Line three. Pens divided by per box. Two hundred and fifty divided by twelve is twenty point eight three three, and so on. The boxes box gets a float.

[bh5] That's the clue. A number of full boxes should be a whole number. You can't fill point eight of a box.

[bh6] Line four: the remainder is ten, which is right.

[bh7] Line five prints the long float. No error message, just a wrong answer.

[bh8] And line six prints ten.

[bh9] The bug is on line three: one slash, ordinary division, which always gives a float. The fix is two slashes, floor division, which counts the full boxes. Let's run it again.

[bh10] Twenty, and ten. One slash when you want the exact answer, like an average. Two slashes when you want to count whole things.

[pr1] Your turn. A delivery takes one hundred and thirty five minutes. Dry run this program on paper, and write down exactly what the shell shows. Watch out for one slash, and two.

[pr2] Pause the video now.

[pr3] Let's check. Line one: minutes gets one hundred and thirty five.

[pr4] Line two prints a calculation. One slash: one hundred and thirty five divided by sixty is two point two five. That's two and a quarter hours.

[pr5] Line three: hours gets minutes floor divided by sixty. Sixty fits into one hundred and thirty five two whole times. Two full hours.

[pr6] Line four: extra gets minutes mod sixty. Two hours use one hundred and twenty minutes, so fifteen are left over.

[pr7] Line five prints two.

[pr8] Line six prints fifteen.

[pr9] Two point two five, then two, then fifteen. The delivery takes two hours and fifteen minutes. If you got all three, well done.

[rc1] Let's recap. Two slashes, floor division, gives how many whole times one number fits into another. Nine floor divided by four is two.

[rc2] The percent sign, mod, gives the remainder: what's left over. Nine mod four is one. It's not a percentage.

[rc3] Mod is perfect for cycles. Today plus days, in brackets, mod seven, gives the day of the week. And mod two tells you even or odd.

[rc4] Two stars is a power. Nine to the power of four is six thousand five hundred and sixty one. Never the caret.

[rc5] round of a number gives the nearest whole number, and round with a comma and two keeps two decimal places. Exactly halfway goes to the even number.

[rc5b] And IDLE's hints: after a function's open bracket, the calltip shows what goes inside. Tab finishes a name, or opens a list to choose from.

[rc6] And you met your first pattern card: remainder tricks.

[rc7] In the next video, we turn from numbers to text, with strings.
