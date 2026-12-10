// A lab sheet shown the way Word shows it: the real .docx (public/sheets/<key>.docx,
// copied by scripts/copy-sheets.py) drawn on white pages by docx-preview.
// The library is loaded only on pages that show a sheet.
import { useEffect, useRef, useState } from 'react';
import Icon from './Icon';
import './SheetView.css';

export default function SheetView({ src, title }) {
  const host = useRef(null);
  const [state, setState] = useState('loading'); // loading | ready | failed

  // Word pages are a fixed width: shrink them to fit a narrow column instead of scrolling sideways.
  const fit = () => {
    const el = host.current;
    const page = el?.querySelector('section.docx');
    if (!el || !page) return;
    el.style.zoom = '';
    const need = page.offsetWidth + 32;
    const avail = el.parentElement.clientWidth;
    el.style.zoom = need > avail ? String(avail / need) : "";
  };
  useEffect(() => {
    const ro = new ResizeObserver(() => fit());
    if (host.current) ro.observe(host.current.parentElement);
    return () => ro.disconnect();
  }, []);

  useEffect(() => {
    let cancelled = false;
    setState('loading');
    (async () => {
      try {
        const [{ renderAsync }, res] = await Promise.all([import('docx-preview'), fetch(src)]);
        if (!res.ok) throw new Error(`HTTP ${res.status}`);
        const blob = await res.blob();
        if (cancelled || !host.current) return;
        host.current.innerHTML = '';
        await renderAsync(blob, host.current, undefined, {
          className: 'docx',
          inWrapper: true,
          ignoreWidth: false,
          ignoreHeight: true,      // one long page per section: easier to read on screen
          breakPages: true,
          renderHeaders: true,
          renderFooters: false,
          experimental: true,
          useBase64URL: true,
        });
        if (!cancelled) { setState('ready'); fit(); }
      } catch {
        if (!cancelled) setState('failed');
      }
    })();
    return () => { cancelled = true; };
  }, [src]);

  return (
    <div className="sheet">
      <div className="sheet-bar">
        <span><Icon name="file" size={15} /> {title}</span>
        <a className="btn btn--small" href={src} download><Icon name="download" size={13} /> Download the .docx</a>
      </div>
      {state === 'loading' && <div className="sheet-msg">Opening the lab sheet…</div>}
      {state === 'failed' && <div className="sheet-msg">The lab sheet couldn't be shown here. Use Download above to open it in Word.</div>}
      <div className="sheet-doc" ref={host} hidden={state !== 'ready'} />
    </div>
  );
}
