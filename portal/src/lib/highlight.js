// A small Python highlighter: enough for lab files, no dependencies.
// Returns an array of lines, each an array of [className|null, text] tokens.

const KEYWORDS = new Set(('False None True and as assert async await break class continue def del elif else except ' +
  'finally for from global if import in is lambda nonlocal not or pass raise return try while with yield').split(' '));
const BUILTINS = new Set(('print input int float str bool len range type round abs min max sum sorted list dict set tuple ' +
  'enumerate zip open isinstance').split(' '));

const TOKEN = new RegExp([
  /(?<str3>[rRbBfFuU]{0,2}(?:'''[\s\S]*?(?:'''|$(?![\s\S]))|"""[\s\S]*?(?:"""|$(?![\s\S]))))/.source,
  /(?<comment>#[^\n]*)/.source,
  /(?<str>[rRbBfFuU]{0,2}(?:'(?:\\.|[^'\\\n])*'?|"(?:\\.|[^"\\\n])*"?))/.source,
  /(?<num>\b\d+(?:\.\d+)?\b)/.source,
  /(?<word>[A-Za-z_]\w*)/.source,
  /(?<op>[-+*/%=<>!]=?|\*\*|\/\/)/.source,
].join('|'), 'g');

export function highlightPython(text) {
  const tokens = [];
  let last = 0, prevWord = '';
  for (const m of text.matchAll(TOKEN)) {
    if (m.index > last) tokens.push([null, text.slice(last, m.index)]);
    const g = m.groups;
    let cls = null;
    if (g.str3) cls = 'tk-str3';
    else if (g.comment) cls = 'tk-com';
    else if (g.str) cls = 'tk-str';
    else if (g.num) cls = 'tk-num';
    else if (g.word) {
      cls = KEYWORDS.has(g.word) ? 'tk-kw' : prevWord === 'def' ? 'tk-def' : BUILTINS.has(g.word) ? 'tk-bi' : null;
      prevWord = g.word;
    } else if (g.op) cls = 'tk-op';
    tokens.push([cls, m[0]]);
    last = m.index + m[0].length;
  }
  if (last < text.length) tokens.push([null, text.slice(last)]);

  // split tokens across lines (triple-quoted strings span several)
  const lines = [[]];
  for (const [cls, v] of tokens) {
    const parts = v.split('\n');
    parts.forEach((part, i) => {
      if (i > 0) lines.push([]);
      if (part) lines[lines.length - 1].push([cls, part]);
    });
  }
  return lines;
}
