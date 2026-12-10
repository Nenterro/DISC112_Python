// Code drawn the way IDLE 3.12 draws it, with IDLE's default ("IDLE Classic") colours,
// the same ones the videos use (course/engine/idle.py):
//   <IdleWindow kind="editor" filename="shop.py" code="print('Hi')" />
//   <IdleWindow kind="shell" lines={[{ type: 'in', text: "print('Hi')" }, { type: 'out', text: 'Hi' }]} />
// Editors get a title bar, the editor menu and line numbers; the shell gets its own menu,
// the >>> prompts in the left margin, blue output and red errors.
import { highlightPython } from '../lib/highlight';
import './IdleWindow.css';

const EDITOR_MENU = ['File', 'Edit', 'Format', 'Run', 'Options', 'Window', 'Help'];
const SHELL_MENU = ['File', 'Edit', 'Shell', 'Debug', 'Options', 'Window', 'Help'];
export const IDLE_VERSION = '3.12.7';

// highlight.js classes → IDLE's colours. IDLE leaves numbers and operators black.
const IDLE_CLASS = { 'tk-kw': 'idle-kw', 'tk-bi': 'idle-bi', 'tk-str': 'idle-str', 'tk-str3': 'idle-str', 'tk-com': 'idle-com', 'tk-def': 'idle-def' };

// idlelib.pyshell.restart_line, for a shell 80 characters wide.
export function restartLine(path, width = 80) {
  const tag = `= RESTART: ${path} =`;
  if (width < tag.length) return tag.slice(0, -2);
  const div = Math.floor((width - tag.length) / 2), mod = (width - tag.length) % 2;
  return '='.repeat(div + mod) + tag + '='.repeat(div);
}

/** A program's run as shell lines: output, typed answers and errors share lines as in IDLE. */
export function transcriptLines(transcript = []) {
  const lines = [[]];
  for (const { type, text } of transcript) {
    if (type === 'note') { if (lines.at(-1).length) lines.push([]); lines.push({ note: text }); lines.push([]); continue; }
    String(text).split('\n').forEach((part, i) => {
      if (i > 0) lines.push([]);
      if (part) lines.at(-1).push({ type, text: part });
    });
  }
  if (Array.isArray(lines.at(-1)) && !lines.at(-1).length) lines.pop();
  return lines.map((l) => (Array.isArray(l) ? { type: 'run', segments: l } : { type: 'note', text: l.note }));
}

export function IdleCode({ text }) {
  return highlightPython(String(text ?? '')).map((line, i) => (
    <div key={i} className="idle-line">
      {line.length ? line.map(([cls, t], j) => <span key={j} className={IDLE_CLASS[cls] || undefined}>{t}</span>) : '\u200b'}
    </div>
  ));
}

function TitleBar({ title, menu }) {
  return (
    <>
      <div className="idle-title">
        <span className="idle-title-text">{title}</span>
        <span className="idle-title-btns" aria-hidden="true">—&nbsp;&nbsp;☐&nbsp;&nbsp;✕</span>
      </div>
      {menu && <div className="idle-menu" aria-hidden="true">{menu.map((m) => <span key={m}>{m}</span>)}</div>}
    </>
  );
}

export default function IdleWindow({ kind = 'editor', filename = 'program.py', code = '', lines = [], lineCount, children, className = '' }) {
  if (kind === 'shell') {
    return (
      <div className={`idle idle--shell ${className}`} role="figure" aria-label="IDLE shell">
        <TitleBar title={`IDLE Shell ${IDLE_VERSION}`} menu={SHELL_MENU} />
        <div className="idle-body">
          {lines.map((l, i) => (
            <div key={i} className="idle-shell-row">
              <span className="idle-prompt">{l.type === 'in' ? '>>>' : ''}</span>
              <div className={`idle-shell-text idle-shell-${l.type}`}>
                {l.segments ? <div className="idle-line">{l.segments.length ? l.segments.map((g, j) => <span key={j} className={`idle-shell-${g.type}`}>{g.text}</span>) : '\u200b'}</div>
                  : l.type === 'in' ? <IdleCode text={l.text} /> : l.type === 'restart'
                  ? <div className="idle-line">{restartLine(`C:/DISC112 Labs/${filename}`)}</div>
                  : String(l.text).split('\n').map((t, j) => <div key={j} className="idle-line">{t || '\u200b'}</div>)}
              </div>
            </div>
          ))}
          {children}
        </div>
      </div>
    );
  }
  const n = lineCount || String(code).split('\n').length;
  return (
    <div className={`idle idle--editor ${className}`} role="figure" aria-label={`IDLE editor: ${filename}`}>
      <TitleBar title={`${filename} - C:/DISC112 Labs/${filename} (${IDLE_VERSION})`} menu={EDITOR_MENU} />
      <div className="idle-body idle-body--editor">
        <div className="idle-gutter" aria-hidden="true">{Array.from({ length: n }, (_, i) => <div key={i}>{i + 1}</div>)}</div>
        <div className="idle-text">{children || <IdleCode text={code} />}</div>
      </div>
    </div>
  );
}

/** An IDLE editor the student types in. Tab puts in four spaces, as IDLE does. */
export function IdleEditorInput({ filename = 'answer.py', value, onChange, readOnly, placeholder, rows = 2, inputRef, onKeyDown, label = 'Your code' }) {
  const n = Math.max(rows, String(value).split('\n').length);
  const keyDown = (e) => {
    if (e.key === 'Tab' && !e.shiftKey && !readOnly) {
      e.preventDefault();
      const el = e.target, a = el.selectionStart, b = el.selectionEnd;
      onChange(value.slice(0, a) + '    ' + value.slice(b));
      requestAnimationFrame(() => { el.selectionStart = el.selectionEnd = a + 4; });
      return;
    }
    onKeyDown?.(e);
  };
  return (
    <IdleWindow kind="editor" filename={filename} lineCount={n}>
      <div className="idle-edit">
        <pre aria-hidden="true"><IdleCode text={value} />{Array.from({ length: Math.max(0, n - String(value).split('\n').length) }, (_, i) => <div key={i} className="idle-line">{'\u200b'}</div>)}</pre>
        <textarea
          ref={inputRef}
          value={value}
          onChange={(e) => onChange(e.target.value)}
          onKeyDown={keyDown}
          readOnly={readOnly}
          spellCheck={false}
          autoCapitalize="off"
          autoComplete="off"
          autoCorrect="off"
          placeholder={placeholder}
          aria-label={label}
          wrap="off"
        />
      </div>
    </IdleWindow>
  );
}
