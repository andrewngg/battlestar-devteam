// Rev 5 - Vue SFC compile gate (@vue/compiler-sfc 3.5.40) on the ROUND-6 delivery bytes, re-run 2026-12-08
const fs = require('fs');
const path = require('path');
const sfc = require('C:/Users/Admin/work/mylrmp2/node_modules/@vue/compiler-sfc');
const D = 'C:/Users/Admin/Downloads/mylrmp2-irfan_dev/mylrmp2-irfan_dev';
const files = [
  'resources/js/Layouts/IndustriLayout.vue',
  'resources/js/Layouts/OfficerLayout.vue',
  'resources/js/Pages/Industri/Dashboard.vue',
  'resources/js/Pages/Industri/PilihSyarikat.vue',
  'resources/js/Pages/Officer/Dashboard.vue',
];
console.log('@vue/compiler-sfc ' + require('C:/Users/Admin/work/mylrmp2/node_modules/@vue/compiler-sfc/package.json').version);
let pass = 0;
for (const f of files) {
  const src = fs.readFileSync(path.join(D, f), 'utf8');
  const id = f.replace(/[^a-z0-9]/gi, '');
  const r = [];
  let ok = true;
  try {
    const { descriptor, errors } = sfc.parse(src, { filename: f });
    ok = ok && errors.length === 0; r.push('parse ' + (errors.length ? 'ERR:' + errors[0].message : 'ok') + ' (script:' + !!descriptor.script + ' setup:' + !!descriptor.scriptSetup + ' template:' + !!descriptor.template + ' styles:' + descriptor.styles.length + ')');
    if (descriptor.script || descriptor.scriptSetup) {
      try { sfc.compileScript(descriptor, { id }); r.push('script ok'); }
      catch (e) { ok = false; r.push('script ERR: ' + e.message); }
    } else r.push('script n/a');
    try {
      const t = sfc.compileTemplate({ source: descriptor.template.content, filename: f, id, compilerOptions: { expressionPlugins: ['typescript'] } });
      if (t.errors && t.errors.length) { ok = false; r.push('template ERR: ' + t.errors[0]); } else r.push('template ok');
    } catch (e) { ok = false; r.push('template ERR: ' + e.message); }
    for (const s of descriptor.styles) {
      try {
        const c = sfc.compileStyle({ source: s.content, filename: f, id, scoped: !!s.scoped });
        if (c.errors && c.errors.length) { ok = false; r.push('style ERR: ' + c.errors[0].message); }
        else r.push('style ok' + (s.scoped ? ' (scoped)' : '') + ' bytes=' + s.content.length);
      } catch (e) { ok = false; r.push('style ERR: ' + e.message); }
    }
  } catch (e) { ok = false; r.push('PARSE THROW: ' + e.message); }
  if (ok) pass++;
  console.log((ok ? 'PASS ' : 'FAIL ') + f.padEnd(48) + ' | ' + r.join(' | '));
}
console.log('RESULT: ' + pass + '/' + files.length + ' SFC compile ' + (pass === files.length ? 'PASS' : 'FAIL'));
process.exit(pass === files.length ? 0 : 1);
