# Script — Unit 1 · Video 1.5: Strings: text vs numbers

Prepares for Lab 8 T1–T2 and S2 Lab 9 (Concatenation): strings vs numbers, joining with +, and recognising the TypeError for text + number.

Each [tag] is one narration beat in the video.

[intro] In video one point two, you met strings: text, inside quotes. In this video, we look at them properly.

[intro2] You'll see why the quotes matter so much, how to join strings together with plus, and what happens when you try to join text and a number. That last one is one of the most common errors in the first labs, so it's worth getting right.

[tx1] A string is text: a row of characters, written between quotes. Characters means letters, but also spaces, digits, and symbols, like a colon or a full stop.

[tx2] This string has seven characters. Four letters, one space, and two digits. The space counts. It's a character, just like the letters.

[tx3] All of these are strings. A customer. A few words with spaces. A shop sign with digits in it. And even one digit on its own, like five, in quotes. The type tag is the same for all of them: s t r.

[tx4] The quotes are not part of the text. They only show Python where the text starts, and where it ends.

[tx5] In the shell, if you type a string on its own, the shell shows it back with quotes. That's the shell telling you: this value is a string.

[tx6] print shows the text itself, so the quotes don't appear. Same string, shown two different ways.

[q1] Now the most important idea in this video. Five in quotes, and five without quotes, look almost the same. To Python, they are completely different things.

[q2] Five without quotes is a number: an int. It's an amount. You can do arithmetic with it, like you did in the last two videos.

[q3] Five in quotes is a string. It's one character, the digit five, written down. Python treats it like any other text, exactly the same as a letter.

[q4] Python doesn't look at the characters and think: that looks like a number. The quotes decide. Quotes mean string. Always.

[q5] Let's see both in memory. Line one: quantity gets five, with no quotes. Look at the tag: int.

[q6] Line two: shelf gets five, in quotes. The box shows the quotes, and the tag says s t r.

[q7] type always tells you the truth. Type of five in quotes: s t r. Type of five: int. And forty nine point nine nine in quotes is a string too, not a float.

[q8] Why would anyone keep digits as text? Think of a shelf number, a phone number, or your student ID. You never do arithmetic with those. And soon you'll see that everything a user types arrives as a string, digits included.

[j1] With numbers, plus means add. With two strings, plus means join. Python puts the second string straight after the first, and makes one new, longer string.

[j2] Tea, plus cup, gives teacup. One string, with the quotes around the whole thing.

[j3] Joining strings is called concatenation. Your lab sheets use that word a lot, so remember it: concatenate means join.

[j4] Let's dry run a program that joins a customer's first name and last name.

[j5] Line one: first name gets Sara.

[j6] Line two: last name gets Khan.

[j7] Line three. Right side first. Python looks in the two boxes, and finds Sara and Khan. Then plus joins them into one string, and it goes into the customer box.

[j8] Look closely at what's in the box: Sara Khan, with no space. Plus never adds a space. It joins exactly the characters that are there, and neither string has a space in it.

[j9] Line four prints it, with no space.

[j10] If you want a space, you have to add it yourself, as a string of its own: quote, space, quote. That's a string with exactly one character in it, a space.

[j11] Python joins from left to right. Sara, plus the space, gives Sara with a space after it. Then plus Khan gives Sara Khan.

[j12] Let's run it again. This time the customer box holds Sara, space, Khan.

[j13] And the output has its space.

[j14] You can also put the space inside a string you type. Customer, colon, space, in quotes, plus the customer, gives Customer: Sara Khan. You'll build messages like this all the time in the next video.

[n1] Now put the two ideas together. What does five in quotes, plus five in quotes, give? Have a guess.

[n2] First, without quotes. Five plus five. These are two numbers, so plus adds them: ten.

[n3] Now with quotes. These are two strings, so plus joins them. The digit five, then the digit five: the string five five. Not ten.

[n4] Python isn't being silly. Plus did exactly what plus does with strings. It never looks inside to check whether the characters happen to be digits.

[n5] Remember this one. In video one point seven, you'll ask the user to type numbers, and Python gives you whatever they typed as strings. Join three of them, five, three and two, and you get the string five three two, instead of ten. You'll know exactly why.

[r1] One more operator works with a string: times. A string, times a whole number, repeats the string that many times. A dash, times twenty, gives one string of twenty dashes.

[r1b] Print it, and you see the line itself, without the quotes. This is how you'll make the separator lines in your lab reports, to keep one block of output apart from the next.

[r2] And five in quotes, times three, gives five five five, not fifteen. It's text, so it's repeated, not multiplied.

[t1] Whenever a result surprises you, check its type. Python works out what's inside the brackets first, then tells you the type of the result.

[t2] Five in quotes plus five in quotes: a string, even though every character in it is a digit. Five plus five: an int.

[t3] Checking the type is a habit that will save you many times in the labs.

[e1] So plus adds two numbers, and joins two strings. What happens if you give it one of each? Here's a program that tries to print a total with a message in front of it.

[e2] Line one: total gets fifty, an int.

[e3] Line two. Python stops, with a red error message.

[e4] Read the last line first. TypeError: can only concatenate s t r, not int, to s t r. Concatenate means join. Python can only join a string to another string, and here it was given an int.

[e5] The lines above it say where it happened: line two of bill dot py. And under that, the code that failed: the print, with the plus in it.

[e6] Python won't guess what you meant. Did you want to add, or to join? It can't tell, so it stops.

[e7] For now, just recognise this one: can only concatenate s t r means you tried to join text and a number with plus. You'll learn to read every part of an error message in video one point nine. And the fix is the very first thing in the next video.

[p1] Your turn. Dry run this program on paper. Keep track of memory, and write down exactly what the shell shows. Watch the quotes, and watch the spaces.

[p2] Pause the video now.

[p3] Let's check. Line one: brand gets Tea.

[p4] Line two: shelf gets twelve, in quotes. So it's the string one two, not the number twelve.

[p5] Line three: row gets three, in quotes. Another string.

[p6] Line four. Tea, plus a space, plus House. Joined from left to right: Tea House, with a space, because we added one.

[p7] Line five: shelf plus row. Both are strings, so plus joins them: one, two, three. Not fifteen.

[p8] Line six prints sign: Tea House.

[p9] Line seven prints spot: one two three.

[p10] Tea House, and one two three. If you said fifteen, look again at the quotes on lines two and three.

[rc1] Let's recap. A string is text between quotes. The quotes decide the type: five in quotes is a string, and five without quotes is an int.

[rc2] Plus on two strings joins them, exactly as they are. That's called concatenation. It never adds a space, so you add the spaces yourself.

[rc3] So five in quotes plus five in quotes is five five, not ten. And a string times a whole number repeats it.

[rc4] When you're not sure, check with type. And plus with a string and a number gives a TypeError: Python won't join text and a number.

[rc5] In the next video, you'll fix that error, and learn to print results the way your labs expect.
