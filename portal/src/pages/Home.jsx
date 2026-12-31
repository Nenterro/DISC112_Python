import { Link } from 'react-router-dom';
import { allVideos, course, SECTIONS, units } from '../lib/course';
import { useOnboarding, useProgress } from '../lib/progress';
import { guideOf, labsForUnit } from '../lib/labs';
import { START_STEPS } from '../lib/onboarding';
import '../pages/Start.css';
import { minutes } from '../lib/format';
import Icon from '../components/Icon';
import NextStepChoice from '../components/NextStepChoice';
import { TourOffer } from '../components/Tour';

export default function Home() {
  const progress = useProgress();
  const ready = allVideos.filter((v) => v.available);
  const watched = ready.filter((v) => progress[v.slug]?.watched).length;

  const onboarding = useOnboarding();
  const setupDone = START_STEPS.filter((s) => onboarding.steps?.[s.key]).length;
  const step = nextStep(progress);

  return (
    <div className="page">
      <section className="hero">
        <div>
          <p className="eyebrow">Video course</p>
          <h1>{course.title}</h1>
          <p className="lede">{course.subtitle}</p>
          <p className="hero-stats">
            <span><strong>{units.length}</strong> units</span>
            <span><strong>{ready.length}</strong> of {allVideos.length} videos ready</span>
            {watched > 0 && <span><strong>{watched}</strong> watched</span>}
          </p>
          <p className="hero-links"><Link to="/syllabus" className="text-link">See the full syllabus</Link>: every unit, video and lab, in order.</p>
        </div>
        {step?.video && (
          <Link to={`/watch/${step.video.slug}`} className="continue glass-panel">
            <span className="continue-play"><Icon name="play" size={22} /></span>
            <span>
              <span className="eyebrow">{step.started ? 'Continue watching' : watched ? 'Your next step' : 'Your first video'}</span>
              <span className="continue-title">{step.video.id} · {step.video.title}</span>
              <span className="continue-meta">
                Unit {step.video.unit} · {minutes(step.video.duration)}
                {step.started && <> · {Math.round((step.started.position / step.started.duration) * 100)}% done</>}
              </span>
            </span>
          </Link>
        )}
        {step === null && ready.length > 0 && (
          <div className="continue glass-panel">
            <span className="continue-play"><Icon name="check" size={22} /></span>
            <span>
              <span className="eyebrow">All caught up</span>
              <span className="continue-title">You've watched every video that's ready</span>
              <span className="continue-meta">New videos appear here as they're released.</span>
            </span>
          </div>
        )}
      </section>

      <TourOffer />
      {step?.choice && <NextStepChoice unit={step.choice} />}

      {setupDone < START_STEPS.length && !onboarding.skipped && (
        <Link to="/start" className="start-banner glass-panel">
          <span className="continue-play"><Icon name="flag" size={20} /></span>
          <div>
            <strong>Start here: set up your computer</strong>
            <span>Install Python, open IDLE, make your lab folder and connect it. {setupDone} of {START_STEPS.length} steps done.</span>
          </div>
          <Icon name="chevron" size={18} />
        </Link>
      )}

      <h2 className="section-title">Units</h2>
      <div className="unit-grid">
        {units.map((u) => {
          const avail = u.videos.filter((v) => v.available);
          const seen = avail.filter((v) => progress[v.slug]?.watched).length;
          return (
            <Link key={u.number} to={`/unit/${u.number}`} className={`unit-card glass-panel ${avail.length ? '' : 'unit-card--soon'}`}>
              <div className="unit-num">Unit {u.number}</div>
              <h3>{u.title}</h3>
              {u.prepares && <p className="unit-prep">Prepares you for {u.prepares}</p>}
              <div className="unit-sections">
                {SECTIONS.map((s) => {
                  const n = s.key === 'labs' ? labsForUnit(u.number).length
                    : s.key === 'practice' ? (u.practice?.status === 'released' ? u.practice.tiers.reduce((a, t) => a + t.problems.length, 0) : 0)
                      : u.videos.filter((v) => s.kinds.includes(v.kind)).length;
                  return (
                    <span key={s.key} className={`chip chip--${s.key}`}>
                      {s.label} <strong>{n}</strong>
                    </span>
                  );
                })}
              </div>
              <div className="unit-foot">
                {avail.length ? (
                  <>
                    <span className="bar"><span style={{ width: `${avail.length ? (seen / avail.length) * 100 : 0}%` }} /></span>
                    <span>{seen}/{avail.length} watched{avail.length < u.videos.length && ` · ${u.videos.length - avail.length} coming`}</span>
                  </>
                ) : <span>Coming soon</span>}
              </div>
            </Link>
          );
        })}
      </div>
      <p className="footnote">Book: <em>{course.book}</em>, free at automatetheboringstuff.com</p>
    </div>
  );
}

// The one next step, in course order: within each unit, the next concept video not
// yet watched; once they're all watched, a choice between the unit's practice and its
// labs (until every lab guide is watched); then the next unit.
// Returns { video, started? } | { choice: unitNumber } | null when everything ready is done.
function nextStep(progress) {
  for (const u of units) {
    const concepts = u.videos.filter((v) => v.available && SECTIONS[0].kinds.includes(v.kind)).map((v) => ({ ...v, unit: u.number }));
    const video = concepts.find((v) => !progress[v.slug]?.watched);
    if (video) {
      const p = progress[video.slug];
      return { video, started: p?.position > 5 && p.duration ? p : null };
    }
    const labsOpen = labsForUnit(u.number).some((lab) => { const g = guideOf(lab); return !g?.available || !progress[g.slug]?.watched; });
    const guidesOpen = u.videos.some((v) => v.available && v.kind === 'lab' && !progress[v.slug]?.watched);
    if (labsOpen || guidesOpen) return { choice: u.number };
  }
  return null;
}
