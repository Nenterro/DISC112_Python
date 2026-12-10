import { Link, Navigate, NavLink, useParams } from 'react-router-dom';
import { findUnit, SECTIONS, units } from '../lib/course';
import VideoRow from '../components/VideoRow';
import Icon from '../components/Icon';
import { guideOf, labsForUnit } from '../lib/labs';
import NextStepChoice, { conceptsDone } from '../components/NextStepChoice';
import PracticeSet from '../components/PracticeSet';
import { minutes } from '../lib/format';
import { useCheckins, useProgress } from '../lib/progress';
import { scoreFor } from '../lib/checkins';
import './Lab.css';

const SECTION_ICON = { concepts: 'book', practice: 'puzzle', labs: 'flask' };
const SECTION_BLURB = {
  concepts: 'Required. Watch these in order: each one only uses ideas from the videos before it. They are all you need to attempt the lab.',
  practice: 'Optional extra practice. No new ideas: small problems from warm-up to lab level. Write each one in the IDLE window and check it, or in IDLE on your computer.',
  labs: 'Each lab page shows the sheet exactly as it is handed out, with the guide video\'s sections underneath. Try the lab yourself first.',
};

export default function Unit() {
  const { n, section = 'concepts' } = useParams();
  const results = useCheckins();
  const progress = useProgress();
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
          const count = s.key === 'practice'
            ? (unit.practice && (unit.practice.status === 'released' || new URLSearchParams(location.search).get('preview') === '1') ? unit.practice.tiers.reduce((a, t) => a + t.problems.length, 0) : 0)
            : s.key === 'labs' ? Math.max(labs.length, unit.videos.filter((v) => s.kinds.includes(v.kind)).length)
              : unit.videos.filter((v) => s.kinds.includes(v.kind)).length;
          return (
            <NavLink key={s.key} to={`/unit/${n}/${s.key}${s.key === 'practice' && location.search.includes('preview=1') ? '?preview=1' : ''}`} role="tab" aria-selected={s.key === section}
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

      {section === 'labs' && (
        <>
          <div className="lab-cards lab-cards--big">
            {labs.map((l) => {
              const g = guideOf(l);
              return (
                <div key={l.key} className="lab-card">
                  <Link to={`/lab/${l.key}`} className="lab-card-main">
                    <strong><Icon name="flask" size={16} /> {l.title}: {l.subtitle}</strong>
                    <span>{l.section} · {l.tasks.map((t) => t.title.split(':')[0]).join(', ')}</span>
                    <span className="lab-card-go">Open the lab sheet <Icon name="chevron" size={14} /></span>
                  </Link>
                  {g?.available && (
                    <Link to={`/watch/${g.slug}`} className="lab-card-guide">
                      <Icon name="play" size={12} /> {g.id} guide video · {minutes(g.duration)}
                      {progress[g.slug]?.watched && <Icon name="check" size={12} />}
                    </Link>
                  )}
                </div>
              );
            })}
          </div>
          {vids.filter((v) => !labs.some((l) => guideOf(l)?.slug === v.slug)).map((v) => <VideoRow key={v.id} video={v} />)}
        </>
      )}

      {section === 'practice' && <PracticeSet unit={unit.number} />}

      {section === 'concepts' && (
        <div className="vlist">
          {vids.length ? vids.map((v) => <VideoRow key={v.id} video={v} />) : <div className="empty">No concept videos in this unit yet.</div>}
        </div>
      )}
      {section === 'concepts' && conceptsDone(unit.number, progress) && <NextStepChoice unit={unit.number} />}

      <div className="pager">
        {prev ? <Link to={`/unit/${prev.number}`}><Icon name="back" size={16} /> Unit {prev.number}: {prev.title}</Link> : <span />}
        {next && <Link to={`/unit/${next.number}`}>Unit {next.number}: {next.title} <Icon name="chevron" size={16} /></Link>}
      </div>
    </div>
  );
}
