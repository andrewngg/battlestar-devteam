<?php
// Reproduce BingkaiTugasTest:48 on two app.css versions, no Laravel/DB needed.
function grade(string $css): string {
    $kunci = ['papan pemuka pegawai', 'peti masuk', 'pra-semak', 'papan pemuka syarikat', 'Borang A', 'jawab kuiri', 'Semakan Teknikal', 'Penilaian Label'];
    $hujung = implode("\n\n", array_map(fn ($k) => "/* ═══ Skrin: {$k} ═══ */", $kunci))."\n";
    $end = substr($css, -strlen("\n\n".$hujung)) === "\n\n".$hujung;
    $once = substr_count($css, '/* ═══ Skrin: Borang A ═══ */') === 1;
    $tail = substr($css, -90);
    return ($end && $once ? "PASS" : "FAIL") . "  endsWith=" . ($end ? "true" : "false") . " borangA_once=" . ($once ? "true" : "false")
        . "  tail=" . json_encode($tail, JSON_UNESCAPED_UNICODE) . "\n";
}
$tmp = getenv('TMPDIR');
echo "baseline 64c153fa: ", grade(file_get_contents($tmp . "/base-app.css"));
echo "build    88b150a4: ", grade(file_get_contents("C:/Users/Admin/work/mylrmp2/resources/css/app.css"));
