// The site tour (steps in lib/tour.js). Goes to each step's page, waits for the part
// it points at, scrolls it into view and lights it up, with a small card beside it.
// The rest of the page is dimmed and can't be clicked while the tour is on.
import { useEffect, useLayoutEffect, useRef, useState } from 'react';
import { useLocation, useNavigate } from 'react-router-dom';
import { endTour, goToStep, routeOf, startTour, TOUR_STEPS, useTourStep } from '../lib/tour';
import { markOnboarding, useOnboarding } from '../lib/progress';
import Icon from './Icon';
import './Tour.css';

const PAD = 8;        // space around the lit-up part
const CARD_W = 360;
const GAP = 14;       // between the lit-up part and the card

function onScreen(el) {
  if (!el) return false;
  const r = el.getBoundingClientRect();
  if (r.width < 4 || r.height < 4) return false;
  if (r.right <= 0 || r.left >= window.innerWidth) return false; // e.g. a sidebar slid off to the side
  const s = getComputedStyle(el);
  return s.visibility !== 'hidden' && s.display !== 'none';
}
const findTarget = (sel) => [...document.querySelectorAll(sel)].find(onScreen) || null;

export default function Tour() {
  const index = useTourStep();
  const step = index == null ? null : TOUR_STEPS[index];
  const navigate = useNavigate();
  const { pathname } = useLocation();
  const [target, setTarget] = useState(null);   // element, or null for a centred card
  const [searching, setSearching] = useState(false);
  const [rect, setRect] = useState(null);
  const card = useRef(null);
  const [cardSize, setCardSize] = useState({ w: CARD_W, h: 200 });

  // Go to the step's page, then wait for the part it points at (pages load in pieces).
  useEffect(() => {
    if (!step) return;
    const route = routeOf(step);
    if (route && pathname !== route) { navigate(route); return; }
    setTarget(null); setRect(null);
    if (!step.target) { setSearching(false); return; }
    setSearching(true);
    let tries = 0, timer;
    const look = () => {
      const el = findTarget(step.target);
      if (el) {
        const tall = el.getBoundingClientRect().height > window.innerHeight * 0.6;
        el.scrollIntoView({ block: tall ? 'start' : 'center', behavior: 'instant' });
        setTarget(el); setSearching(false);
      } else if (document.querySelector(step.target) && ++tries >= 3) setSearching(false); // there, but off screen (the phone menu)
      else if (++tries < 40) timer = setTimeout(look, 125); // not loaded yet: wait up to 5 seconds
      else setSearching(false);
    };
    timer = setTimeout(look, 60);
    return () => clearTimeout(timer);
  }, [step, pathname, navigate]);

  // Follow the lit-up part as the page scrolls or resizes.
  useEffect(() => {
    if (!target) return;
    let raf = 0;
    const measure = () => {
      cancelAnimationFrame(raf);
      raf = requestAnimationFrame(() => {
        const r = target.getBoundingClientRect();
        // keep tall parts (a whole lab sheet) inside the window
        const top = Math.max(r.top, 8), bottom = Math.min(r.bottom, window.innerHeight - 8);
        setRect({ left: r.left - PAD, top: top - PAD, width: r.width + PAD * 2, height: Math.max(0, bottom - top) + PAD * 2 });
      });
    };
    measure();
    window.addEventListener('scroll', measure, true);
    window.addEventListener('resize', measure);
    const ro = new ResizeObserver(measure); ro.observe(target);
    return () => { cancelAnimationFrame(raf); window.removeEventListener('scroll', measure, true); window.removeEventListener('resize', measure); ro.disconnect(); };
  }, [target]);

  useLayoutEffect(() => {
    if (card.current) setCardSize({ w: card.current.offsetWidth, h: card.current.offsetHeight });
  }, [index, rect, searching]);

  // Keys: Esc leaves, → / Enter next, ← back.
  useEffect(() => {
    if (step == null) return;
    const onKey = (e) => {
      if (e.key === 'Escape') { e.preventDefault(); endTour('skipped'); }
      else if (e.key === 'ArrowRight' || (e.key === 'Enter' && !e.target.closest('button'))) { e.preventDefault(); next(); }
      else if (e.key === 'ArrowLeft') { e.preventDefault(); if (index > 0) goToStep(index - 1); }
    };
    window.addEventListener('keydown', onKey, true);
    return () => window.removeEventListener('keydown', onKey, true);
  });

  useEffect(() => { if (step) card.current?.focus({ preventScroll: true }); }, [index, step]);

  if (!step) return null;
  const last = index === TOUR_STEPS.length - 1;
  function next() { if (last) finish(); else goToStep(index + 1); }
  function finish() { endTour('done'); window.scrollTo(0, 0); }

  const missing = step.target && !target && !searching;
  const body = missing && step.hidden ? step.hidden : step.body;

  // Put the card below the lit-up part if it fits, else above, else beside it, else in the middle.
  let pos = null;
  if (rect && !missing) {
    const vw = window.innerWidth, vh = window.innerHeight, { w, h } = cardSize;
    const clampX = (x) => Math.min(Math.max(12, x), vw - w - 12);
    const clampY = (y) => Math.min(Math.max(12, y), vh - h - 12);
    if (rect.top + rect.height + GAP + h < vh) pos = { left: clampX(rect.left), top: rect.top + rect.height + GAP };
    else if (rect.top - GAP - h > 0) pos = { left: clampX(rect.left), top: rect.top - GAP - h };
    else if (rect.left + rect.width + GAP + w < vw) pos = { left: rect.left + rect.width + GAP, top: clampY(rect.top) };
    else if (rect.left - GAP - w > 0) pos = { left: rect.left - GAP - w, top: clampY(rect.top) };
  }

  return (
    <div className="tour" aria-live="polite">
      {rect && !missing
        ? <div className="tour-hole" style={rect} />
        : <div className="tour-dim" />}
      <div
        ref={card}
        className={`tour-card ${pos ? '' : 'tour-card--middle'}`}
        style={pos || undefined}
        role="dialog"
        aria-modal="true"
        aria-labelledby="tour-title"
        tabIndex={-1}
      >
        <p className="tour-count">Site tour · {index + 1} of {TOUR_STEPS.length}</p>
        <h2 id="tour-title">{step.title}</h2>
        <p className="tour-body">{searching ? 'Opening this part of the site…' : body}</p>
        <div className="tour-progress" aria-hidden="true"><span style={{ width: `${((index + 1) / TOUR_STEPS.length) * 100}%` }} /></div>
        <div className="tour-actions">
          {!last && <button className="tour-skip" onClick={() => endTour('skipped')}>Skip tour</button>}
          <span className="tour-spacer" />
          {index > 0 && <button className="btn btn--small" onClick={() => goToStep(index - 1)}><Icon name="back" size={14} /> Back</button>}
          <button className="btn btn--small btn--primary" onClick={next} autoFocus>
            {last ? <>Start watching <Icon name="play" size={14} /></> : <>Next <Icon name="chevron" size={14} /></>}
          </button>
        </div>
      </div>
    </div>
  );
}

// An invitation to take the tour, until it has been taken or turned down.
export function TourOffer({ lead = 'New to the site? Take the 2-minute tour' }) {
  const onboarding = useOnboarding();
  const on = useTourStep() != null;
  if (onboarding.tour || on) return null;
  return (
    <div className="tour-offer glass-panel">
      <span className="continue-play"><Icon name="flag" size={20} /></span>
      <div>
        <strong>{lead}</strong>
        <span>See where everything is: the course menu, the video player, check-in questions, the tutor and the lab pages.</span>
      </div>
      <div className="tour-offer-actions">
        <button className="btn btn--primary" onClick={startTour}>Take the tour</button>
        <button className="btn" onClick={() => markOnboarding({ tour: 'declined', tourAt: Date.now() })}>No thanks</button>
      </div>
    </div>
  );
}
