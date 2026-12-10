// A small, safe Markdown renderer for the tutor's replies (React elements only, never
// raw HTML). Handles what the tutor is told to use: paragraphs, **bold**, *italic*,
// `code`, links, lists, quotes, headings, and fenced code blocks. Python blocks are
// highlighted with lib/highlight.js. A fence still open while a reply streams in is
// shown as code up to the end.
import { Link } from 'react-router-dom';
import { highlightPython } from './highlight';

const INLINE = /(\*\*[^*\n]+\*\*|`[^`\n]+`|\[[^\]\n]+\]\([^)\s]+\)|(?<![\w*])\*[^*\n]+\*(?![\w*])|(?<!\w)_[^_\n]+_(?!\w))/g;

function inline(text, key = '') {
  return text.split(INLINE).map((p, i) => {
    const k = `${key}-${i}`;
    if (!p) return null;
    if (p.startsWith('**') && p.endsWith('**') && p.length > 4) return <strong key={k}>{p.slice(2, -2)}</strong>;
    if (p.startsWith('`') && p.endsWith('`') && p.length > 2) return <code key={k}>{p.slice(1, -1)}</code>;
    const link = p.match(/^\[([^\]]+)\]\(([^)\s]+)\)$/);
    if (link) {
      const [, label, href] = link;
      if (href.startsWith('/')) return <Link key={k} to={href} className="text-link">{label}</Link>;
      if (/^https?:\/\//.test(href)) return <a key={k} href={href} target="_blank" rel="noopener noreferrer" className="text-link">{label}</a>;
      return label;
    }
    if ((p.startsWith('*') && p.endsWith('*')) || (p.startsWith('_') && p.endsWith('_'))) return <em key={k}>{p.slice(1, -1)}</em>;
    return p;
  });
}

export function CodeBlock({ code, lang }) {
  const python = !lang || /^(python|py|python3)$/i.test(lang);
  const lines = python ? highlightPython(code) : code.split('\n').map((l) => (l ? [[null, l]] : []));
  return (
    <pre className={`md-code ${python ? '' : 'md-code--text'}`} data-lang={python ? 'python' : lang}>
      {lines.map((toks, i) => (
        <div key={i} className="md-ln">
          {toks.length ? toks.map(([c, v], j) => (c ? <span key={j} className={c}>{v}</span> : v)) : ' '}
        </div>
      ))}
    </pre>
  );
}

function blocks(text, key) {
  const out = [];
  const paras = text.split(/\n{2,}/);
  paras.forEach((para, pi) => {
    const lines = para.split('\n').filter((l, i, a) => l.trim() || (i > 0 && i < a.length - 1));
    if (!lines.length) return;
    const k = `${key}-${pi}`;
    if (lines.every((l) => /^\s*[-*•]\s+/.test(l))) {
      out.push(<ul key={k}>{lines.map((l, i) => <li key={i}>{inline(l.replace(/^\s*[-*•]\s+/, ''), `${k}-${i}`)}</li>)}</ul>);
    } else if (lines.every((l) => /^\s*\d+[.)]\s+/.test(l))) {
      const start = Number(lines[0].match(/\d+/)[0]);
      out.push(<ol key={k} start={start}>{lines.map((l, i) => <li key={i}>{inline(l.replace(/^\s*\d+[.)]\s+/, ''), `${k}-${i}`)}</li>)}</ol>);
    } else if (lines.every((l) => /^\s*>/.test(l))) {
      out.push(<blockquote key={k}>{inline(lines.map((l) => l.replace(/^\s*>\s?/, '')).join(' '), k)}</blockquote>);
    } else if (lines.length === 1 && /^#{1,4}\s/.test(lines[0])) {
      out.push(<p key={k} className="md-h">{inline(lines[0].replace(/^#{1,4}\s+/, ''), k)}</p>);
    } else {
      out.push(<p key={k}>{lines.map((l, i) => <span key={i}>{i > 0 && <br />}{inline(l, `${k}-${i}`)}</span>)}</p>);
    }
  });
  return out;
}

export default function Markdown({ text }) {
  if (!text) return null;
  const parts = [];
  const fence = /^```([\w+-]*)[^\n]*\n([\s\S]*?)(?:^```[ \t]*$|(?![\s\S]))/gm;
  let last = 0, m, i = 0;
  while ((m = fence.exec(text))) {
    if (m.index > last) parts.push(...blocks(text.slice(last, m.index), `b${i}`));
    parts.push(<CodeBlock key={`c${i}`} lang={m[1]} code={m[2].replace(/\n$/, '')} />);
    last = fence.lastIndex;
    i++;
    if (m[0].length === 0) break;
  }
  if (last < text.length) parts.push(...blocks(text.slice(last), `b${i}`));
  return <div className="md">{parts}</div>;
}
