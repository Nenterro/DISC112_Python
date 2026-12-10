// The connected lab folder as React state, shared by My lab folder, the lab pages
// and Start here. One hook per browser mode (see lib/folders.js):
//   useLiveFolder()      Chrome / Edge: remembered handles, live updates, can write
//   useSnapshotFolder()  Safari / Firefox: the last snapshot, Refresh reopens the picker
import { useCallback, useEffect, useRef, useState } from 'react';
import { useSearchParams } from 'react-router-dom';
import {
  LIVE_SUPPORTED, folderPermission, forgetFolder, listFolders, loadSnapshot, pickFolder, takeSnapshot, watchFolder,
} from './folders';

const ACTIVE_KEY = 'disc112.activeFolder';
const MAX_EVENTS = 40;

// Live mode unless the browser can't, or ?mode=snapshot forces the Safari path.
export function useFolderMode() {
  const [params] = useSearchParams();
  return LIVE_SUPPORTED && params.get('mode') !== 'snapshot' ? 'live' : 'snapshot';
}

export function useLiveFolder({ enabled = true } = {}) {
  const [folders, setFolders] = useState(null);
  const [perms, setPerms] = useState({});
  const [activeId, setActiveId] = useState(() => localStorage.getItem(ACTIVE_KEY));
  const [files, setFiles] = useState(null);
  const [events, setEvents] = useState([]);
  const [watch, setWatch] = useState({ mode: null, lastScan: null, error: null });
  const ctlRef = useRef(null);

  const refreshList = useCallback(async () => {
    if (!LIVE_SUPPORTED) { setFolders([]); return []; }
    const list = await listFolders();
    const p = {};
    for (const f of list) p[f.id] = await folderPermission(f.handle).catch(() => 'denied');
    setFolders(list);
    setPerms(p);
    return list;
  }, []);
  useEffect(() => { if (enabled) refreshList(); }, [enabled, refreshList]);

  const active = folders?.find((f) => f.id === activeId) || folders?.[0] || null;
  const granted = !!active && perms[active.id] === 'granted';

  useEffect(() => { if (active) localStorage.setItem(ACTIVE_KEY, active.id); }, [active]);

  // Watch the active folder while access is granted.
  useEffect(() => {
    if (!enabled || !active || !granted) return;
    let ctl, cancelled = false;
    setFiles(null);
    setEvents([]);
    setWatch({ mode: null, lastScan: null, error: null });
    watchFolder(active.handle, {
      onUpdate: (list, evs) => {
        if (cancelled) return;
        setFiles(list);
        if (evs.length) setEvents((e) => [...evs.reverse(), ...e].slice(0, MAX_EVENTS));
      },
      onScan: (t) => !cancelled && setWatch((w) => ({ ...w, lastScan: t, error: null })),
      onError: (err) => {
        if (cancelled) return;
        if (err?.name === 'NotAllowedError' || err?.name === 'SecurityError') setPerms((p) => ({ ...p, [active.id]: 'prompt' }));
        else setWatch((w) => ({ ...w, error: err?.name === 'NotFoundError' ? 'This folder has been moved, renamed or deleted.' : String(err?.message || err) }));
      },
    }).then((c) => {
      if (cancelled) c.stop(); else { ctl = c; ctlRef.current = c; setWatch((w) => ({ ...w, mode: c.mode })); }
    });
    return () => { cancelled = true; ctl?.stop(); ctlRef.current = null; };
    // Restart only when the folder itself changes, not when the list is re-read.
    // eslint-disable-next-line react-hooks/exhaustive-deps
  }, [enabled, active?.id, granted]);

  const connect = async () => {
    try {
      const f = await pickFolder();
      await refreshList();
      setPerms((p) => ({ ...p, [f.id]: 'granted' }));
      setActiveId(f.id);
      return f;
    } catch (err) {
      if (err?.name !== 'AbortError') alert(`Couldn't open that folder: ${err?.message || err}`);
      return null;
    }
  };
  const reconnect = async (f) => {
    const p = await folderPermission(f.handle, true).catch(() => 'denied');
    setPerms((x) => ({ ...x, [f.id]: p }));
    setActiveId(f.id);
  };
  const forget = async (f) => {
    if (!confirm(`Stop showing "${f.name}" here? Your files are not touched.`)) return;
    await forgetFolder(f.id);
    if (f.id === active?.id) { setActiveId(null); setFiles(null); }
    refreshList();
  };
  const rescan = () => ctlRef.current?.rescan();

  return { folders, perms, active, granted, files, events, watch, connect, reconnect, forget, setActiveId, rescan };
}

export function useSnapshotFolder({ enabled = true } = {}) {
  const [snap, setSnap] = useState(undefined);
  const [events, setEvents] = useState([]);
  const [busy, setBusy] = useState(false);
  const input = useRef(null);

  useEffect(() => { if (enabled) loadSnapshot().then((s) => setSnap(s || null)); }, [enabled]);

  const onChange = async (e) => {
    setBusy(true);
    try {
      const res = await takeSnapshot(e.target.files, snap);
      if (res) {
        setSnap(res.snapshot);
        setEvents((old) => {
          if (res.first) return [];
          const stamp = res.events.length ? res.events : [{ type: 'nochange', path: '', at: Date.now() }];
          return [...stamp.reverse(), ...old].slice(0, MAX_EVENTS);
        });
      }
    } finally {
      setBusy(false);
      e.target.value = ''; // so choosing the same folder again still fires
    }
  };

  // Render <input {...inputProps} /> somewhere on the page; choose() opens it.
  const inputProps = { ref: input, type: 'file', webkitdirectory: '', directory: '', multiple: true, hidden: true, onChange };
  return { snap, events, busy, inputProps, choose: () => input.current?.click() };
}
