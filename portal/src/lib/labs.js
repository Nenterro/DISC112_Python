// The labs each unit prepares for, with their tasks, as the lab sheets give them
// (course/labs_text). Expected output is copied from the sheets word for word;
// where a sheet gives none, `expected` is left out and the page says so.
//
// Files: `files: 'one'` labs keep every task in one file (switching finished tasks
// off with '''); `files: 'each'` labs want one file per task. The header and task
// headings match video 1.1 and the lab guide videos.
//
// Chapters: each task lists the lab guide chapters that belong to it, matched by
// title from the guide video's chapters.vtt (see chaptersFor below).
import { allVideos } from './course';

export const LABS = [
  {
    key: 'lab8',
    unit: 1,
    title: 'Lab 8',
    subtitle: 'Tasks 1 and 2',
    section: 'Section 1',
    sheet: 'S1_Lab_8_Wk10',
    // Where each task starts in the sheet (components/SheetView.jsx); tasks for later units are folded away.
    sheetParts: [{ from: /^Task 1:/, key: 't1' }, { from: /^Task 2:/, key: 't2' }, { from: /^Task 3:/, hide: true }],
    guide: 'L1a',
    files: 'one',
    labLine: '# Lab 8',
    fileName: (id) => `L8-${id}.py`,
    fileRule: 'One Python file for the whole lab, named after the lab number and your roll number, for example L8-2029-11-001.py. Save it in DISC112 Labs inside Documents.',
    match: /^L-?8(?![0-9])[^/]*\.py$/i,
    setupChapters: /setting up|wrap-up/i,
    rules: [
      'Write proper prompts and messages, and give your variables sensible names. Marks can be lost for either.',
      "Write code the way it was taught in class: build output with + and str(). Any other way of printing (the sheet shows two you haven't learned) gets only 1/3 of the marks.",
      "While you work, switch a finished task off with three single quotes (''') before and after it, then start the next task below. Before you submit, delete all the ''' lines so every task runs.",
    ],
    tasks: [
      {
        key: 't1',
        title: 'Task 1: User Input and Output',
        heading: '# Task 1',
        marks: 8,
        steps: [
          'Use print() to ask the user for their name.',
          'Use input() to get the name and store it in a variable with an appropriate name.',
          'Use print() to ask for their LUMS ID, then input() to store it in a meaningful variable.',
          'Join the two into one message and display it.',
        ],
        expected: [{ label: 'The message, as the sheet gives it', text: 'Your name is X and your ID is Y', note: 'X is the name and Y is the ID the user typed.' }],
        chapters: /\bTask 1\b/,
      },
      {
        key: 't2',
        title: 'Task 2: Data Types and Variables',
        heading: '# Task 2',
        marks: 10,
        steps: [
          'Create three variables for the three numbers, named sensibly, each starting at 0.',
          "Use input() to get each number in turn, with a clear prompt (the sheet's example: 'Enter first number: ').",
          'input() gives back a string: convert each one with int() before adding.',
          "Add the numbers with + and print the total with a message (the sheet's example: 'The sum of the numbers is : ').",
          'At the end, print the three numbers in one message, joined with appropriate spaces.',
        ],
        noExpected: 'The sheet gives example wording (marked "e.g.") but no exact output for this task.',
        chapters: /\bTask 2\b/,
      },
    ],
  },
  {
    key: 's2-lab9',
    unit: 1,
    title: 'S2 Lab 9',
    subtitle: 'Concatenation, Calculator, Invoice',
    section: 'Section 2',
    sheet: 'S2_Lab9_Python_I_Automated_Checking_1',
    sheetParts: [{ from: /^String Concatenation:/, key: 't1' }, { from: /^Simple Calculator:/, key: 't2' }, { from: /^Invoice Generator:/, key: 't3' }],
    guide: 'L1b',
    files: 'each',
    labLine: null,
    fileRule: 'A separate file for each task, named with the task number, the lab number and your roll number, for example T1-L9-2029-11-001.py. Each is uploaded to its own question on LMS.',
    setupChapters: /rules/i,
    rules: [
      'At the very top of each file, comments with your name and ID (and your group partner\'s, if you work with one: ask your TA if unsure).',
      'A comment with the task before its code.',
      "Each prompt is on its own line, and the user types the answer on the next line: end the prompt with \\n (video 1.7).",
      'Match the sample output exactly, spaces included.',
    ],
    tasks: [
      {
        key: 't1',
        title: 'Task 1: String Concatenation',
        heading: '# Task 1: String Concatenation',
        fileName: (id) => `T1-L9-${id}.py`,
        match: /^T1-?L9(?![0-9A-Za-z])[^/]*\.py$/i,
        marks: 4,
        steps: [
          'Take five words from the user and store them in separate variables. The prompt for each is “Enter Word:”, with the word typed on the next line.',
          'Join all five, with appropriate spaces, and store the result in a separate variable.',
          'Print that variable.',
        ],
        expected: [{ label: 'Test data from the sheet', text: 'Suleman, Dawood, School, of, Business\nSalman, bin, Abdulaziz, Al, Saud', note: 'The sheet gives test words but no expected output. The guide reads "appropriate spaces" as one space between each pair of words.' }],
        chapters: /\bTask 1\b/,
      },
      {
        key: 't2',
        title: 'Task 2: Simple Calculator',
        heading: '# Task 2: Simple Calculator',
        fileName: (id) => `T2-L9-${id}.py`,
        match: /^T2-?L9(?![0-9A-Za-z])[^/]*\.py$/i,
        marks: 14,
        steps: [
          'Take two numbers, with the prompts “First Number:” and “Second Number:”, each answer on the next line.',
          'Store the sum, the difference (second from first), the product, the first to the power of the second (**), and the first divided by the second, each in a meaningful variable.',
          'Use // and % to store the quotient and the remainder separately.',
          'Print every answer exactly as in the sample.',
        ],
        expected: [
          { label: 'Sample input', text: 'First Number: \n9\nSecond Number: \n4' },
          { label: 'Sample output', text: 'The sum of 9 and 4 is 13\nThe difference of 9 and 4 is 5\nThe product of 9 and 4 is 36\n9 raised to the power of 4 is 6561\n9 divided by 4 is 2.25\nWhere quotient is 2 with a remainder of 1', note: 'The sheet says: make sure your output matches the template exactly (watch out for spaces)!' },
        ],
        chapters: /\bTask 2\b/,
      },
      {
        key: 't3',
        title: 'Task 3: Invoice Generator',
        heading: '# Task 3: Invoice Generator',
        fileName: (id) => `T3-L9-${id}.py`,
        match: /^T3-?L9(?![0-9A-Za-z])[^/]*\.py$/i,
        marks: 12,
        steps: [
          'Define a variable for the sales tax rate, set to 8%.',
          'Ask for the item cost (“Item Cost:”) and the profit margin (“Profit Margin:”), each answer on the next line.',
          'Item price = cost + profit. Sales tax = price × tax rate. Bill = price + sales tax.',
          'Display the amounts with labels exactly as in the sample.',
        ],
        expected: [
          { label: 'Sample input', text: 'Item Cost: \n80\nProfit Margin:\n20' },
          { label: 'Sample output', text: 'Item Cost = Rs. 80\nProfit Margin = Rs. 20\nItem Price = Rs. 100\n8% Sales Tax = Rs. 8\nTotal Invoice = Rs. 108', note: 'The sheet says: make sure you follow the template exactly (watch out for spaces)!' },
        ],
        ambiguity: 'With a tax rate of 8% (0.08), Python prints the tax and total as 8.0 and 108.0, but the sheet shows 8 and 108. The guide shows each option and what it changes. The sheet doesn\'t say which it wants: ask your TA or instructor which output they expect.',
        chapters: /\bTask 3\b/,
      },
    ],
  },
  {
    key: 's2-lab9a',
    unit: 1,
    title: 'S2 Lab 9A',
    subtitle: 'Age, Currency, Weekdays, Profit Margin',
    section: 'Section 2',
    sheet: 'S2_Lab9A_Python_II_1',
    sheetParts: [
      { from: /^Assignment 1\b/, hide: true }, { from: /^Assignment 2\b/, key: 'a2' }, { from: /^Assignment 3\b/, hide: true },
      { from: /^Assignment 4\b/, key: 'a4' }, { from: /^Assignment 5\b/, key: 'a5' }, { from: /^Profit Margin Analyzer/, key: 'profit' },
      { from: /^Assignment 6\b/, hide: true },
    ],
    guide: 'L1c',
    files: 'one',
    labLine: '# Lab 9A',
    fileName: (id) => `L9A-${id}.py`,
    fileRule: 'One file for everything, named after the lab and your roll number. The sheet\'s example says L10-2027-11-001, but this sheet is Lab 9A: use the name your instructor asks for. The guide uses L9A-2029-11-001.py.',
    match: /^L-?9A[^/]*\.py$/i,
    setupChapters: /what's in this lab/i,
    unitNote: 'Unit 1 covers four of the six problems. Assignment 1 is in Unit 2 and Assignment 3 in Unit 4.',
    rules: [
      'At the very top of the file, comments with your name and ID (and your group partner\'s, if you have one).',
      'A heading comment (#) before each problem.',
      "When a problem is finished, put three single quotes (''') before and after it so it doesn't run while you work on the next one. Before you submit, delete all the ''' lines so every problem runs.",
    ],
    tasks: [
      {
        key: 'a2',
        title: 'Assignment 2: Age Is Just A Number',
        heading: '# Assignment 2: Age Is Just A Number',
        steps: [
          'Ask for the user\'s birth year and any year in the future.',
          'Work out their age today and their age in that future year, assuming the birthday has already passed in both years.',
          'Work out the year they became a toddler, child, teen, adult, middle aged and a senior citizen.',
        ],
        expected: [
          { label: 'Example from the sheet', text: 'You are 23 years old now. You will be 75 years old in 2083' },
          { label: 'Stages message from the sheet', text: 'You became a toddler in 20xx, child in 20xx, started teens in 20xx, turned adult in 20xx, will enter middle age in 20xx and a respected senior citizen in 20xx.' },
        ],
        ambiguity: 'The age bands overlap (5 is in both toddler and child; 35 in both adult and middle age). The guide uses the first age of each band: 1, 5, 13, 20, 35 and 50. That is a choice: if your instructor reads the bands differently, ask them.',
        chapters: /^A2\b/,
      },
      {
        key: 'a4',
        title: 'Assignment 4: Currency Converter',
        heading: '# Assignment 4: Currency Converter',
        steps: [
          'The USD to PKR rate is 277.19: store it in a variable in your code.',
          'Ask for an amount in dollars ($).',
          'Show the amount in rupees (Rs.), rounded off to the nearest rupee.',
        ],
        noExpected: 'The sheet gives no exact output for this problem.',
        chapters: /^A4\b/,
      },
      {
        key: 'a5',
        title: 'Assignment 5: Weekdays',
        heading: '# Assignment 5: Weekdays',
        steps: [
          'Ask what day of the week it is today: 1 means Monday, 2 means Tuesday, 5 means Friday, and so on.',
          'Ask for any number of days, for example 54.',
          'Work out which day of the week it will be after that many days.',
        ],
        expected: [{ label: 'Output from the sheet', text: 'It will be xth day of the week after 54 days from today' }],
        chapters: /^A5\b/,
      },
      {
        key: 'profit',
        title: 'Profit Margin Analyzer',
        heading: '# Profit Margin Analyzer',
        steps: [
          'Ask for the selling price, then the cost price.',
          'Profit = selling price − cost price.',
          'Profit margin = profit as a percentage of the selling price.',
          'Display the selling price, cost price, profit and profit margin percentage with appropriate labels.',
        ],
        noExpected: 'The sheet gives no exact output for this problem.',
        chapters: /^Profit margin/i,
      },
    ],
  },
];

export const findLab = (key) => LABS.find((l) => l.key === key);
export const labsForUnit = (n) => LABS.filter((l) => l.unit === Number(n));
export const guideOf = (lab) => allVideos.find((v) => v.id === lab.guide);

// Guide chapters for a task (or the lab's set-up chapters), with their start times.
export function chaptersFor(lab, pattern) {
  const v = guideOf(lab);
  if (!v?.available || !pattern) return [];
  return (v.chapters || []).filter((c) => pattern.test(c.title)).map((c) => ({ ...c, slug: v.slug }));
}

// ---- files ---------------------------------------------------------------------------
const safe = (s) => String(s || '').trim().replace(/[\\/:*?"<>|]+/g, '').replace(/\s+/g, '-');

export function header({ name, id }, labLine) {
  const lines = [`# Name: ${name || ''}`.trimEnd(), `# ID: ${id || ''}`.trimEnd()];
  if (labLine) lines.push(labLine);
  return lines.join('\n') + '\n';
}

/**
 * The file the site offers to create.
 *   lab + task (each-file lab), or lab alone (one-file lab, every task heading),
 *   or nothing for a blank file with only the name/ID header.
 * Returns { name, text }.
 */
export function templateFor(student, lab = null, task = null) {
  const id = safe(student.id) || 'roll-number';
  if (!lab) return { name: '', text: header(student) + '\n' };
  if (lab.files === 'each') {
    const t = task || lab.tasks[0];
    return { name: t.fileName(id), text: header(student, lab.labLine) + '\n' + t.heading + '\n\n' };
  }
  const tasks = lab.tasks.map((t) => `${t.heading}\n\n\n`).join('');
  return { name: lab.fileName(id), text: header(student, lab.labLine) + '\n' + tasks.replace(/\n+$/, '\n\n') };
}

// Every choice in the "Create file" list: one per one-file lab, one per task of an
// each-file lab. value is "<labKey>" or "<labKey>/<taskKey>".
export function fileChoices(unit = null) {
  const out = [];
  for (const lab of LABS) {
    if (unit != null && lab.unit !== unit) continue;
    if (lab.files === 'one') out.push({ value: lab.key, lab, task: null, label: `${lab.title}: one file for ${lab.tasks.map((t) => t.title.split(':')[0]).join(', ')}` });
    else for (const t of lab.tasks) out.push({ value: `${lab.key}/${t.key}`, lab, task: t, label: `${lab.title}: ${t.title}` });
  }
  return out;
}

// Which file in the folder belongs to this task: the one the student picked (or
// created here), else the newest file whose name fits the sheet's naming rule.
export function fileForTask(lab, task, files, chosen) {
  if (!files) return null;
  const key = lab.files === 'one' ? lab.key : `${lab.key}/${task.key}`;
  const picked = chosen?.[key];
  if (picked) {
    const f = files.find((x) => x.path === picked);
    if (f) return { file: f, how: 'picked', key };
  }
  const re = lab.files === 'one' ? lab.match : task.match;
  const hits = files.filter((f) => re.test(f.name)).sort((a, b) => b.lastModified - a.lastModified);
  return hits[0] ? { file: hits[0], how: 'name', key } : { file: null, how: null, key };
}

// The line (from 0) where a task's heading starts in a one-file lab, to scroll to it.
export function headingLine(text, task) {
  if (!text) return -1;
  const lines = text.replace(/\r\n?/g, '\n').split('\n');
  const want = task.heading.toLowerCase().replace(/\s+/g, '');
  const short = task.heading.split(':')[0].toLowerCase().replace(/\s+/g, '');
  let i = lines.findIndex((l) => l.toLowerCase().replace(/\s+/g, '').startsWith(want));
  if (i < 0) i = lines.findIndex((l) => { const x = l.toLowerCase().replace(/\s+/g, ''); return x === short || x.startsWith(short + ':'); });
  return i;
}

