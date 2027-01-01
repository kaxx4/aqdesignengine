import { C, subjectPalette, textOn } from '../tokens.mjs';
import { page, card, box, mascot, logoBar, handle, headline, ctaBar, frame, esc, sticker, DEFAULT_STYLE, ground } from '../kit.mjs';

// The subject pastel mosaic: the biggest colour source on the site. One tile for each subject the plan lists, which is
// each subject with live papers: up to four stack full width, more go two across.
export function render(post, W, H) {
  const S = post.style || DEFAULT_STYLE;
  const { a } = frame(post.accent), c = post.copy;
  const names = [...post.subjects], tiles = [];
  if (S.shuffle) { let t = (S.seed || 1) >>> 0; const rnd = () => { t += 0x6D2B79F5; let x = Math.imul(t ^ (t >>> 15), 1 | t); x ^= x + Math.imul(x ^ (x >>> 7), 61 | x); return ((x ^ (x >>> 14)) >>> 0) / 4294967296; }; for (let i = names.length - 1; i > 0; i--) { const j = Math.floor(rnd() * (i + 1)); [names[i], names[j]] = [names[j], names[i]]; } }
  const cols = names.length > 4 ? 2 : 1, rows = Math.ceil(names.length / cols), h = Math.min(300, (620 - 20 * (rows - 1)) / rows);
  const icon = cols === 2 ? 80 : Math.min(120, Math.round(h * .6)), type = cols === 2 ? 44 : 68;
  const at = i => { const wide = cols === 1 || (i === names.length - 1 && i % 2 === 0); return { x: 48 + (i % cols) * 502, y: 424 + Math.floor(i / cols) * (h + 20), w: wide ? 984 : 482 }; };
  names.forEach((n, i) => {
    const pal = subjectPalette(n), { x, y, w } = at(i), tx = 24 + icon + (cols === 2 ? 20 : 32);
    const count = post.subjectCounts && post.subjectCounts[n];
    tiles.push(card('tile-' + n, x, y, w, h, pal.tint, { r: 20, ring: S.ground !== 'bone', inner:
      `<div style="position:absolute;left:24px;top:${(h - icon) / 2}px;width:${icon}px;height:${icon}px;border-radius:16px;background:${pal.solid};color:${textOn(pal.solid)};display:flex;align-items:center;justify-content:center;font-size:${icon * .55}px;font-weight:800;letter-spacing:-.04em">${esc(n[0])}</div>
       <div data-fit="26" style="position:absolute;left:${tx}px;top:${(h - type - (count ? 38 : 0)) / 2}px;width:${w - tx - (cols === 2 ? 150 : 250)}px;height:${type + 4}px;font-size:${type}px;font-weight:700;letter-spacing:-.045em;color:${pal.text};line-height:1">${esc(n)}</div>
       ${count ? `<div style="position:absolute;left:${tx}px;top:${(h + type - 26) / 2}px;font-size:${cols === 2 ? 26 : 32}px;font-weight:500;color:${pal.meta}">${count} ${count === '1' ? 'paper' : 'papers'}</div>` : ''}` }));
  });
  const fi = Math.max(0, names.indexOf(post.featuredSubject)), spot = at(fi);
  const parts = [
    logoBar(48, 44),
    headline(48, 132, 984, c.plain, c.bold, 112),
    c.sub ? `<div class="a" data-tag="sub" data-fit="22" style="left:48px;top:374px;width:984px;height:44px;font-size:32px;font-weight:500;color:${C.prose};letter-spacing:-.02em">${esc(c.sub)}</div>` : '',
    ...tiles,
    sticker('stk', spot.x + spot.w - (cols === 2 ? 142 : 206), spot.y + h / 2 - (cols === 2 ? 18 : 24), 'start here', a, (fi % 2 ? -4 : 4) * S.stickerSign, cols === 2 ? 22 : 30),
    mascot('m1', S.kit.shapes[3], 874, 1100, 150, C.mintSolid, S.kit.moods[1], 6),
    ctaBar(1100, post.cta, a, { w: 800, variant: S.cta }),
    handle(52, 1254),
  ];
  return page(W, H, parts.join(''), ground(S, post.accent));
}
