import { Link, Navigate, NavLink, useParams } from 'react-router-dom';
import { findUnit, SECTIONS, units } from '../lib/course';
import VideoRow from '../components/VideoRow';
import Icon from '../components/Icon';
import { labsForUnit } from '../lib/labs';
import { useCheckins } from '../lib/progress';
import { scoreFor } from '../lib/checkins';
import './Lab.css';

const SECTION_ICON = { concepts: 'book', practice: 'puzzle', labs: 'flask' };
const SECTION_BLURB = {
  concepts: 'Required. Watch these in order: each one only uses ideas from the videos before it. They are all you need to attempt the lab.',
  practice: 'Optional extra practice. No new ideas: small problems from warm-up to lab level. Pause, try, then watch the solution.',
  labs: 'Try the lab yourself first. Watch the guide if you get stuck, or to check your work.',
};

export default function Unit() {
  const { n, section = 'concepts' } = useParams();
  const results = useCheckins();
  const unit = findUnit(n);
  if (!unit) return <Navigate to="/" replace />;
  if (section === 'lectures') return <Navigate to={`/unit/${n}`} replace />; // old links
  const active = SECTIONS.find((s) => s.key === section);
  if (!active) return <Navigate to={`/unit/${n}`} replace />;
  const vids = unit.videos.filter((v) => active.kinds.includes(v.kind));
  const prev = units.find((u) => u.number === unit.number - 1);
  const next = units.find((u) => u.number === unit.number + 1);
  const labs = labsForUnit(unit.number);
  // Check-in score over every video in this tab that has questions.
  const withQs = vids.filter((v) => v.available && v.checkins?.length);
  const total = withQs.reduce((a, v) => {
    const s = scoreFor(v.checkins, results[v.slug]);
    return { right: a.right + s.right, answered: a.answered + s.answered, total: a.total + s.total };
  }, { right: 0, answered: 0, total: 0 });

  return (
    <div className="page">
      <header className="unit-head">
        <p className="eyebrow">Unit {unit.number}{unit.book && ` · ${unit.book}`}</p>
        <h1>{unit.title}</h1>
        {unit.prepares && <p className="lede">Prepares you for {unit.prepares}</p>}
      </header>

      <nav className="tabs" role="tablist">
        {SECTIONS.map((s) => {
          const count = unit.videos.filter((v) => s.kinds.includes(v.kind)).length;
          return (
            <NavLink key={s.key} to={`/unit/${n}/${s.key}`} role="tab" aria-selected={s.key === section}
              className={() => `tab tab--${s.key} ${s.key === section ? 'tab--on' : ''}`}>
              <Icon name={SECTION_ICON[s.key]} size={18} />
              {s.label}<span className="tab-count">{count}</span>
            </NavLink>
          );
        })}
      </nav>
      <p className="section-blurb">{SECTION_BLURB[section]}</p>

      {total.total > 0 && (
        <div className="ci-summary card">
          <Icon name="check" size={16} />
          <span>
            <strong>Check-in questions:</strong>{' '}
            {total.answered
              ? <>{total.right} of {total.answered} answered right{total.answered < total.total && <>, {total.total - total.answered} not answered yet</>}</>
              : <>{total.total} questions in {withQs.length} video{withQs.length === 1 ? '' : 's'}, not answered yet</>}
          </span>
          <span className="ci-summary-note">Scores stay on this device. They are for you, not marked.</span>
        </div>
      )}

      {section === 'labs' && labs.length > 0 && (
        <>
          <h3 className="lab-cards-title">Lab pages: tasks, expected output and your files</h3>
          <div className="lab-cards">
            {labs.map((l) => (
              <Link key={l.key} to={`/lab/${l.key}`} className="lab-card">
                <strong><Icon name="flask" size={16} /> {l.title}</strong>
                <span>{l.subtitle} · {l.tasks.length} task{l.tasks.length === 1 ? '' : 's'}</span>
              </Link>
            ))}
          </div>
          <h3 className="lab-cards-title">Guide videos</h3>
        </>
      )}

      <div className="vlist">
        {vids.length ? vids.map((v) => <VideoRow key={v.id} video={v} />)
          : <div className="empty">{section === 'practice' ? 'Practice videos for this unit are coming soon.' : `No ${active.label.toLowerCase()} in this unit yet.`}</div>}
      </div>

      <div className="pager">
        {prev ? <Link to={`/unit/${prev.number}`}><Icon name="back" size={16} /> Unit {prev.number}: {prev.title}</Link> : <span />}
        {next && <Link to={`/unit/${next.number}`}>Unit {next.number}: {next.title} <Icon name="chevron" size={16} /></Link>}
      </div>
    </div>
  );
}
