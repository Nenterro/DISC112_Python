// The tutor's place on every page: a panel down the right side that can be hidden, and
// a button to bring it back. It stays mounted while hidden, so a reply that is still
// arriving isn't lost. What it knows about the page comes from the page's TutorSlot
// (lib/tutorPage.js); pages without one get the page's name and the connected folder.
import { useEffect } from 'react';
import { useLocation } from 'react-router-dom';
import Icon from './Icon';
import { TutorPanel } from './TutorSlot';
import { TUTOR_ON } from '../lib/tutor';
import { describePath, useTutorPage } from '../lib/tutorPage';
import { useFolderMode, useLiveFolder, useSnapshotFolder } from '../lib/useFolder';

export default function TutorDock({ open, setOpen }) {
  if (!TUTOR_ON) return null;
  return <Dock open={open} setOpen={setOpen} />;
}

function Dock({ open, setOpen }) {
  const { pathname } = useLocation();
  const page = useTutorPage();
  const mode = useFolderMode();
  // Pages without their own slot still let the tutor read the connected folder.
  const live = useLiveFolder({ enabled: !page && mode === 'live' });
  const snapshot = useSnapshotFolder({ enabled: !page && mode === 'snapshot' });

  useEffect(() => {
    const show = () => setOpen(true);
    window.addEventListener('disc112:ask-tutor', show);
    return () => window.removeEventListener('disc112:ask-tutor', show);
  }, [setOpen]);

  let surface, context;
  if (page) ({ surface, context } = page);
  else {
    surface = describePath(pathname);
    const files = mode === 'live' ? (live.granted ? live.files : null) : snapshot.snap?.files || null;
    context = files
      ? {
          files,
          folderName: mode === 'live' ? live.active?.name : snapshot.snap?.name,
          folder: mode === 'live' && live.granted ? live.active : null,
          snapFiles: mode === 'snapshot' ? files : null,
        }
      : {};
  }

  return (
    <>
      <aside className={`dock ${open ? 'dock--open' : ''}`} aria-hidden={!open}>
        <TutorPanel surface={surface} context={context} onClose={() => setOpen(false)} />
      </aside>
      {!open && (
        <button className="dock-fab" onClick={() => setOpen(true)} aria-label="Ask the tutor">
          <Icon name="puzzle" size={18} /> <span>Ask the tutor</span>
        </button>
      )}
    </>
  );
}
