// After the last concept video of a unit: two ways on, both to pages (not videos).
//   Practice: the unit's practice problems (optional)
//   Labs:     the unit's lab sheets, with their guides underneath
import { Link } from 'react-router-dom';
import Icon from './Icon';
import { labsForUnit } from '../lib/labs';
import { SECTIONS, findUnit } from '../lib/course';

/** True once every ready concept video of the unit is marked watched. */
export function conceptsDone(unitNumber, progress) {
  const u = findUnit(unitNumber);
  const concepts = (u?.videos || []).filter((v) => v.available && SECTIONS[0].kinds.includes(v.kind));
  return concepts.length > 0 && concepts.every((v) => progress[v.slug]?.watched);
}

export default function NextStepChoice({ unit, compact = false, title }) {
  const labs = labsForUnit(unit);
  return (
    <section className={`next-choice ${compact ? 'next-choice--compact' : ''}`}>
      <p className="eyebrow">{title || `Unit ${unit} concepts done: your next step`}</p>
      <div className="next-choice-grid">
        <Link to={`/unit/${unit}/practice`} className="next-choice-card next-choice-card--practice">
          <span className="next-choice-icon"><Icon name="puzzle" size={20} /></span>
          <span>
            <strong>Practise first</strong>
            <span>Small problems from warm-up to lab level, with nothing new. Optional.</span>
          </span>
          <Icon name="chevron" size={16} />
        </Link>
        <Link to={`/unit/${unit}/labs`} className="next-choice-card next-choice-card--labs">
          <span className="next-choice-icon"><Icon name="flask" size={20} /></span>
          <span>
            <strong>Solve the lab{labs.length === 1 ? '' : 's'}</strong>
            <span>{labs.length ? `${labs.map((l) => l.title).join(', ')}: the sheets, with the guide sections underneath.` : 'The lab sheets, with the guide sections underneath.'}</span>
          </span>
          <Icon name="chevron" size={16} />
        </Link>
      </div>
    </section>
  );
}
