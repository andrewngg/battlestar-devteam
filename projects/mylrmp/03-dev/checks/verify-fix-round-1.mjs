// Static verification for the TC-001..TC-003 CR fix round 1 (B1, M1, m1, m2, a2).
// No build, no server, no install: parses/compiles SFCs with the delivery tree's own
// @vue/compiler-sfc and checks the CSS append against the pristine baseline.
import fs from 'node:fs';
import path from 'node:path';
import { createRequire } from 'node:module';

const delivery = process.argv[2];
const baseline = process.argv[3];
if (!delivery || !baseline) {
  console.error('usage: node verify-fix-round-1.mjs <delivery-root> <baseline-root>');
  process.exit(2);
}

const requireFromTree = createRequire(path.join(delivery, 'node_modules', 'noop.js'));
const sfc = requireFromTree('@vue/compiler-sfc');

let failures = 0;
const results = [];
function check(name, ok, detail = '') {
  results.push(`${ok ? 'PASS' : 'FAIL'}  ${name}${detail ? ` - ${detail}` : ''}`);
  if (!ok) failures += 1;
}

// ---- 1. SFC compile: the two files edited this round + the untouched DOM reference ----
const vueFiles = [
  'resources/js/Layouts/IndustriLayout.vue',
  'resources/js/Pages/Industri/PilihSyarikat.vue',
  'resources/js/Pages/Officer/Dashboard.vue',
];
for (const rel of vueFiles) {
  const filename = path.join(delivery, rel);
  const source = fs.readFileSync(filename, 'utf8');
  const { descriptor, errors } = sfc.parse(source, { filename });
  const errs = [...errors];
  let script = null;
  try {
    script = descriptor.scriptSetup ? sfc.compileScript(descriptor, { id: 'fixround1' }) : null;
  } catch (e) {
    errs.push(e);
  }
  const tpl = descriptor.template
    ? sfc.compileTemplate({
        id: 'fixround1',
        filename,
        source: descriptor.template.content,
        compilerOptions: { bindingMetadata: script ? script.bindings : undefined },
      })
    : { errors: [new Error('no <template>')] };
  errs.push(...(tpl.errors || []));
  for (const style of descriptor.styles) {
    const out = sfc.compileStyle({
      id: 'data-v-fixround1',
      filename,
      source: style.content,
      scoped: style.scoped,
    });
    errs.push(...(out.errors || []));
  }
  check(
    `SFC compile ${rel}`,
    errs.length === 0,
    `parse=0 template=${(tpl.errors || []).length} styleErrors=${errs.length} blocks(template/scriptSetup/style)=${descriptor.template ? 1 : 0}/${descriptor.scriptSetup ? 1 : 0}/${descriptor.styles.length}`,
  );
}

// ---- 2. B1 selector: new present, old gone ----
const layout = fs.readFileSync(path.join(delivery, 'resources/js/Layouts/IndustriLayout.vue'), 'utf8');
check(
  'B1 new selector present',
  layout.includes('.portal-shell.industri-shell .kpi-row .kpi.kpi-utama {'),
  '.portal-shell.industri-shell .kpi-row .kpi.kpi-utama',
);
check(
  'B1 old (0,3,0) selector gone',
  !layout.includes('.industri-shell .kpi.kpi-utama {'),
  'no `.industri-shell .kpi.kpi-utama {` rule',
);

// ---- 3. Specificity computation ----
function specificity(selector) {
  let a = 0;
  let b = 0;
  let c = 0;
  let s = selector;
  s = s.replace(/:is\(([^()]*)\)/g, (_m, inner) => {
    const best = inner
      .split(',')
      .map((part) => specificity(part.trim()))
      .sort(compare)[inner.split(',').length - 1];
    a += best[0];
    b += best[1];
    c += best[2];
    return '';
  });
  a += (s.match(/#[\w-]+/g) || []).length;
  b += (s.match(/\.[\w-]+/g) || []).length;
  b += (s.match(/\[[^\]]*\]/g) || []).length;
  b += (s.match(/(?<!:):(?!:)[\w-]+(?!\()/g) || []).length;
  const withoutSimple = s.replace(/#[\w-]+|\.[\w-]+|\[[^\]]*\]|::?[\w-]+(\([^()]*\))?/g, ' ');
  c += (withoutSimple.match(/\b[a-zA-Z][\w-]*\b/g) || []).length;
  return [a, b, c];
}
function compare(x, y) {
  for (let i = 0; i < 3; i += 1) if (x[i] !== y[i]) return x[i] - y[i];
  return 0;
}
const fixedSelector = '.portal-shell.industri-shell .kpi-row .kpi.kpi-utama';
const appCssSelector = '.portal-shell:is(.pegawai-shell, .industri-shell) .kpi-row .kpi';
const oldSelector = '.industri-shell .kpi.kpi-utama';
const fixedSpec = specificity(fixedSelector);
const appCssSpec = specificity(appCssSelector);
const oldSpec = specificity(oldSelector);
const fmt = (t) => `(${t.join(',')})`;
check(
  'B1 specificity beats app.css:7876',
  compare(fixedSpec, appCssSpec) > 0 && compare(oldSpec, appCssSpec) < 0,
  `new ${fmt(fixedSpec)} > app.css:7876 ${fmt(appCssSpec)} > old ${fmt(oldSpec)}`,
);

// ---- 4. M1 four rules in app.css ----
const css = fs.readFileSync(path.join(delivery, 'resources/css/app.css'), 'utf8');
const requiredCss = [
  ['.rvp-tile { padding: 16px; }', 'tile padding 16px'],
  ['.rvp-tile .tile-stat:nth-child(1) .tile-stat-n { font-size: 28px; }', 'primary figure 28px'],
  ['.rvp-tile .tile-stat:nth-child(2) .tile-stat-n { font-size: 16px; font-weight: 500; }', 'secondary figure 16px/500'],
  ['font-size: 12px; letter-spacing: .04em; text-transform: uppercase;', 'labels 12px caps'],
];
for (const [needle, label] of requiredCss) {
  check(`M1 rule present: ${label}`, css.includes(needle), needle);
}
check(
  'M1 label rule is inside the .rvp-* banner',
  /\.rvp-tile \.tile-stat-lbl \{[^}]*font-size: 12px;[^}]*letter-spacing: \.04em;[^}]*text-transform: uppercase;/.test(css),
);

// ---- 5. app.css is a pure append ----
const baseCss = fs.readFileSync(path.join(baseline, 'resources/css/app.css'));
const delCss = fs.readFileSync(path.join(delivery, 'resources/css/app.css'));
const prefixEqual = delCss.length > baseCss.length && delCss.subarray(0, baseCss.length).equals(baseCss);
check(
  'app.css pure append',
  prefixEqual,
  `baseline ${baseCss.length}B is an exact prefix of delivery ${delCss.length}B (+${delCss.length - baseCss.length}B)`,
);

// ---- 6. PilihSyarikat fixes ----
const picker = fs.readFileSync(path.join(delivery, 'resources/js/Pages/Industri/PilihSyarikat.vue'), 'utf8');
check('m1 footer v-if="syarikat.length"', picker.includes('<p v-if="syarikat.length" class="ej-meta pl-lain">'));
check('m2 berdaftar (not terdaftar)', picker.includes('Anda belum berdaftar') && !picker.includes('terdaftar'));
check('a2 animation: none', picker.includes('@media (prefers-reduced-motion: reduce)') && picker.includes('.pl-spinner { animation: none; }'));
check('a2 no long-duration fallback', !picker.includes('animation-duration: 2.4s'));

console.log(results.join('\n'));
console.log(`\n${failures === 0 ? 'ALL FIX-ROUND-1 CHECKS PASSED' : `${failures} CHECK(S) FAILED`}`);
process.exit(failures === 0 ? 0 : 1);
