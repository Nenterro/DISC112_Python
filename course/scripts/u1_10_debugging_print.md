# Script — Unit 1 · Video 1.10: Debugging wrong answers with print

Prepares for every lab (the lab sheets' advice to write code bit by bit and print variables at every stage): logic errors, the debug print, the four-step method, and building a bit at a time.

Each [tag] is one narration beat in the video.

[intro] In the last video, Python stopped, and told you what went wrong. In this video, we tackle a sneakier kind of bug. The program runs to the end, no red text appears, but the answer is wrong.

[intro2] You'll learn a four-step method to find these bugs, using a new tool: the debug print. And you'll learn the habit that stops them piling up in the first place: build a bit, run it, check it.

[w1] Here's the task. An item's price is its cost plus the shop's profit. Sales tax is seventeen percent of the price. The bill is the price plus the tax. And members get ten percent off the bill.

[w2] And here's a program someone wrote for it. Let's run it, with a cost of four hundred, and a profit of one hundred.

[w3] Python starts at the top. The prompts appear, and we type four hundred for the cost, and one hundred for the profit. Then Python works through the calculations, one line at a time, and prints the answer.

[w3b] Total to pay, Rs. five hundred and sixty seven point nine.

[w4] No error message. No red text. The program ran from top to bottom. But is the answer right? Python can't tell you. Every line is valid Python, and Python did exactly what the code says. It just isn't what the task meant.

[w5] This is called a logic error: the program runs, but the logic is wrong. Python can't find these for you. So you need a method.

[h1] Step one: work out the expected answer by hand, for one example, one step at a time. Use the same numbers: cost four hundred, profit one hundred.

[h2] The price is cost plus profit: five hundred.

[h3] Tax is seventeen percent of the price. One percent of five hundred is five, so seventeen percent is eighty five.

[h4] The bill is five hundred plus eighty five: five hundred and eighty five.

[h5] Then ten percent off. Ten percent of five eighty five is fifty eight point five. Five eighty five minus fifty eight point five is five hundred and twenty six point five.

[h6] So the answer should be five twenty six point five, and the program said five sixty seven point nine. Something is wrong. But where? There are four calculations, and any of them could be the culprit.

[d1] Step two: make the program show you its working. For that, we use a new tool: the debug print.

[d2] A debug print is an extra print line that you add for yourself, not for the user. It shows what a variable holds at that moment in the program.

[d3] Start the text with the word DEBUG, in capitals. It stands out in the output, and it makes the line easy to find later, when you delete it.

[d4] Then the variable's name, so you know which value you're looking at. And then its value, joined on with str, the class way.

[d5] Put one after each calculation. Now, when the program runs, it reports every value it works out, in order.

[d6] In our walkthroughs, the Memory panel shows you the boxes. Real IDLE has no Memory panel. Debug prints are how you look inside the boxes in real IDLE.

[d7] And they're temporary. When the bug is fixed, you delete them. The lab's checker compares your output exactly, so a leftover DEBUG line would cost you marks.

[f1] Step three: run it, with the same numbers as the hand working.

[f2] This time, the shell shows the working. Watch it as it runs. We type the same inputs: four hundred, and one hundred. Then, straight after each calculation, its debug print reports the value: the price, then the tax, then the bill, then the total to pay. And last, the normal output line.

[f3] Now compare each DEBUG line with the hand working, starting from the top.

[f4] Price: five hundred. We expected five hundred. A match.

[f5] Tax: sixty eight point zero. We expected eighty five. That's the first mismatch.

[f6] The bill and the total to pay are wrong too. But look why. The bill is worked out from the tax, and the total from the bill. Once one value is wrong, everything worked out from it is wrong too.

[f7] So ignore those for now. The first wrong value is the one that matters. The bug is in the line that worked it out.

[x1] So, look at the tax line. Tax equals cost times tax rate. But the task says seventeen percent of the price, not the cost. Python did exactly what we wrote. We wrote the wrong variable.

[x2] The fix: price times tax rate. And run again, with the same numbers: four hundred, and one hundred.

[x3] Price, five hundred. Tax, eighty five point zero. Bill, five eighty five point zero. All three match now. But the total to pay is five hundred and eighty four point nine. We expected five twenty six point five.

[x4] Fixing one bug can uncover the next one. Now the first mismatch is the total to pay. Look at its line: bill times one, minus zero point one zero.

[x5] Order of operations again. Python multiplies first. Bill times one is just the bill, and then it takes away zero point one. We meant: bill times, one minus zero point one. So it needs brackets.

[x6] Fix it: brackets around one minus zero point one, so the subtraction happens first. Then run again, with the same numbers.

[x7] Every DEBUG line matches the hand working, and the total to pay is five hundred and twenty six point five.

[x8] Last step: delete the debug prints. They were only there for you. Then run once more, with the same numbers.

[x9] Now the shell shows only what the task asks for: the two prompts, and the total to pay, five hundred and twenty six point five. No DEBUG lines left.

[m1] Here's the whole method.

[m2] One: work out the expected answer by hand, for one example.

[m3] Two: add a debug print after each step.

[m4] Three: run it, and find the first value that doesn't match your hand working.

[m5] Four: fix that line, and run again. When everything matches, remove the debug prints.

[b1] Even better than finding bugs is catching them the moment you make them. Your lab sheets say so, in these words.

[b2] Write code bit by bit, and test run after each bit, to catch bugs as and when they occur. Print variables at every stage, to confirm that they contain the values they're supposed to contain.

[b3] Here's what that looks like. Write the inputs, and the price. Add a debug print. Run it. We haven't written the tax or the bill yet, and that's fine. A program doesn't have to be finished to run. Python runs the lines that are there, and stops at the end.

[b4] Price is five hundred. It matches the hand working, so this part is done.

[b5] Now add the next bit: the tax, and its debug print. Run again, with the same inputs. This time there are two DEBUG lines to check: the price, which we already know is right, and the new one, the tax.

[b6] Sixty eight point zero. Wrong. And you know exactly where to look: the line you just added. Fix it now, before you write anything else.

[b6b] Price times tax rate. And run it again, with the same inputs.

[b6c] Eighty five point zero. That matches the hand working, so this bit is done.

[b7] When you only add a line or two at a time, a new bug can only be in those lines. When you write the whole program at once, it could be anywhere.

[y1] Your turn. This program converts dollars to rupees, at two hundred and eighty point two five rupees per dollar. The user typed twenty dollars. Here's the output, with its debug lines.

[y2] Work out the expected values by hand, and find the first DEBUG line that doesn't match. Which line of code has the bug? Pause the video.

[y3] By hand, dollars should be twenty point zero, and that matches. Rupees should be twenty times two eighty point two five: five thousand six hundred and five. But the debug line says three hundred point two five. That's the first mismatch.

[y4] So the bug is on line four, where rupees is worked out. It adds the rate, instead of multiplying by it. Per dollar means multiply. With a star, the output is Rs. five thousand six hundred and five.

[rc1] Let's recap. A logic error means the program runs, but gives the wrong answer. Python can't find it for you, because it did exactly what you wrote.

[rc2] To find it: work out the expected answer by hand, add debug prints after each step, run it, and find the first value that doesn't match.

[rc3] The bug is in the line that made the first wrong value. Fix it, run again, and remove the debug prints before you submit.

[rc4] And build a bit at a time: write a little, run it, check the values, then add the next bit.

[rc5] In the next video, we put it all together, with a routine for tackling any lab task.
