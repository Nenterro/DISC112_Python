const sec = (t) => { const [h, m, s] = t.split(':'); return +h * 3600 + +m * 60 + +s; };
export function parseVtt(text) {
  return text.replace(/\r/g, '').split(/\n\n+/).flatMap((block) => {
    const lines = block.split('\n');
    const i = lines.findIndex((l) => l.includes('-->'));
    if (i < 0) return [];
    const [a, b] = lines[i].split('-->').map((x) => x.trim().split(' ')[0]);
    return [{ start: sec(a), end: sec(b), text: lines.slice(i + 1).join('\n').trim() }];
  });
}
