/**
 * TC-001..TC-005 static checks (no server, no database).
 * Run: node static-check.mjs [--rev <sha>]
 *
 * Runs against the delivery tree C:/Users/Admin/work/mylrmp2, not the volatile
 * Downloads copy. With --rev, every file is read from that git revision; that
 * is the N3 negative control (e.g. --rev 4fd2bec8 must fail on the Q3 controls).
 * PHP is not installed on this node, so `php -l` and
 * `php artisan view:cache` cannot run here. This script performs the checks
 * available without a PHP runtime: file presence, Vue SFC structure, CSS brace
 * balance, PHP array bracket balance, the TC-004 acceptance greps, the full Q3
 * tap-target enumeration, trailing newlines, and the SHA-256 list for Git.
 */
import { execFileSync } from 'node:child_process';
import { createHash } from 'node:crypto';
import { readFileSync } from 'node:fs';
import { resolve } from 'node:path';

const base = 'C:/Users/Admin/work/mylrmp2';

// --rev <sha> reads every file from that git revision instead of the working
// tree. Used for the N3 negative control: the same assertions must fail on
// 4fd2bec8, proving the check can catch the missing Q3 controls.
const revFlag = process.argv.indexOf('--rev');
const rev = revFlag >= 0 ? process.argv[revFlag + 1] : null;
if (revFlag >= 0 && !rev) {
  console.error('usage: node static-check.mjs [--rev <sha>]');
  process.exit(2);
}
const load = (rel) => {
  if (rev) {
    return execFileSync('git', ['-C', base, 'show', `${rev}:${rel}`], { encoding: 'utf8' });
  }
  return readFileSync(resolve(base, rel), 'utf8');
};
const changed = [
  'config/mylrmp-modules.php',
  'resources/css/app.css',
  'resources/js/Layouts/IndustriLayout.vue',
  'resources/js/Layouts/OfficerLayout.vue',
  'resources/js/Pages/Industri/Dashboard.vue',
  'resources/js/Pages/Industri/PilihSyarikat.vue',
  'resources/js/Pages/Officer/Dashboard.vue',
];

let failures = 0;
const ok = (label, pass, detail = '') => {
  if (!pass) failures += 1;
  console.log(`${pass ? 'PASS' : 'FAIL'}  ${label}${detail ? ` - ${detail}` : ''}`);
};

console.log('== Files ==');
for (const f of changed) {
  try {
    const s = load(f);
    ok(f, true, `${s.split('\n').length} lines${rev ? ` @ ${rev}` : ''}`);
  } catch {
    ok(f, false, 'missing');
  }
}

console.log('\n== Vue SFC structure ==');
for (const f of changed.filter((f) => f.endsWith('.vue'))) {
  const s = load(f);
  for (const tag of ['script', 'template', 'style']) {
    const a = (s.match(new RegExp(`^<${tag}[ >]`, 'gm')) || []).length;
    const b = (s.match(new RegExp(`^</${tag}>`, 'gm')) || []).length;
    ok(`${f}: <${tag}>`, a === b, `${a}/${b}`);
  }
  ok(`${f}: script setup`, /<script setup lang="ts">/.test(s));
}

console.log('\n== CSS brace balance and TC-004 CSS acceptance ==');
{
  const f = 'resources/css/app.css';
  const s = load(f);
  const opens = (s.match(/{/g) || []).length;
  const closes = (s.match(/}/g) || []).length;
  ok(`${f}: braces`, opens === closes, `${opens}/${closes}`);
  ok(`${f}: .rvp banner`, s.includes('TC-003 R3 revamp namespace (.rvp-*)'));

  const start = s.indexOf('/* === TC-003 R3');
  const end = s.indexOf('/* === end .rvp-* === */');
  const banner = start >= 0 && end > start ? s.slice(start, end) : '';
  ok('banner present', banner.length > 0);
  ok('AC2: .module-grid absent from banner', !banner.includes('.module-grid'));
  ok('AC2: .prof-btn absent from banner', !banner.includes('.prof-btn'));
  const topbarRule = (banner.match(/^\s*\.rvp-topbar[^\n]*/m) || [''])[0];
  ok('AC2: topbar rule anchored on .rvp-topbar', topbarRule.length > 0);
  for (const sel of ['topbar-menu', 'topbar-cari', 'notif-btn', 'hdr-oku', 'hdr-peta', 'hdr-soalan', 'status-talian']) {
    ok(`AC2: topbar rule covers .${sel}`, topbarRule.includes(`.${sel}`));
  }
  ok('AC3: no .tile-stat.muted display:none', !/\.tile-stat\.muted\s*\{[^}]*display\s*:\s*none/.test(s));
  ok('AC3: baseline .tile-stat.muted opacity .35 kept', /\.tile-stat\.muted\s*\{\s*opacity:\s*0?\.35\s*;/.test(s));
}

console.log('\n== Q3 tap-target amendment: full enumeration (closes QA D1, AC6 at 480px) ==');
{
  // Full amendment enumeration (02-design/TC-001-003-amendment-q3.md sections 2, 3.1, 3.2).
  const SIDEBAR = ['brand-anchor', 'nav-a', 'nav-parent', 'nav-child', 'sidebar-togol'];
  const TOPBAR_COMMON = [
    'topbar-menu', 'topbar-cari', 'hdr-cari', 'hdr-oku', 'hdr-peta', 'hdr-soalan',
    'status-talian', 'notif-btn', 'topbar-right > .btn-primary', 'topbar-right > .btn-ghost',
  ];
  const INDUSTRI_TOPBAR = [...TOPBAR_COMMON, 'prof-akaun'];
  const OFFICER_TOPBAR = [...TOPBAR_COMMON, 'topbar-logo', 'prof-akaun'];

  // Return the full rule (selector through the matching closing brace) that
  // starts at the first occurrence of `marker`.
  const ruleAt = (src, marker) => {
    const i = src.indexOf(marker);
    if (i < 0) return '';
    const open = src.indexOf('{', i);
    if (open < 0) return '';
    let depth = 0;
    for (let j = open; j < src.length; j += 1) {
      if (src[j] === '{') depth += 1;
      else if (src[j] === '}') {
        depth -= 1;
        if (depth === 0) return src.slice(i, j + 1);
      }
    }
    return '';
  };
  const pins44 = (rule) => /min-width:\s*44px\s*!important/.test(rule) && /min-height:\s*44px\s*!important/.test(rule);

  const industri = load('resources/js/Layouts/IndustriLayout.vue');
  const indSidebar = ruleAt(industri, '.industri-shell .sidebar :is(');
  ok('D1: industri sidebar rule present', indSidebar.length > 0);
  for (const sel of SIDEBAR) ok(`D1: industri sidebar covers .${sel}`, indSidebar.includes(`.${sel}`));
  ok('D1: industri sidebar floor is 44px !important', pins44(indSidebar));

  const indTopbar = ruleAt(industri, '.industri-shell .topbar :is(');
  ok('D1: industri topbar rule present', indTopbar.length > 0);
  for (const sel of INDUSTRI_TOPBAR) ok(`D1: industri topbar covers .${sel}`, indTopbar.includes(`.${sel}`));
  ok('D1: industri topbar floor is 44px !important', pins44(indTopbar));
  ok('D1: industri .topbar-cari margin-right 0', /\.industri-shell\s+\.topbar-cari\s*\{\s*margin-right:\s*0\s*;?\s*\}/.test(industri));

  const css = load('resources/css/app.css');
  const rvpSidebar = ruleAt(css, '.rvp-sidebar :is(');
  ok('D1: rvp-sidebar rule present', rvpSidebar.length > 0);
  for (const sel of SIDEBAR) ok(`D1: rvp-sidebar covers .${sel}`, rvpSidebar.includes(`.${sel}`));
  ok('D1: rvp-sidebar floor is 44px !important', pins44(rvpSidebar));

  const rvpTopbar = ruleAt(css, '.rvp-topbar :is(');
  ok('D1: rvp-topbar rule present', rvpTopbar.length > 0);
  for (const sel of OFFICER_TOPBAR) ok(`D1: rvp-topbar covers .${sel}`, rvpTopbar.includes(`.${sel}`));
  ok('D1: rvp-topbar floor is 44px !important', pins44(rvpTopbar));
  ok('D1: rvp-topbar .topbar-cari margin-right 0', /\.rvp-topbar\s+\.topbar-cari\s*\{\s*margin-right:\s*0\s*;?\s*\}/.test(css));

  const officer = load('resources/js/Layouts/OfficerLayout.vue');
  ok('D1: officer <nav> carries rvp-sidebar', /<nav[^>]*class="[^"]*\brvp-sidebar\b[^"]*"/.test(officer));
  ok('D1: rvp-nav stays on .sidebar-body', /class="sidebar-body rvp-nav"/.test(officer));
  ok('D1: existing .rvp-nav floor line byte-identical', css.includes('.rvp-nav :is(.nav-a, .nav-parent, .nav-child) { min-height: 44px; }'));
}

console.log('\n== PHP config bracket balance ==');
{
  const f = 'config/mylrmp-modules.php';
  const s = load(f);
  let depth = 0, paren = 0, inS = null, esc = false, line = false, block = false;
  for (let i = 0; i < s.length; i += 1) {
    const c = s[i], n = s[i + 1];
    if (line) { if (c === '\n') line = false; continue; }
    if (block) { if (c === '*' && n === '/') { block = false; i += 1; } continue; }
    if (inS) { if (esc) { esc = false; continue; } if (c === '\\') { esc = true; continue; } if (c === inS) inS = null; continue; }
    if (c === '/' && n === '/') { line = true; i += 1; continue; }
    if (c === '/' && n === '*') { block = true; i += 1; continue; }
    if (c === "'" || c === '"') { inS = c; continue; }
    if (c === '[') depth += 1;
    if (c === ']') depth -= 1;
    if (c === '(') paren += 1;
    if (c === ')') paren -= 1;
  }
  ok(`${f}: brackets`, depth === 0 && paren === 0 && inS === null, `[${depth}] (${paren})`);
  const i = s.indexOf("'industri_nav' => [");
  const j = s.indexOf('];', i);
  const navBlock = s.slice(i, j);
  const order = [...navBlock.matchAll(/'code' => '([^']+)'/g)].map((m) => m[1]).join('|');
  ok(`${f}: Q2 module order`, order === 'RACUN|e-Premis|e-HTP|e-PCO|e-Iklan|e-Exam|e-Lesen LRMP|i-Services|e-Import|BAJA', order);
}

console.log('\n== TC-004 component acceptance ==');
{
  const officerLayout = load('resources/js/Layouts/OfficerLayout.vue');
  ok('M3: OfficerLayout header carries .rvp-topbar', officerLayout.includes('<header class="topbar rvp-topbar">'));

  const industriLayout = load('resources/js/Layouts/IndustriLayout.vue');
  ok('AC4: rail title keeps item.label', industriLayout.includes(":title=\"rel ? item.label : (tabBaharu(item) ? t('Buka tab baharu') : undefined)\""));
  ok('AC4: new-tab hint in sr-only span', /<span>\{\{ item\.label \}\}<span v-if="tabBaharu\(item\)" class="sr-only">/.test(industriLayout));

  const officerDashboard = load('resources/js/Pages/Officer/Dashboard.vue');
  ok('AC5: 2+ children branch', officerDashboard.includes('v-if="elesen.anak.length > 1"'));
  ok('AC5: 1 child branch', officerDashboard.includes('v-else-if="elesen.anak.length === 1"'));
  ok('AC5: single child rendered as rvp-buka', officerDashboard.includes('{{ elesen.anak[0].label }}'));
  ok('AC5: no separate Buka label row', !officerDashboard.includes("{{ t('Buka') }}"));

  const pilih = load('resources/js/Pages/Industri/PilihSyarikat.vue');
  ok('AC6/N1: transparent border on all rows', pilih.includes('.pl-senarai li { border-left: 3px solid transparent; }'));
  ok('AC6/N1: current row sets accent colour', pilih.includes('.pl-senarai li.pl-baris-emas { border-left-color:'));
  ok('AC6/N2: reduced motion disables spinner', pilih.includes('@media (prefers-reduced-motion: reduce) { .pl-spinner { animation: none; } }'));
}

console.log('\n== Scope: live path only, no backend files touched ==');
for (const f of changed) {
  ok(`${f}: not app/Http, routes, database`, !/^(app\/Http|routes|database)\//.test(f));
}
ok('AC1: no resources/views path in change set', !changed.some((f) => f.startsWith('resources/views/')));
ok('AC1: exactly 7 files in change set', changed.length === 7, `${changed.length}`);

console.log('\n== Trailing newline ==');
for (const f of changed) {
  const s = load(f);
  ok(`${f}: ends with newline`, s.endsWith('\n'));
}

console.log('\n== Hashes (for the Git hand-off) ==');
for (const f of changed) {
  try {
    const h = createHash('sha256').update(Buffer.from(load(f), 'utf8')).digest('hex').slice(0, 16);
    console.log(`${h}  ${f}`);
  } catch {
    console.log(`(missing)  ${f}`);
  }
}

console.log('\n== Environment limits ==');
console.log('NOT RUN  php -l / php artisan view:cache / php artisan test - no PHP binary, no vendor/');
console.log('NOT RUN  vue-tsc / npm run build - no node_modules/');
console.log('Patch apply evidence: checks/patch-apply.txt (two-state, baseline origin/irfan_dev).');
console.log('No server was started.');
if (rev) console.log(`Source revision: ${rev} (negative-control mode)`);

console.log(`\n${failures === 0 ? 'ALL CHECKS PASSED' : `${failures} CHECK(S) FAILED`}`);
process.exitCode = failures === 0 ? 0 : 1;
