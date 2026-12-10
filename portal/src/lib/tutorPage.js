// What the tutor dock knows about the page on screen. Pages register through
// <TutorSlot surface="…" context={…} /> (which draws nothing itself); the dock on the
// right of every page reads it. Pages that register nothing get a plain description
// of where the student is (see describePath).
import { useLayoutEffect, useState, useSyncExternalStore } from 'react';

let current = null;      // { id, surface, context }
let version = 0;
const listeners = new Set();
const notify = () => { version += 1; listeners.forEach((l) => l()); };

// Functions (player controls) change identity every render: compare everything else.
const sameContext = (a = {}, b = {}) => {
  const keys = new Set([...Object.keys(a), ...Object.keys(b)]);
  for (const k of keys) {
    if (typeof a[k] === 'function' && typeof b[k] === 'function') continue;
    if (a[k] !== b[k]) return false;
  }
  return true;
};

let nextId = 1;
export function useRegisterTutorPage(surface, context) {
  const idRef = useStableId();
  useLayoutEffect(() => {
    const prev = current;
    if (prev && prev.id === idRef && prev.surface === surface && sameContext(prev.context, context)) {
      current = { ...prev, context }; // newest closures, no re-render needed
      return;
    }
    current = { id: idRef, surface, context };
    notify();
  });
  useLayoutEffect(() => () => {
    if (current?.id === idRef) { current = null; notify(); }
  }, [idRef]);
}

// A number that stays the same for as long as the slot is mounted.
function useStableId() {
  const [id] = useState(() => nextId++);
  return id;
}

export function useTutorPage() {
  useSyncExternalStore((l) => { listeners.add(l); return () => listeners.delete(l); }, () => version);
  return current;
}
/** The newest context (with fresh player closures), read at the moment of asking. */
export const latestTutorContext = () => current?.context || null;

/** A short page name for the tutor when the page registered nothing. */
export function describePath(pathname) {
  let m;
  if (pathname === '/') return 'Home (course overview)';
  if (pathname.startsWith('/start')) return 'Start here (setting up Python and IDLE)';
  if ((m = pathname.match(/^\/unit\/(\d+)\/practice\/?([\w-]*)/))) return `Unit ${m[1]} practice${m[2] ? ` (${m[2]})` : ''}`;
  if ((m = pathname.match(/^\/unit\/(\d+)\/?(\w*)/))) return `Unit ${m[1]} overview${m[2] ? ` (${m[2]})` : ''}`;
  if (pathname.startsWith('/device')) return 'This device (saved progress)';
  return pathname.slice(0, 40);
}
