import course from '../generated/course.json';

export const MEDIA_BASE = (import.meta.env.VITE_MEDIA_BASE || '/media').replace(/\/$/, '');
export const videoSrc = (v) => `${MEDIA_BASE}/${encodeURIComponent(v.file || `${v.slug}.mp4`)}`;
export const captionsSrc = (v) => `/captions/${v.slug}.vtt`;

// The three groups inside each unit (instructor decision, 2026-12-10):
// Concepts (required) = concept, P pattern and D debugging videos plus the lab routine L<n>.0;
// Practice (optional) = practice-problem videos, no new ideas; Lab guides = L<n>a, L<n>b, ...
export const SECTIONS = [
  { key: 'concepts', label: 'Concepts', kinds: ['concept', 'debugging', 'pattern', 'routine'] },
  { key: 'practice', label: 'Practice', kinds: ['practice'] },
  { key: 'labs', label: 'Lab guides', kinds: ['lab'] },
];
export const sectionOf = (v) => SECTIONS.find((s) => s.kinds.includes(v.kind));

export const KIND_LABEL = { concept: 'Concept', debugging: 'Debugging', pattern: 'Pattern', routine: 'Lab routine', practice: 'Practice', lab: 'Lab guide' };

export { course };
export const units = course.units;
export const allVideos = units.flatMap((u) => u.videos.map((v) => ({ ...v, unit: u.number })));
export const findVideo = (slug) => allVideos.find((v) => v.slug === slug);
export const findUnit = (n) => units.find((u) => u.number === Number(n));
