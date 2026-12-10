import { Link } from 'react-router-dom';
import { allVideos, course, SECTIONS, units } from '../lib/course';
import { useOnboarding, useProgress } from '../lib/progress';
import { guideOf, labsForUnit } from '../lib/labs';
import { START_STEPS } from '../lib/onboarding';
import '../pages/Start.css';
import { minutes } from '../lib/format';
import Icon from '../components/Icon';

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
        {step?.lab && (
          <Link to={`/lab/${step.lab.key}`} className="continue continue--lab glass-panel">
            <span className="continue-play"><Icon name="flask" size={22} /></span>
            <span>
              <span className="eyebrow">Your next step: try the lab</span>
              <span className="continue-title">{step.lab.title}: {step.lab.subtitle}</span>
              <span className="continue-meta">
                You've watched the Unit {step.lab.unit} concept videos. Try the tasks yourself, then watch the {step.lab.guide} guide if you get stuck.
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
                  const vids = u.videos.filter((v) => s.kinds.includes(v.kind));
                  return (
                    <span key={s.key} className={`chip chip--${s.key}`}>
                      {s.label} <strong>{vids.length}</strong>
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
// yet watched; once they're all watched, the unit's lab (until its guide is watched);
// then the next unit. Practice is optional, so it is never the "next step".
// Returns { video, started? } | { lab } | null when everything ready is done.
function nextStep(progress) {
  for (const u of units) {
    const concepts = u.videos.filter((v) => v.available && SECTIONS[0].kinds.includes(v.kind)).map((v) => ({ ...v, unit: u.number }));
    const video = concepts.find((v) => !progress[v.slug]?.watched);
    if (video) {
      const p = progress[video.slug];
      return { video, started: p?.position > 5 && p.duration ? p : null };
    }
    for (const lab of labsForUnit(u.number)) {
      const g = guideOf(lab);
      if (!g?.available || !progress[g.slug]?.watched) return { lab };
    }
    const rest = u.videos.find((v) => v.available && v.kind === 'lab' && !progress[v.slug]?.watched);
    if (rest) return { video: { ...rest, unit: u.number } };
  }
  return null;
}
