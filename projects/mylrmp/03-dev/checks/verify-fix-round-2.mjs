// Static verification for the TC-001..TC-004 fix round 2
// (revert the unrequested TC-001 KPI overrides + the dead .rvp-tile-link-kaki rule).
// No build, no server, no install: parses/compiles the SFC with the delivery tree's
// own @vue/compiler-sfc and checks the CSS append against the pristine baseline.
import fs from 'node:fs';
import path from 'node:path';
import { createRequire } from 'node:module';

const delivery = process.argv[2];
const baseline = process.argv[3];
if (!delivery || !baseline) {
  console.error('usage: node verify-fix-round-2.mjs <delivery-root> <baseline-root>');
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

// ---- 1. SFC compile of the edited layout ----
const layoutRel = 'resources/js/Layouts/IndustriLayout.vue';
const layoutPath = path.join(delivery, layoutRel);
const layout = fs.readFileSync(layoutPath, 'utf8');
const { descriptor, errors } = sfc.parse(layout, { filename: layoutPath });
const errs = [...errors];
let script = null;
try {
  script = descriptor.scriptSetup ? sfc.compileScript(descriptor, { id: 'fixround2' }) : null;
} catch (e) {
  errs.push(e);
}
const tpl = descriptor.template
  ? sfc.compileTemplate({
      id: 'fixround2',
      filename: layoutPath,
      source: descriptor.template.content,
      compilerOptions: { bindingMetadata: script ? script.bindings : undefined },
    })
  : { errors: [new Error('no <template>')] };
errs.push(...(tpl.errors || []));
for (const style of descriptor.styles) {
  const out = sfc.compileStyle({
    id: 'data-v-fixround2',
    filename: layoutPath,
    source: style.content,
    scoped: style.scoped,
  });
  errs.push(...(out.errors || []));
}
check(
  `SFC compile ${layoutRel}`,
  errs.length === 0,
  `parse=0 template=${(tpl.errors || []).length} styleErrors=${errs.length} blocks(template/scriptSetup/style)=${descriptor.template ? 1 : 0}/${descriptor.scriptSetup ? 1 : 0}/${descriptor.styles.length}`,
);

// ---- 2. The five unrequested rules are gone; the kept block is intact ----
const deleted = [
  '.industri-shell .kpi-row .kpi { background: #fff;',
  '.industri-shell .kpi.accent-blue, .industri-shell .kpi.accent-brand, .industri-shell .kpi.accent-red {',
  '.industri-shell .kpi-val.v-blue  { color: var(--el-pautan); }',
  '.industri-shell .kpi-val.v-brand { color: var(--el-biru-gelap); }',
  '.industri-shell .kpi.accent-brand .kpi-lbl::before { background: var(--el-biru-gelap); }',
];
for (const needle of deleted) {
  check(`deleted rule absent: ${needle}`, !layout.includes(needle));
}
const removedDeclarations = [
  'background: #fff; border: 1px solid var(--el-garis); border-radius: 10px;',
  'background: #fff; border-color: var(--el-garis);',
];
for (const needle of removedDeclarations) {
  check(`deleted declaration absent: ${needle}`, !layout.includes(needle));
}
const kept = [
  '.industri-shell .kpi-lbl { display: flex; align-items: center; gap: 8px; flex-wrap: wrap; }',
  '.industri-shell .kpi-chip {',
  '.industri-shell .kpi-pautan {',
  '.industri-shell .kpi-pautan:hover {',
  '.industri-shell .kpi-pautan:focus-visible {',
  '.portal-shell.industri-shell .kpi-row .kpi.kpi-utama {',
  'border-top: 3px solid var(--el-biru);',
  'box-shadow: 0 6px 16px -8px',
  '.industri-shell .nav-luar {',
  '@media (max-width: 480px) {',
  '.industri-shell .kpi-val { font-size: 32px; margin-bottom: 8px; }',
];
for (const needle of kept) {
  check(`kept rule present: ${needle}`, layout.includes(needle));
}

// ---- 3. app.css: the dead rule is gone, the M1 rules stay ----
const css = fs.readFileSync(path.join(delivery, 'resources/css/app.css'), 'utf8');
check('dead rule absent: rvp-tile-link-kaki', !css.includes('rvp-tile-link-kaki'));
const keptCss = [
  ['.rvp-tile { padding: 16px; }', 'tile padding 16px'],
  ['.rvp-tile .tile-stat { min-height: 64px;', 'tile-stat min-height'],
  ['.rvp-tile .tile-stat:nth-child(1) .tile-stat-n { font-size: 28px; }', 'primary figure 28px'],
  ['.rvp-tile .tile-stat:nth-child(2) .tile-stat-n { font-size: 16px; font-weight: 500; }', 'secondary figure 16px/500'],
  ['font-size: 12px; letter-spacing: .04em; text-transform: uppercase;', 'labels 12px caps'],
  ['.rvp-buka { display: inline-flex;', '.rvp-buka kept'],
];
for (const [needle, label] of keptCss) {
  check(`kept CSS rule: ${label}`, css.includes(needle));
}

// ---- 4. app.css stays a pure append over the baseline ----
const baseCss = fs.readFileSync(path.join(baseline, 'resources/css/app.css'));
const delCss = fs.readFileSync(path.join(delivery, 'resources/css/app.css'));
const prefixEqual = delCss.length > baseCss.length && delCss.subarray(0, baseCss.length).equals(baseCss);
check(
  'app.css pure append',
  prefixEqual,
  `baseline ${baseCss.length}B is an exact prefix of delivery ${delCss.length}B (+${delCss.length - baseCss.length}B)`,
);

console.log(results.join('\n'));
console.log(`\n${failures === 0 ? 'ALL FIX-ROUND-2 CHECKS PASSED' : `${failures} CHECK(S) FAILED`}`);
process.exit(failures === 0 ? 0 : 1);
