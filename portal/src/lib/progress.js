// Per-browser progress, all in localStorage (no accounts):
//   videos      resume position and "watched" per video     disc112.progress.v1
//   prefs       player and site settings                      disc112.prefs.v1
//   onboarding  "Start here" steps marked done                disc112.onboarding.v1
//   checkins    answers to the check-in questions in videos   disc112.checkins.v1
//   student     name and ID for new lab files                 disc112.student.v1
//   labFiles    which file in the lab folder is which task    disc112.labfiles.v1
// Each one is a small store that components subscribe to with a hook.
import { useSyncExternalStore } from 'react';

const read = (k, fallback) => {
  try { return JSON.parse(localStorage.getItem(k)) ?? fallback; } catch { return fallback; }
};

function store(key, fallback) {
  let state = read(key, fallback);
  const listeners = new Set();
  const subscribe = (l) => { listeners.add(l); return () => listeners.delete(l); };
  return {
    get: () => state,
    set(next) {
      state = next;
      localStorage.setItem(key, JSON.stringify(state));
      listeners.forEach((l) => l());
    },
    use: () => useSyncExternalStore(subscribe, () => state),
  };
}

const videos = store('disc112.progress.v1', {});
const DEFAULT_PREFS = { speed: 1, captions: true, volume: 1, muted: false, checkins: true };
const prefs = store('disc112.prefs.v1', DEFAULT_PREFS);
const onboarding = store('disc112.onboarding.v1', {});
const checkins = store('disc112.checkins.v1', {});
const student = store('disc112.student.v1', { name: '', id: '' });
const labFiles = store('disc112.labfiles.v1', {});

// ---- videos ------------------------------------------------------------------------
export function saveProgress(slug, position, duration) {
  const prev = videos.get()[slug] || {};
  const watched = prev.watched || (duration > 0 && position / duration >= 0.9);
  videos.set({ ...videos.get(), [slug]: { position, duration, watched, at: Date.now() } });
}
export const markWatched = (slug, watched = true) =>
  videos.set({ ...videos.get(), [slug]: { ...(videos.get()[slug] || {}), watched, at: Date.now() } });
export const getProgress = (slug) => videos.get()[slug];
export const getAllProgress = () => videos.get();
export const useProgress = videos.use;

// ---- prefs (shared by the player, the Watch page and This device) ------------------
export const loadPrefs = () => ({ ...DEFAULT_PREFS, ...prefs.get() });
export const savePrefs = (patch) => prefs.set({ ...loadPrefs(), ...patch });
export function usePrefs() {
  const p = prefs.use();
  return { ...DEFAULT_PREFS, ...p };
}

// ---- onboarding ("Start here") --------------------------------------------------------
// { seen: timestamp of the first visit, skipped: bool, steps: { [stepKey]: timestamp } }
export const useOnboarding = onboarding.use;
export const getOnboarding = onboarding.get;
export function setStepDone(key, done = true) {
  const o = onboarding.get();
  const steps = { ...(o.steps || {}) };
  if (done) steps[key] = Date.now(); else delete steps[key];
  onboarding.set({ ...o, steps });
}
export const markOnboarding = (patch) => onboarding.set({ ...onboarding.get(), ...patch });

// ---- check-ins ------------------------------------------------------------------------
// { [slug]: { [checkinKey]: { correct: true|false|null (skipped), answer, at } } }
export const useCheckins = checkins.use;
export const getAllCheckins = () => checkins.get();
export function saveCheckin(slug, key, result) {
  const all = checkins.get();
  checkins.set({ ...all, [slug]: { ...(all[slug] || {}), [key]: { ...result, at: Date.now() } } });
}

// ---- student details for lab files (stay on this device) ------------------------------
export const useStudent = student.use;
export const saveStudent = (patch) => student.set({ ...student.get(), ...patch });

// ---- which file is which lab task -------------------------------------------------------
// { "<labKey>/<taskKey>": "path/in/folder.py" }
export const useLabFiles = labFiles.use;
export const setLabFile = (key, path) => {
  const next = { ...labFiles.get() };
  if (path) next[key] = path; else delete next[key];
  labFiles.set(next);
};

// ---- this device: backup, restore, reset ---------------------------------------
// Version 2 adds onboarding, check-ins, student details and lab files. Version 1
// backups (videos and prefs only) still restore.
export function exportProgress() {
  return JSON.stringify({
    app: 'disc112-portal', version: 2, exportedAt: new Date().toISOString(),
    progress: videos.get(), prefs: loadPrefs(),
    onboarding: onboarding.get(), checkins: checkins.get(), student: student.get(), labFiles: labFiles.get(),
  }, null, 2);
}

// Merges a backup into this device's progress. For each video and each check-in
// the more recent entry wins, "watched" is never lost, and a step marked done stays done.
export function importProgress(text) {
  const data = JSON.parse(text);
  if (data?.app !== 'disc112-portal' || typeof data.progress !== 'object') throw new Error('This file is not a DISC 112 progress backup.');
  const merged = { ...videos.get() };
  let count = 0;
  for (const [slug, p] of Object.entries(data.progress)) {
    const mine = merged[slug];
    if (!mine || (p.at || 0) > (mine.at || 0)) { merged[slug] = { ...p, watched: p.watched || mine?.watched }; count++; }
    else if (p.watched && !mine.watched) { merged[slug] = { ...mine, watched: true }; count++; }
  }
  videos.set(merged);

  if (data.checkins && typeof data.checkins === 'object') {
    const all = { ...checkins.get() };
    for (const [slug, answers] of Object.entries(data.checkins)) {
      const mine = { ...(all[slug] || {}) };
      for (const [k, r] of Object.entries(answers || {})) {
        if (!mine[k] || (r.at || 0) > (mine[k].at || 0)) { mine[k] = r; count++; }
      }
      all[slug] = mine;
    }
    checkins.set(all);
  }
  if (data.onboarding && typeof data.onboarding === 'object') {
    const o = onboarding.get();
    const seen = [o.seen, data.onboarding.seen].filter(Boolean);
    onboarding.set({
      ...data.onboarding, ...o,
      seen: seen.length ? Math.min(...seen) : undefined,
      steps: { ...(data.onboarding.steps || {}), ...(o.steps || {}) },
    });
  }
  if (data.student && !student.get().name && !student.get().id) student.set({ ...student.get(), ...data.student });
  if (data.labFiles && typeof data.labFiles === 'object') labFiles.set({ ...data.labFiles, ...labFiles.get() });
  return count;
}

// Clears watched marks, resume positions, check-in answers and the Start here steps.
// Settings, name/ID and lab file choices are kept.
export function resetProgress() {
  videos.set({});
  checkins.set({});
  onboarding.set({ seen: onboarding.get().seen });
}

// Ask the browser not to clear this site's saved data when space runs low.
export async function persistStorage(ask = false) {
  if (!navigator.storage?.persisted) return 'unsupported';
  if (await navigator.storage.persisted()) return 'persisted';
  if (!ask) return 'not-persisted';
  return (await navigator.storage.persist()) ? 'persisted' : 'not-persisted';
}
