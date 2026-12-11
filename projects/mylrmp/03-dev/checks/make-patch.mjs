/**
 * Build a UTF-8 (no BOM, LF) unified diff of the seven TC-001..003 files
 * against a pristine baseline tree. Bytes are passed through untouched, so
 * non-ASCII context lines survive.
 *
 * Usage: node make-patch.mjs <baseline-dir> <target-dir> <out.patch>
 */
import { execFileSync } from 'node:child_process';
import fs from 'node:fs';
import path from 'node:path';

const [baseline, target, out] = process.argv.slice(2);
if (!baseline || !target || !out) {
    console.error('usage: node make-patch.mjs <baseline-dir> <target-dir> <out.patch>');
    process.exit(2);
}

const files = [
    'resources/js/Pages/Industri/Dashboard.vue',
    'resources/js/Layouts/IndustriLayout.vue',
    'resources/js/Pages/Industri/PilihSyarikat.vue',
    'resources/js/Layouts/OfficerLayout.vue',
    'resources/js/Pages/Officer/Dashboard.vue',
    'resources/css/app.css',
    'config/mylrmp-modules.php',
];

const chunks = [];
for (const rel of files) {
    let raw;
    try {
        raw = execFileSync('git', ['diff', '--no-index', '--no-color', '--no-prefix', '--', path.join(baseline, rel), path.join(target, rel)], {
            encoding: 'buffer',
            maxBuffer: 64 * 1024 * 1024,
            stdio: ['ignore', 'pipe', 'ignore'],
        });
    } catch (error) {
        if (error.status !== 1) throw error;
        raw = error.stdout;
    }
    const marker = Buffer.from('\n@@ ');
    const at = raw.indexOf(marker);
    if (at < 0) throw new Error(`no hunk for ${rel}`);
    chunks.push(Buffer.from(`diff --git a/${rel} b/${rel}\n--- a/${rel}\n+++ b/${rel}\n`, 'utf8'));
    chunks.push(raw.subarray(at + 1));
    if (raw[raw.length - 1] !== 0x0a) chunks.push(Buffer.from('\n'));
}
fs.writeFileSync(out, Buffer.concat(chunks));
console.log(`wrote ${out} (${fs.statSync(out).size} bytes, ${files.length} files)`);
