# Script — Unit 1 · Video 1.6: Printing results the class way

Prepares for Lab 8 T1–T2 and S2 Lab 9 (Calculator, Invoice): str(), building messages, matching the sample output exactly, and the + / str() class style.

Each [tag] is one narration beat in the video.

[intro] In the last video, Python refused to join text and a number. In this video, you'll fix that, and learn to print results exactly the way your labs ask.

[intro2] You'll meet s t r, which turns a number into text. You'll build full messages, piece by piece. And you'll see why your output has to match the lab character for character, and which ways of printing lose marks.

[s1] Here's the problem from the last video. total holds fifty, an int. Plus can't join a string and an int, so Python stops with a TypeError.

[s2] The fix is s t r. Put a number inside the brackets of s t r, and you get back a string: the same digits, written as text.

[s3] The shell shows quotes around the answer, because it's a string now. And type agrees: s t r.

[s4] So the rule is simple. To join a number onto text, wrap the number in s t r first.

[w1] Here's a small bill. Let's dry run it.

[w2] Line one: price gets fifty.

[w3] Line two: quantity gets three.

[w4] Line three. Right side first: fifty times three is one hundred and fifty. total gets one hundred and fifty, an int.

[w5] Line four. Python works from the inside out. First it looks in the total box, and finds one hundred and fifty. Then s t r turns that into the string one five zero. Now both sides of the plus are strings, so plus joins them.

[w6] print shows the joined string: Total: Rs. one hundred and fifty.

[w7] And look at memory. total is still an int. s t r made a text copy of the number, for the message. It didn't change what's in the box.

[b1] Most messages in the labs mix text and values. Say we want the program to print this: Sara bought 3 cups of tea.

[b2] First, split it into pieces. Some pieces come from boxes: the customer, the quantity, and the item. The rest is text that never changes. We type that part ourselves, in quotes.

[b3] Now look at the spaces. The spaces around bought, and around cups of, belong to the text pieces. So they go inside the quotes: space, bought, space.

[b4] Now write each piece as code. The text pieces go in quotes. customer and item already hold strings, so they go in as they are. quantity holds an int, so it needs s t r.

[b5] Join the pieces with plus, and put the whole thing inside print.

[b6] Let's run it. Line one: customer gets Sara.

[b7] Line two: item gets tea.

[b8] Line three: quantity gets three, an int.

[b9] Line four. Python looks in each box, turns the three into text with s t r, and joins all five pieces from left to right. Then print shows the result.

[b10] Sara bought 3 cups of tea, with every space exactly where it should be.

[f1] One thing to expect when you use s t r on a float. Remember from video one point three: divide always gives a float.

[f2] Line one: total gets three hundred.

[f3] Line two: three hundred divided by two. The answer is one hundred and fifty point zero, a float, because divide always gives a float.

[f4] Line three. s t r writes the number exactly as Python holds it, so the point zero stays: Each pays Rs. one fifty point zero.

[f5] The same in the shell. s t r of eight point zero is the string eight point zero. And s t r of forty nine point nine nine is forty nine point nine nine.

[f6] So when your output shows point zero, it's because the value is a float. Check whether the lab's sample output shows it too. We'll handle each case in the lab guides.

[m1] Your labs often give you a sample output. And some labs are checked automatically, by a program. Your output has to match the sample character for character: every space, every capital letter, every colon and full stop.

[m2] Here's a line from the calculator task in the Section 2 lab. The user typed nine and four, and the program prints: The sum of 9 and 4 is 13.

[m3] Now four attempts. The first one is missing the space before thirteen.

[m4] The second starts with a small t.

[m5] The third has a full stop at the end that the sample doesn't have.

[m6] And the fourth is missing the space after the nine.

[m7] To a person, these all look fine. To an automatic checker, every one of them is wrong.

[m8] So build the line from pieces, the same way as before. Each text piece carries its own spaces: The sum of, with a space at the end. Space, and, space. And space, is, space.

[m9] Run it, and compare with the sample, one character at a time.

[m10] It matches exactly.

[m11] A good habit: copy the exact wording from the lab sheet, then check every space against the sample, one at a time.

[c1] One more rule, and this one is about marks. Your lab sheets say: write your output the way it was taught in class. If you use other ways of printing, you get only one third of the marks.

[c2] You'll see two other ways all over the internet, and A I tools love them. Here they are, just so you recognise them.

[c3] The first is called an f string. It has the letter f before the quote, and curly brackets around the variable.

[c4] The second gives print two things, separated by a comma. print puts a space between them by itself.

[c5] Both work in Python, and both print exactly the same line. They're not wrong. They're just not the class style.

[c6] So in this course, always use plus and s t r. That's the version that gets full marks.

[ph1] You met IDLE's calltips in video one point four. print has one too, and it explains a lot about your output. Type print, and an open bracket.

[ph2] Read it piece by piece. Star args means print takes any number of values, separated by commas.

[ph3] sep, a space in quotes, is the separator: what print puts between values separated by commas. That's why the comma version you just saw added a space by itself. Commas still lose marks in this course, so keep joining with plus.

[ph4] end is what print writes at the very end. By default, it's backslash n. Inside quotes, backslash n means a new line. You'll use it again in the next video. That's why each print starts on a line of its own.

[ph5] Ignore file and flush for now. Underneath is Python's own one-line description of print.

[ph6] Finish the line, and add a second print. The calltip pops up again, and closes at the closing bracket. Run it.

[ph7] Two prints, two lines. The first print ended with a new line, so the second one started on the next line.

[ph8] Now give end an empty string: comma, end equals, and two quotes with nothing between them. This print ends with nothing, so the next print carries on, on the same line. Run it again.

[ph9] Total: Rs. one fifty, on one line. The space before R s came from the second print's quotes.

[ph10] And print with nothing in the brackets prints no values, then its end, a new line. So it gives you an empty line. Later labs use it for blank lines between the parts of a report.

[ph11] Lab checks compare your output exactly, so every line ending counts, just like every space. end is allowed in your labs. Commas and f strings still lose marks.

[bh1] Bug hunt. This program should match the sample output on the right. Let's run it.

[bh2] No error message. But compare the second line with the sample, character by character. Price, colon, space, R s, full stop. Then the sample has a space, before one twenty. Ours doesn't.

[bh3] The bug is inside the quotes on line four. The text ends straight after the full stop, and s t r never adds a space. The fix: put a space before the closing quote.

[bh4] Run it again. Now it matches, character for character.

[bh5] Second bug. Same program, but something is missing on line four. Try to spot it before we run it.

[bh6] Line three works, because item is a string. Line four stops, with the TypeError from the last video: can only concatenate s t r, not int, to s t r.

[bh7] price holds an int, and plus can't join it to text. Wrap it in s t r, and run again.

[bh8] Notice that line three never needed s t r. item is already a string. Only numbers need s t r.

[p1] Your turn. Dry run this program, and write down exactly what the shell shows. Every space and every full stop counts.

[p2] Pause the video now.

[p3] Let's check. Line one: item gets Samosa.

[p4] Line two: price gets thirty.

[p5] Line three: quantity gets four.

[p6] Line four: thirty times four. total gets one hundred and twenty.

[p7] Line five: Samosa, plus space x, plus the string four. Samosa x4. There's no space between the x and the four, because there's no space in the quotes.

[p8] Line six: Total colon, plus space R s dot space, plus one two zero. Two text pieces, joined: Total: Rs. 120, with the space coming from the second piece.

[p9] Line seven: one hundred and twenty divided by two. Divide always gives a float: sixty point zero.

[p10] Line eight: Share: Rs. sixty point zero. s t r keeps the point zero.

[p11] Samosa x4. Total: Rs. 120. Share: Rs. 60.0. If you got the point zero, well done.

[rc1] Let's recap. s t r turns a number into a string, so it can be joined onto text with plus. It doesn't change the box.

[rc2] To build a message: split it into pieces, put the fixed text in quotes, with its spaces inside the quotes, wrap numbers in s t r, and join it all with plus.

[rc3] s t r of a float keeps its decimal point, so a float like one fifty point zero prints as one fifty point zero.

[rc4] Match the lab's sample output character for character. And use plus with s t r: f strings and commas only get one third of the marks.

[rc5] So far, every value has been written in the code. In the next video, your program will ask the user, with input.
