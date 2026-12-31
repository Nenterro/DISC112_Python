import { useEffect, useState } from 'react';
import { Link, Route, Routes, useLocation, useNavigate } from 'react-router-dom';
import Home from './pages/Home';
import Unit from './pages/Unit';
import Watch from './pages/Watch';
import LabFolder from './pages/LabFolder';
import Device from './pages/Device';
import Start from './pages/Start';
import Lab from './pages/Lab';
import Syllabus from './pages/Syllabus';
import Sidebar from './components/Sidebar';
import TutorDock from './components/TutorDock';
import Tour from './components/Tour';
import { TUTOR_ON } from './lib/tutor';
import Icon from './components/Icon';
import { allVideos, findUnit, findVideo, sectionOf, SECTIONS } from './lib/course';
import { findLab } from './lib/labs';
import { getOnboarding, getProgress } from './lib/progress';
import './App.css';

const COLLAPSE_KEY = 'disc112.sidebarHidden';
const DOCK_KEY = 'disc112.tutorDock';
const isNarrow = () => window.matchMedia('(max-width: 1000px)').matches;

// Breadcrumbs for the current page: [{ label, to? }]
function crumbsFor(pathname) {
  const home = { label: 'Home', to: '/' };
  let m;
  if ((m = pathname.match(/^\/unit\/(\d+)(?:\/(\w+))?/))) {
    const u = findUnit(m[1]);
    if (!u) return [home];
    const s = SECTIONS.find((x) => x.key === (m[2] === 'lectures' ? 'concepts' : m[2] || 'concepts'));
    return [home, { label: `Unit ${u.number}: ${u.title}`, to: `/unit/${u.number}` }, { label: s?.label }];
  }
  if ((m = pathname.match(/^\/watch\/([^/]+)/))) {
    const v = findVideo(m[1]);
    if (!v) return [home];
    const u = findUnit(v.unit), s = sectionOf(v);
    return [home, { label: `Unit ${u.number}: ${u.title}`, to: `/unit/${u.number}` }, { label: s.label, to: `/unit/${u.number}/${s.key}` }, { label: `${v.id} ${v.title}` }];
  }
  if ((m = pathname.match(/^\/lab\/([^/]+)/))) {
    const lab = findLab(m[1]);
    if (!lab) return [home];
    const u = findUnit(lab.unit);
    return [home, { label: `Unit ${u.number}: ${u.title}`, to: `/unit/${u.number}` }, { label: 'Lab guides', to: `/unit/${u.number}/labs` }, { label: `${lab.title}: ${lab.subtitle}` }];
  }
  if (pathname.startsWith('/start')) return [home, { label: 'Start here' }];
  if (pathname.startsWith('/syllabus')) return [home, { label: 'Syllabus' }];
  if (pathname.startsWith('/folder')) return [home, { label: 'My lab folder' }];
  if (pathname.startsWith('/device')) return [home, { label: 'This device' }];
  return [home];
}

export default function App() {
  const { pathname } = useLocation();
  const [hidden, setHidden] = useState(() => localStorage.getItem(COLLAPSE_KEY) === '1');
  const [drawer, setDrawer] = useState(false);
  // The tutor dock starts open on wide screens, and remembers what the student chose.
  const [dock, setDock] = useState(() => { const v = localStorage.getItem(DOCK_KEY); return !isNarrow() && (v ? v === '1' : true); });
  useEffect(() => {
    localStorage.setItem(DOCK_KEY, dock ? '1' : '0');
    document.body.classList.toggle('dock-open', TUTOR_ON && dock); // full-page question cards leave room for it
  }, [dock]);
  const navigate = useNavigate();

  // A first visit (nothing watched, Start here never opened) begins at Start here.
  useEffect(() => {
    const fresh = !getOnboarding().seen && !allVideos.some((v) => getProgress(v.slug));
    if (fresh && pathname === '/') navigate('/start', { replace: true });
    // eslint-disable-next-line react-hooks/exhaustive-deps
  }, []);

  useEffect(() => { window.scrollTo(0, 0); setDrawer(false); }, [pathname]);
  useEffect(() => { localStorage.setItem(COLLAPSE_KEY, hidden ? '1' : '0'); }, [hidden]);
  useEffect(() => {
    if (!drawer) return;
    const onKey = (e) => e.key === 'Escape' && setDrawer(false);
    window.addEventListener('keydown', onKey);
    return () => window.removeEventListener('keydown', onKey);
  }, [drawer]);

  // One button: on a phone it opens the drawer, on a desktop it shows/hides the sidebar.
  const toggleSidebar = () => (isNarrow() ? setDrawer((d) => !d) : setHidden((h) => !h));
  const crumbs = crumbsFor(pathname);

  return (
    <div className={`layout ${hidden ? 'layout--hidden' : ''} ${drawer ? 'layout--drawer' : ''} ${TUTOR_ON && dock ? 'layout--dock' : ''}`}>
      <div className="layout-side">
        <Sidebar onNavigate={() => setDrawer(false)} onCollapse={toggleSidebar} />
      </div>
      {drawer && <div className="layout-scrim" onClick={() => setDrawer(false)} />}

      <div className="layout-main">
        <header className="topbar">
          <button className="topbar-toggle" onClick={toggleSidebar} aria-label="Show course menu" title="Course menu">
            <Icon name="menu" size={20} />
          </button>
          <nav className="crumbs" aria-label="Breadcrumb">
            {crumbs.map((c, i) => (
              <span key={i} className="crumb">
                {i > 0 && <Icon name="chevron" size={13} />}
                {c.to && i < crumbs.length - 1 ? <Link to={c.to}>{c.label}</Link> : <span aria-current={i === crumbs.length - 1 ? 'page' : undefined}>{c.label}</span>}
              </span>
            ))}
          </nav>
        </header>
        <main className="shell">
          <Routes>
            <Route path="/" element={<Home />} />
            <Route path="/unit/:n" element={<Unit />} />
            <Route path="/unit/:n/:section" element={<Unit />} />
            <Route path="/watch/:slug" element={<Watch />} />
            <Route path="/start" element={<Start />} />
            <Route path="/syllabus" element={<Syllabus />} />
            <Route path="/lab/:key" element={<Lab />} />
            <Route path="/folder" element={<LabFolder />} />
            <Route path="/device" element={<Device />} />
            <Route path="*" element={<div className="empty">Page not found. <Link to="/">Back to the course</Link></div>} />
          </Routes>
        </main>
      </div>
      <TutorDock open={dock} setOpen={setDock} />
      <Tour />
    </div>
  );
}
