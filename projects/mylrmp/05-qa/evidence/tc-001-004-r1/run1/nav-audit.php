<?php
/* QA run 1 - nav integrity audit (AC1 TC-001 / AC1 TC-003).
   Boots the delivery clone so env() resolves, then loads a given version of
   config/mylrmp-modules.php (HEAD on disk, or a `git show` of the base) and
   prints a normalised, sorted multiset of every nav leaf + every internal link.
   Usage: php nav-audit.php <config-path> <label>                                  */
$root = 'C:/Users/Admin/work/mylrmp2';
$cfgPath = $argv[1];
$label = $argv[2] ?? basename($cfgPath);

require $root . '/vendor/autoload.php';
$app = require $root . '/bootstrap/app.php';
$app->make(Illuminate\Contracts\Console\Kernel::class)->bootstrap();

$cfg = require $cfgPath;

function leaves(array $items, string $parent, bool $inElesen, array &$out): void
{
    foreach ($items as $it) {
        if (!is_array($it)) {
            continue;
        }
        if (isset($it['children']) && is_array($it['children'])) {
            $code = $it['code'] ?? '(no code)';
            leaves($it['children'], $code, $inElesen || !empty($it['elesen']), $out);
            continue;
        }
        if (!isset($it['label'])) {
            continue;
        }
        $params = $it['params'] ?? [];
        ksort($params);
        $out[] = [
            'label'    => $it['label'],
            'route'    => $it['route'] ?? null,
            'params'   => $params ? json_encode($params, JSON_UNESCAPED_SLASHES) : '',
            'can'      => $it['can'] ?? '',
            'external' => !empty($it['external']) ? 'true' : 'false',
            'parent'   => $parent,
            'elesen'   => $inElesen ? 'true' : 'false',
        ];
    }
}

$result = [];
foreach (['industri_nav' => 'industri', 'pegawai_nav' => 'pegawai'] as $key => $portal) {
    if (!isset($cfg[$key])) {
        continue;
    }
    $all = [];
    foreach ($cfg[$key] as $section) {
        $items = is_array($section) && isset($section['items']) ? $section['items'] : [$section];
        leaves($items, ($section['cap'] ?? '') ?: '(top)', false, $all);
        // officer nav uses module lists under 'modul' / 'semakan' shapes
        if (is_array($section)) {
            foreach (['modul', 'semakan', 'papan', 'notifikasi'] as $k) {
                if (isset($section[$k]) && is_array($section[$k])) {
                    $sub = $section[$k];
                    if (isset($sub['children'])) {
                        leaves([$sub], ($section['cap'] ?? '(officer)'), false, $all);
                    } else {
                        leaves($sub, $k, false, $all);
                    }
                }
            }
        }
    }
    $result[$portal] = $all;
}

echo "== {$label} ==\n";
foreach ($result as $portal => $rows) {
    $links = array_values(array_filter($rows, fn ($r) => $r['route'] !== null));
    $sig = array_map(fn ($r) => implode(' | ', [$r['label'], $r['route'] ?? '-', $r['params'], $r['can'], $r['external'], $r['parent'], $r['elesen']]), $rows);
    $sigLinks = array_map(fn ($r) => implode(' | ', [$r['label'], $r['route'], $r['params'], $r['can'], $r['external']]), $links);
    sort($sig); sort($sigLinks);
    $uniq = array_unique($sigLinks);
    printf("%s: leaves=%d links=%d distinct_link_pairs=%d dup_pairs=%d\n",
        $portal, count($rows), count($links), count($uniq), count($sigLinks) - count($uniq));
    printf("%s: gates can!=%s count=%d external=true=%d\n", $portal, "''",
        count(array_filter($links, fn ($r) => $r['can'] !== '')), count(array_filter($links, fn ($r) => $r['external'] === 'true')));
    echo "-- signature (sorted) --\n";
    echo implode("\n", $sig), "\n";
    echo "-- link signature (sorted) --\n";
    echo implode("\n", $sigLinks), "\n";
}
