import { fileURLToPath } from 'node:url';
import { renderPlan } from './render.mjs';
const post = { day: 'Demo', template: 'bento-board', accent: 'orange', cta: 'Find a teacher', search: { subject: 'Maths', cls: 'Class 10', area: 'Salt Lake' },
  copy: { plain: 'Find your', bold: 'teacher.', sub: 'Search by subject, class and area. Message on WhatsApp.' } };
const r = await renderPlan({ posts: [post] }, fileURLToPath(new URL('../out/demo-bento', import.meta.url)));
console.log(r[0].file); r[0].issues.forEach(i => console.log('  ' + i)); if (!r[0].issues.length) console.log('  gates clean'); else process.exit(1);
