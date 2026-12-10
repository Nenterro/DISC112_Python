import { Link } from 'react-router-dom';
import Icon from './Icon';
import Md from '../lib/Md';
import { minutes } from '../lib/format';
import { sectionOf } from '../lib/course';
import { useCheckins, useProgress } from '../lib/progress';
import { scoreFor } from '../lib/checkins';

export default function VideoRow({ video, compact = false, active = false }) {
  const progress = useProgress()[video.slug];
  const results = useCheckins()[video.slug];
  const score = video.checkins?.length ? scoreFor(video.checkins, results) : null;
  const section = sectionOf(video).key;
  const pct = progress?.watched ? 100 : progress?.duration ? Math.round((progress.position / progress.duration) * 100) : 0;

  const body = (
    <>
      <span className={`pill pill--${section}`}>{video.id}</span>
      <span className="row-main">
        <span className="row-title">{video.title}</span>
        {!compact && video.teaches && <span className="row-teaches"><Md text={video.teaches} /></span>}
        <span className="row-meta">
          {video.available ? (
            <>
              {minutes(video.duration)}
              {video.chapters?.length > 1 && <> · {video.chapters.length} chapters</>}
              {video.draft && <span className="tag">draft render</span>}
              {score && !compact && (
                <span className={`ci-chip ${score.answered ? (score.right === score.answered ? 'ci-chip--ok' : '') : 'ci-chip--none'}`} title="Check-in questions in this video">
                  {score.answered ? `Check-ins ${score.right}/${score.total} right` : `${score.total} check-in questions`}
                </span>
              )}
            </>
          ) : 'Coming soon'}
        </span>
        {video.available && pct > 0 && pct < 100 && <span className="row-progress"><span style={{ width: `${pct}%` }} /></span>}
      </span>
      <span className="row-status">
        {!video.available ? <Icon name="lock" size={18} />
          : progress?.watched ? <span className="done"><Icon name="check" size={16} /></span>
          : <Icon name="chevron" size={18} />}
      </span>
    </>
  );

  const cls = `vrow ${compact ? 'vrow--compact' : ''} ${active ? 'vrow--active' : ''} ${video.available ? '' : 'vrow--soon'}`;
  return video.available
    ? <Link to={`/watch/${video.slug}`} className={cls}>{body}</Link>
    : <div className={cls} aria-disabled="true">{body}</div>;
}
