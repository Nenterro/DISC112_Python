// A lab sheet shown the way Word shows it: the real .docx (public/sheets/<key>.docx,
// copied by scripts/copy-sheets.py) drawn on white pages by docx-preview, then cut into
// blocks: the sheet's opening instructions, then one block per task on this page. Tasks the
// page doesn't cover are folded away (kept in the flow, so the sheet's own numbering stays
// right). Under each block the page puts its own content (the guide's timestamps):
//   <SheetView src title parts={[{ from: /^Task 1:/, key: 't1' }, { from: /^Task 3:/, hide: true }]}
//              after={(key) => <…/>} />
// The part before the first `from` is "intro". A part runs until the next part starts.
import { useEffect, useRef, useState } from 'react';
import { createPortal } from 'react-dom';
import Icon from './Icon';
import './SheetView.css';

export default function SheetView({ src, title, parts = [], after }) {
  const host = useRef(null);
  const styles = useRef(null);
  const [state, setState] = useState('loading'); // loading | ready | failed
  const [gaps, setGaps] = useState([]);          // [{ key, el }] where each block's extra content goes

  // Word pages are a fixed width: shrink them to fit a narrow column instead of scrolling sideways.
  const fit = () => {
    const el = host.current;
    const page = el?.querySelector('section.docx');
    if (!el || !page) return;
    el.style.zoom = '';
    const need = page.offsetWidth + 32;
    const avail = el.parentElement.clientWidth;
    el.style.zoom = need > avail ? String(avail / need) : '';
  };
  useEffect(() => {
    // Only the width matters; zooming changes the height, which would re-fire the observer.
    let width = -1, frame = 0;
    const ro = new ResizeObserver(([entry]) => {
      const w = Math.round(entry.contentRect.width);
      if (w === width) return;
      width = w;
      cancelAnimationFrame(frame);
      frame = requestAnimationFrame(fit);
    });
    if (host.current) ro.observe(host.current.parentElement);
    return () => { ro.disconnect(); cancelAnimationFrame(frame); };
  }, []);

  useEffect(() => {
    let cancelled = false;
    setState('loading');
    setGaps([]);
    (async () => {
      try {
        const [{ renderAsync }, res] = await Promise.all([import('docx-preview'), fetch(src)]);
        if (!res.ok) throw new Error(`HTTP ${res.status}`);
        const blob = await res.blob();
        if (cancelled || !host.current) return;
        host.current.innerHTML = '';
        styles.current.innerHTML = '';
        await renderAsync(blob, host.current, styles.current, {
          className: 'docx',
          inWrapper: true,
          ignoreWidth: false,
          ignoreHeight: true,
          breakPages: true,
          renderHeaders: true,
          renderFooters: false,
          experimental: true,
          useBase64URL: true,
        });
        if (cancelled) return;
        setGaps(cut(host.current, parts));
        setState('ready');
        fit();
      } catch {
        if (!cancelled) setState('failed');
      }
    })();
    return () => { cancelled = true; };
    // parts are fixed per lab: re-cut only when the sheet changes
    // eslint-disable-next-line react-hooks/exhaustive-deps
  }, [src]);

  return (
    <div className="sheet">
      <div className="sheet-bar">
        <span><Icon name="file" size={15} /> {title}</span>
        <a className="btn btn--small" href={src} download><Icon name="download" size={13} /> Download the .docx</a>
      </div>
      {state === 'loading' && <div className="sheet-msg">Opening the lab sheet…</div>}
      {state === 'failed' && <div className="sheet-msg">The lab sheet couldn't be shown here. Use Download above to open it in Word.</div>}
      <div ref={styles} hidden />
      <div className="sheet-doc" ref={host} hidden={state !== 'ready'} />
      {after && gaps.map((g) => createPortal(after(g.key), g.el, g.key))}
    </div>
  );
}

/** Split the rendered sheet into blocks; returns the places to put each block's extra content. */
function cut(root, parts) {
  const sections = [...root.querySelectorAll('section.docx')];
  const nodes = [];
  for (const sec of sections) {
    const art = sec.querySelector(':scope > article') || sec;
    for (const n of art.children) nodes.push({ n, sec });
  }
  // Which part each node belongs to.
  let p = -1; // -1: intro
  const owner = nodes.map(({ n }) => {
    const text = n.textContent.replace(/\s+/g, ' ').trim();
    const next = parts.findIndex((x, i) => i > p && x.from.test(text));
    if (next >= 0) p = next;
    return p;
  });
  const keyOf = (i) => (i < 0 ? 'intro' : parts[i].key);
  const hidden = (i) => i >= 0 && !!parts[i].hide;
  const blank = (n) => !n.textContent.trim() && !n.querySelector('img,table,svg');

  owner.forEach((o, i) => { if (hidden(o)) nodes[i].n.classList.add('sheet-folded'); });

  // After the last node of each shown part: a gap that splits the page into blocks.
  const gaps = [];
  const lastOf = new Map();
  owner.forEach((o, i) => { if (!hidden(o)) lastOf.set(o, i); });
  for (const [o, i] of lastOf) {
    let j = i; // skip empty paragraphs at the end of a block, and fold them
    while (j > 0 && owner[j - 1] === o && blank(nodes[j].n)) { nodes[j].n.classList.add('sheet-folded'); j--; }
    const { n, sec } = nodes[j];
    const el = document.createElement('div');
    el.className = 'sheet-gap';
    el.dataset.part = keyOf(o); // 'intro' or the part's key (the site tour points at a task's block)
    const cs = getComputedStyle(sec);
    el.style.marginLeft = `-${cs.paddingLeft}`;
    el.style.marginRight = `-${cs.paddingRight}`;
    n.after(el);
    gaps.push({ key: keyOf(o), el });
  }
  // A gap with nothing shown after it on its page ends that page: no white strip below.
  for (const { el } of gaps) {
    let x = el.nextElementSibling, rest = false;
    for (; x; x = x.nextElementSibling) if (!x.classList.contains('sheet-folded') && !blank(x)) { rest = true; break; }
    if (!rest) {
      const sec = el.closest('section.docx');
      sec.style.paddingBottom = '0';
      sec.style.minHeight = '0';
      el.style.marginBottom = '0';
      for (let y = el.nextElementSibling; y; y = y.nextElementSibling) y.classList.add('sheet-folded');
    }
  }
  // A page left with nothing showing goes away completely.
  for (const sec of sections) {
    const mine = nodes.filter((x) => x.sec === sec);
    if (mine.length && mine.every((x) => x.n.classList.contains('sheet-folded') || blank(x.n))) sec.classList.add('sheet-folded-page');
  }
  return gaps;
}
