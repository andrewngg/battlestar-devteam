/**
 * TC-001..TC-003 GUI revamp - static self-check (no server, no npm, no php).
 * Usage: node static-check-tc001-003.mjs <target-codebase-root>
 */
import fs from 'node:fs';
import path from 'node:path';

const base = process.argv[2];
if (!base) {
    console.error('usage: node static-check-tc001-003.mjs <target-codebase-root>');
    process.exit(2);
}

const read = (rel) => fs.readFileSync(path.join(base, rel), 'utf8');
let failed = 0;
const check = (ok, label, detail = '') => {
    console.log(`${ok ? 'PASS' : 'FAIL'} ${label}${detail ? ' - ' + detail : ''}`);
    if (!ok) failed++;
};
const count = (text, re) => (text.match(re) || []).length;

const vues = [
    'resources/js/Pages/Industri/Dashboard.vue',
    'resources/js/Layouts/IndustriLayout.vue',
    'resources/js/Pages/Industri/PilihSyarikat.vue',
    'resources/js/Layouts/OfficerLayout.vue',
    'resources/js/Pages/Officer/Dashboard.vue',
];

for (const rel of vues) {
    const s = read(rel);
    const tOpen = count(s, /^<template>\s*$/gm);
    const tClose = count(s, /^<\/template>\s*$/gm);
    const sOpen = count(s, /^<script\b/gm);
    const sClose = count(s, /^<\/script>\s*$/gm);
    const stOpen = count(s, /^<style\b/gm);
    const stClose = count(s, /^<\/style>\s*$/gm);
    const braces = count(s, /{/g) - count(s, /}/g);
    check(
        tOpen === 1 && tClose === 1 && sOpen === 1 && sClose === 1 && stOpen === stClose && stOpen <= 1 && braces === 0,
        `SFC structure ${rel}`,
        `template ${tOpen}/${tClose}, script ${sOpen}/${sClose}, style ${stOpen}/${stClose}, braces ${braces}`,
    );
}

const css = read('resources/css/app.css');
check(count(css, /{/g) === count(css, /}/g), 'CSS brace balance resources/css/app.css', String(count(css, /{/g) - count(css, /}/g)));

const expectedClassCounts = [
    ['resources/js/Pages/Industri/Dashboard.vue', 'kpi-utama', 1],
    ['resources/js/Pages/Industri/Dashboard.vue', 'kpi-chip', 1],
    ['resources/js/Pages/Industri/Dashboard.vue', 'kpi-pautan', 1],
    ['resources/js/Layouts/IndustriLayout.vue', 'TC-001 revamp - additive', 1],
    ['resources/js/Layouts/IndustriLayout.vue', 'kpi.kpi-utama', 2],
    ['resources/js/Pages/Industri/PilihSyarikat.vue', 'pl-baris-emas', 2],
    ['resources/js/Pages/Industri/PilihSyarikat.vue', 'pl-spinner', 3],
    ['resources/js/Pages/Industri/PilihSyarikat.vue', 'Tiada syarikat dalam senarai', 1],
    ['resources/js/Layouts/OfficerLayout.vue', 'rvp-nav-group', 3],
    ['resources/js/Layouts/OfficerLayout.vue', 'rvp-nav-item', 6],
    ['resources/js/Pages/Officer/Dashboard.vue', 'rvp-tile', 2],
    ['resources/js/Pages/Officer/Dashboard.vue', 'rvp-tile-link', 1],
    ['resources/js/Pages/Officer/Dashboard.vue', 'rvp-lewat', 1],
    ['resources/css/app.css', 'TC-003 revamp: .rvp-* namespace', 1],
];
for (const [rel, needle, expected] of expectedClassCounts) {
    const s = read(rel);
    const n = /^[a-z0-9-]+$/.test(needle)
        ? count(s, new RegExp(`(?<![a-z0-9-])${needle}(?![a-z0-9-])`, 'g'))
        : s.split(needle).length - 1;
    check(n === expected, `${needle} in ${rel}`, `found ${n}, expected ${expected}`);
}

// industri_nav order: reorder only, all modules still present.
const php = read('config/mylrmp-modules.php');
const start = php.indexOf("'industri_nav' => [");
const end = php.indexOf('\n];', start);
const seg = php.slice(start, end);
const codes = [...seg.matchAll(/'code' => '([^']+)'/g)].map((m) => m[1]);
const expectedOrder = [
    'RACUN',
    'e-Premis',
    'e-HTP',
    'e-PCO',
    'e-Iklan',
    'e-Exam',
    'i-Services',
    'e-Lesen LRMP',
    'e-Import',
    'BAJA',
];
check(JSON.stringify(codes) === JSON.stringify(expectedOrder), 'industri_nav module order', codes.join(' -> '));

const akaunStart = seg.indexOf("'cap' => 'Akaun'");
const akaunEnd = seg.indexOf("'cap' => 'Semakan prototaip'");
const akaun = seg.slice(akaunStart, akaunEnd);
const labels = [...akaun.matchAll(/'label' => '([^']+)'/g)].map((m) => m[1]);
const expectedAkaun = [
    'Profil Syarikat',
    'Ejen Syarikat',
    'Bayaran Dalam Talian',
    'Temujanji Pelanggan',
    'Pratonton Borang SRS',
    'Aplikasi Mudah Alih',
];
check(JSON.stringify(labels) === JSON.stringify(expectedAkaun), 'Akaun order (external links last)', labels.join(' -> '));

// PHP delimiter balance (quotes + line comments ignored).
let square = 0, paren = 0, curly = 0, i = 0, inStr = null;
while (i < php.length) {
    const c = php[i], n = php[i + 1];
    if (inStr) {
        if (c === '\\') { i += 2; continue; }
        if (c === inStr) inStr = null;
        i++;
        continue;
    }
    if (c === "'" || c === '"') { inStr = c; i++; continue; }
    if (c === '/' && n === '/') { while (i < php.length && php[i] !== '\n') i++; continue; }
    if (c === '[') square++; else if (c === ']') square--;
    else if (c === '(') paren++; else if (c === ')') paren--;
    else if (c === '{') curly++; else if (c === '}') curly--;
    i++;
}
check(square === 0 && paren === 0 && curly === 0, 'PHP delimiter balance config/mylrmp-modules.php', `[] ${square}, () ${paren}, {} ${curly}`);

console.log(failed === 0 ? 'ALL STATIC CHECKS PASSED' : `${failed} STATIC CHECK(S) FAILED`);
process.exit(failed === 0 ? 0 : 1);
