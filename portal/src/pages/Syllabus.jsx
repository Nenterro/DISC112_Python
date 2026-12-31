// Syllabus: everything a student needs to do, unit by unit, in order: the required
// videos (Concepts) and the labs. Practice is optional and not listed. Items that are
// planned but not out yet are shown as "coming soon", so the whole course is visible.
import { Link } from 'react-router-dom';
import Icon from '../components/Icon';
import { KIND_LABEL, SECTIONS, units } from '../lib/course';
import { guideOf, labsForUnit } from '../lib/labs';
import { minutes } from '../lib/format';
import { useProgress } from '../lib/progress';
import './Syllabus.css';

const isRequired = (v) => SECTIONS[0].kinds.includes(v.kind);

// Rough lengths for videos that aren't out yet: the average real length of the finished
// videos of the same kind (all finished videos if that kind has none yet), in seconds.
const finished = units.flatMap((u) => u.videos).filter((v) => v.available && v.duration);
const avg = (vs) => vs.reduce((s, v) => s + v.duration, 0) / vs.length;
const overall = finished.length ? avg(finished) : 600;
const estimate = {};
for (const v of finished) estimate[v.kind] ??= avg(finished.filter((f) => f.kind === v.kind));
const secondsOf = (v) => (v ? (v.available && v.duration ? v.duration : estimate[v.kind] ?? overall) : 0);
const isEstimate = (v) => v && !(v.available && v.duration);
const lenLabel = (v) => (isEstimate(v) ? `~${minutes(secondsOf(v))}` : minutes(secondsOf(v)));
function hoursMinutes(sec) {
  const m = Math.round(sec / 60), h = Math.floor(m / 60);
  return h ? `${h} h ${m % 60} min` : `${m} min`;
}

// A unit's labs: its lab pages where they exist, else the labs its planned guide videos cover.
function labsOf(u) {
  const pages = labsForUnit(u.number);
  if (pages.length) return pages.map((l) => ({ key: l.key, name: `${l.title}: ${l.subtitle}`, section: l.section, to: `/lab/${l.key}`, guide: guideOf(l) }));
  return u.videos.filter((v) => v.kind === 'lab').map((v) => ({ key: v.slug, name: v.title.replace(/\s*guide\b/i, ''), guide: v }));
}

export default function Syllabus() {
  const progress = useProgress();
  const all = units.flatMap((u) => u.videos.filter(isRequired));
  const ready = all.filter((v) => v.available);
  const watched = ready.filter((v) => progress[v.slug]?.watched).length;
  const labCount = units.reduce((n, u) => n + labsOf(u).length, 0);
  const courseSec = units.reduce((n, u) => n + u.videos.filter(isRequired).reduce((s, v) => s + secondsOf(v), 0) + labsOf(u).reduce((s, l) => s + secondsOf(l.guide), 0), 0);

  return (
    <div className="page syllabus">
      <header className="unit-head">
        <p className="eyebrow"><Icon name="book" size={14} /> Syllabus</p>
        <h1>Everything to do, in order</h1>
        <p className="lede">
          {units.length} units, {all.length} videos and {labCount} labs. Work down the list: in each unit, watch the videos in order (each one only uses ideas from
          the ones before it), then do its labs. Practice problems are extra and aren't listed here. Times with a ~ are rough: those videos
          aren't out yet, so the time is the average length of the finished videos of the same kind.
        </p>
        <p className="syl-stats">
          <span><strong>{watched}</strong> of {ready.length} ready videos watched</span>
          <span><strong>{all.length - ready.length}</strong> videos coming soon</span>
          <span>About <strong>{hoursMinutes(courseSec)}</strong> of video in all</span>
          <button className="btn btn--small" onClick={() => window.print()}><Icon name="download" size={14} /> Print or save as PDF</button>
        </p>
      </header>

      <section className="card syl-unit syl-start">
        <h2><span className="syl-num"><Icon name="flag" size={14} /></span><span className="syl-start-title">Before you start</span></h2>
        <ul className="syl-list">
          <li><span className="syl-bullet-lab"><Icon name="check" size={13} /></span><span><Link to="/start" className="text-link">Start here</Link>: set up your computer (install Python, open IDLE, make your lab folder). About 15 minutes.</span></li>
        </ul>
      </section>

      {units.map((u) => {
        const vids = u.videos.filter(isRequired);
        const labs = labsOf(u);
        const out = vids.filter((v) => v.available);
        const unitSec = vids.reduce((s, v) => s + secondsOf(v), 0) + labs.reduce((s, l) => s + secondsOf(l.guide), 0);
        const rough = vids.some(isEstimate) || labs.some((l) => l.guide && isEstimate(l.guide));
        return (
          <section key={u.number} className="card syl-unit">
            <h2>
              <span className="syl-num">{u.number}</span>
              <Link to={`/unit/${u.number}`}>Unit {u.number}: {u.title}</Link>
              <span className="syl-meta">{out.length ? `${out.filter((v) => progress[v.slug]?.watched).length}/${out.length} watched · ` : 'coming soon · '}{rough ? '~' : ''}{hoursMinutes(unitSec)} of video</span>
            </h2>

            <h3 className="syl-h c-concepts">Videos ({vids.length})</h3>
            <ol className="syl-list">
              {vids.map((v) => {
                const done = progress[v.slug]?.watched;
                const label = (
                  <>
                    <span className="syl-id">{v.id}</span>
                    <span className="syl-title">{v.title}</span>
                    {v.kind !== 'concept' && <span className="syl-kind">{KIND_LABEL[v.kind]}</span>}
                  </>
                );
                return (
                  <li key={v.slug} className={v.available ? '' : 'syl-soon'}>
                    <span className={`syl-box ${done ? 'syl-box--done' : ''}`} aria-label={done ? 'Watched' : 'Not watched yet'}>{done && <Icon name="check" size={11} />}</span>
                    {v.available ? <Link to={`/watch/${v.slug}`} className="syl-link">{label}</Link> : <span className="syl-link">{label}</span>}
                    <span className="syl-len" title={isEstimate(v) ? 'Rough time: this video is not out yet' : undefined}>{v.available ? lenLabel(v) : <>coming soon · {lenLabel(v)}</>}</span>
                  </li>
                );
              })}
            </ol>

            <h3 className="syl-h c-labs">Labs ({labs.length})</h3>
            <ul className="syl-list">
              {labs.map((l) => {
                const guided = l.guide?.available && progress[l.guide.slug]?.watched;
                return (
                  <li key={l.key} className={l.to ? '' : 'syl-soon'}>
                    <span className="syl-bullet-lab"><Icon name="flask" size={13} /></span>
                    {l.to ? <Link to={l.to} className="syl-link"><span className="syl-title">{l.name}</span></Link> : <span className="syl-link"><span className="syl-title">{l.name}</span></span>}
                    <span className="syl-len" title={l.guide && isEstimate(l.guide) ? 'Rough time: this guide is not out yet' : undefined}>
                      {l.to ? [l.section, guided ? 'guide watched' : l.guide && `${lenLabel(l.guide)} guide`].filter(Boolean).join(' · ') : <>coming soon · {lenLabel(l.guide)} guide</>}
                    </span>
                  </li>
                );
              })}
            </ul>
          </section>
        );
      })}
    </div>
  );
}
