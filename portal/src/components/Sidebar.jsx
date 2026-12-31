import { useEffect, useMemo, useRef, useState } from 'react';
import { Link, NavLink, useLocation, useNavigate } from 'react-router-dom';
import { allVideos, course, findVideo, SECTIONS, units } from '../lib/course';
import { useOnboarding, useProgress } from '../lib/progress';
import { findLab, labsForUnit } from '../lib/labs';
import { START_STEPS } from '../lib/onboarding';
import Icon from './Icon';
import { startTour } from '../lib/tour';
import './Sidebar.css';

// Which unit the current page belongs to (to open it in the tree).
function unitOfPath(pathname) {
  const u = pathname.match(/^\/unit\/(\d+)/);
  if (u) return Number(u[1]);
  const l = pathname.match(/^\/lab\/([^/]+)/);
  if (l) return findLab(l[1])?.unit ?? null;
  const w = pathname.match(/^\/watch\/([^/]+)/);
  if (w) return findVideo(w[1])?.unit ?? null;
  return null;
}

export default function Sidebar({ onNavigate, onCollapse }) {
  const { pathname } = useLocation();
  const navigate = useNavigate();
  const progress = useProgress();
  const onboarding = useOnboarding();
  const setupDone = START_STEPS.filter((s) => onboarding.steps?.[s.key]).length;
  const current = unitOfPath(pathname);
  const [open, setOpen] = useState(() => new Set(current ? [current] : [1]));
  const [query, setQuery] = useState('');
  const searchRef = useRef(null);
  const navRef = useRef(null);

  // Open the unit of the page we're on, and bring its row into view.
  useEffect(() => {
    if (current) setOpen((s) => (s.has(current) ? s : new Set(s).add(current)));
    const id = requestAnimationFrame(() => navRef.current?.querySelector('.sb-video.active')?.scrollIntoView({ block: 'nearest' }));
    return () => cancelAnimationFrame(id);
  }, [pathname, current]);

  // "/" jumps to the search box from anywhere.
  useEffect(() => {
    const onKey = (e) => {
      if (e.key !== '/' || e.ctrlKey || e.metaKey || e.target.closest('input, textarea, [contenteditable]')) return;
      e.preventDefault();
      searchRef.current?.focus();
    };
    window.addEventListener('keydown', onKey);
    return () => window.removeEventListener('keydown', onKey);
  }, []);

  const results = useMemo(() => {
    const q = query.trim().toLowerCase();
    if (!q) return null;
    return allVideos.filter((v) => v.kind !== 'lab' && `${v.id} ${v.title}`.toLowerCase().includes(q)).slice(0, 30);
  }, [query]);

  const toggle = (n) => setOpen((s) => { const x = new Set(s); x.has(n) ? x.delete(n) : x.add(n); return x; });
  const go = () => { setQuery(''); onNavigate?.(); };

  const videoLink = (v, showUnit = false) => {
    const p = progress[v.slug];
    const inner = (
      <>
        <span className="sb-id">{v.id}</span>
        <span className="sb-title">{v.title}{showUnit && <span className="sb-unit-tag"> · Unit {v.unit}</span>}</span>
        {v.available
          ? p?.watched ? <span className="sb-done"><Icon name="check" size={12} /></span>
            : p?.position > 5 ? <span className="sb-partial" style={{ '--p': `${Math.min(100, (p.position / p.duration) * 100)}%` }} /> : null
          : <span className="sb-soon">soon</span>}
      </>
    );
    return v.available
      ? <NavLink key={v.slug} to={`/watch/${v.slug}`} className="sb-video" onClick={go}>{inner}</NavLink>
      : <span key={v.slug} className="sb-video sb-video--soon" aria-disabled="true">{inner}</span>;
  };

  return (
    <nav className="sidebar" aria-label="Course">
      <div className="sb-top">
        <Link to="/" className="brand" onClick={go}>
          <span className="brand-mark">
            <svg viewBox="0 0 24 24" width="16" height="16" fill="none" stroke="currentColor" strokeWidth="2.6" strokeLinecap="round" strokeLinejoin="round"><path d="M6 8l5 4-5 4M13 17h5" /></svg>
          </span>
          <span>{course.title}</span>
        </Link>
        <button className="sb-icon-btn" onClick={onCollapse} aria-label="Hide sidebar" title="Hide sidebar">
          <Icon name="sidebar" size={18} />
        </button>
      </div>

      <label className="sb-search">
        <Icon name="search" size={15} />
        <input
          ref={searchRef}
          value={query}
          onChange={(e) => setQuery(e.target.value)}
          onKeyDown={(e) => {
            if (e.key === 'Escape') { setQuery(''); e.currentTarget.blur(); }
            if (e.key === 'Enter') {
              const first = results?.find((v) => v.available);
              if (first) { navigate(`/watch/${first.slug}`); go(); e.currentTarget.blur(); }
            }
          }}
          placeholder="Jump to a video"
          aria-label="Jump to a video"
        />
        {!query && <kbd>/</kbd>}
      </label>

      <div className="sb-scroll" ref={navRef}>
        {results ? (
          <div className="sb-results">
            {results.length ? results.map((v) => videoLink(v, true)) : <p className="sb-empty">No videos match “{query}”.</p>}
          </div>
        ) : (
          <>
            <div className="sb-main">
              <NavLink to="/start" className="sb-link" onClick={go}>
                <Icon name="flag" size={17} /> Start here
                <span className={`sb-link-count ${setupDone === START_STEPS.length ? 'ok' : ''}`}>{setupDone === START_STEPS.length ? <Icon name="check" size={12} /> : `${setupDone}/${START_STEPS.length}`}</span>
              </NavLink>
              <NavLink to="/" end className="sb-link" onClick={go}><Icon name="home" size={17} /> Home</NavLink>
              <NavLink to="/syllabus" className="sb-link" onClick={go}><Icon name="book" size={17} /> Syllabus</NavLink>
              <NavLink to="/folder" className="sb-link" onClick={go}><Icon name="folder" size={17} /> My lab folder</NavLink>
              <NavLink to="/device" className="sb-link" onClick={go}><Icon name="device" size={17} /> This device</NavLink>
              <button className="sb-link sb-link--button" onClick={() => { go(); startTour(); }}><Icon name="list" size={17} /> Site tour</button>
            </div>

            <h2 className="sb-heading">Units</h2>
            {units.map((u) => {
              const avail = u.videos.filter((v) => v.available);
              const seen = avail.filter((v) => progress[v.slug]?.watched).length;
              const isOpen = open.has(u.number);
              return (
                <div key={u.number} className={`sb-unit ${current === u.number ? 'sb-unit--here' : ''}`}>
                  <div className="sb-unit-row">
                    <button className={`sb-caret ${isOpen ? 'open' : ''}`} onClick={() => toggle(u.number)} aria-expanded={isOpen} aria-label={`${isOpen ? 'Collapse' : 'Expand'} unit ${u.number}`}>
                      <Icon name="chevron" size={14} />
                    </button>
                    <NavLink to={`/unit/${u.number}`} className="sb-unit-link" onClick={() => { setOpen((s) => new Set(s).add(u.number)); go(); }}>
                      <span className="sb-unit-num">{u.number}</span>
                      <span className="sb-unit-title">{u.title}</span>
                      <span className="sb-unit-count">{avail.length ? `${seen}/${avail.length}` : ''}</span>
                    </NavLink>
                  </div>
                  {isOpen && (
                    <div className="sb-unit-body">
                      {SECTIONS.map((s) => {
                        // Guide videos open only from their lab page's task sections.
                        if (s.key === 'labs') return null;
                        const vids = u.videos.filter((v) => s.kinds.includes(v.kind));
                        if (!vids.length) return null;
                        return (
                          <div key={s.key} className={`sb-section sb-section--${s.key}`}>
                            <Link to={`/unit/${u.number}/${s.key}`} className="sb-section-title" onClick={go}>{s.label}</Link>
                            {vids.map((v) => videoLink({ ...v, unit: u.number }))}
                          </div>
                        );
                      })}
                      {labsForUnit(u.number).length > 0 && (
                        <div className="sb-section sb-section--labs">
                          <Link to={`/unit/${u.number}/labs`} className="sb-section-title" onClick={go}>Labs</Link>
                          {labsForUnit(u.number).map((l) => (
                            <NavLink key={l.key} to={`/lab/${l.key}`} className="sb-video" onClick={go}>
                              <span className="sb-id"><Icon name="flask" size={13} /></span>
                              <span className="sb-title">{l.title}: {l.subtitle}</span>
                            </NavLink>
                          ))}
                        </div>
                      )}
                    </div>
                  )}
                </div>
              );
            })}
          </>
        )}
      </div>
    </nav>
  );
}
