<?php
// First-party WhatsApp click counter for www.rankempire.us.
//   POST p=<page path>&w=<float|band|inline>  records one click (sent by the site's click tracking).
//   GET  ?key=<key>                            shows the totals (private; the key is set once on the server, not in this file).
// Clicks are stored as one line each (UTC time, page, placement). No IP address or personal data is stored.

header('Cache-Control: no-store');
header('X-Robots-Tag: noindex, nofollow');

function data_dir() {
  $root = isset($_SERVER['DOCUMENT_ROOT']) ? rtrim($_SERVER['DOCUMENT_ROOT'], '/') : __DIR__ . '/..';
  $out = dirname($root) . '/rankempire-data';           // outside the web root, survives deploys
  if (is_dir($out) || @mkdir($out, 0750, true)) { if (is_writable($out)) return $out; }
  $in = __DIR__ . '/data';                              // fallback inside the site, blocked from the web
  if (!is_dir($in)) @mkdir($in, 0750, true);
  if (!file_exists($in . '/.htaccess')) @file_put_contents($in . '/.htaccess', "Require all denied\nDeny from all\n");
  return $in;
}
$dir = data_dir();
$log = $dir . '/wa-clicks.tsv';
$keyfile = $dir . '/wa-key.txt';
$method = isset($_SERVER['REQUEST_METHOD']) ? $_SERVER['REQUEST_METHOD'] : 'GET';

if ($method === 'POST' && isset($_POST['setkey'])) {
  // One-time setup: stores a hash of the stats key. Refused once a key exists.
  $k = (string) $_POST['setkey'];
  if (file_exists($keyfile) || strlen($k) < 24) { http_response_code(403); exit; }
  file_put_contents($keyfile, password_hash($k, PASSWORD_DEFAULT), LOCK_EX);
  @chmod($keyfile, 0640);
  http_response_code(201); echo 'ok'; exit;
}

if ($method === 'POST') {
  $ua = isset($_SERVER['HTTP_USER_AGENT']) ? $_SERVER['HTTP_USER_AGENT'] : '';
  $src = isset($_SERVER['HTTP_ORIGIN']) ? $_SERVER['HTTP_ORIGIN'] : (isset($_SERVER['HTTP_REFERER']) ? $_SERVER['HTTP_REFERER'] : '');
  $host = strtolower((string) parse_url($src, PHP_URL_HOST));
  $path = isset($_POST['p']) ? (string) $_POST['p'] : '';
  $where = isset($_POST['w']) ? (string) $_POST['w'] : '';
  $ok = ($host === 'www.rankempire.us' || $host === 'rankempire.us')
     && !preg_match('/bot|crawl|spider|slurp|headless|preview|monitor/i', $ua)
     && preg_match('#^/[a-z0-9/_-]{0,120}$#i', $path)
     && in_array($where, array('float', 'band', 'inline'), true)
     && (!file_exists($log) || filesize($log) < 5000000);
  if ($ok) file_put_contents($log, gmdate('Y-m-d\TH:i:s\Z') . "\t" . $path . "\t" . $where . "\n", FILE_APPEND | LOCK_EX);
  http_response_code(204); exit;
}

// Stats view
$key = isset($_GET['key']) ? (string) $_GET['key'] : '';
if ($key === '' || !file_exists($keyfile) || !password_verify($key, trim((string) file_get_contents($keyfile)))) {
  http_response_code(404); header('Content-Type: text/plain'); echo 'Not found'; exit;
}
$total = 0; $days = array(); $pages = array(); $places = array(); $recent = array();
if (file_exists($log)) {
  foreach (file($log, FILE_IGNORE_NEW_LINES | FILE_SKIP_EMPTY_LINES) as $line) {
    $f = explode("\t", $line); if (count($f) < 3) continue;
    $total++; $d = substr($f[0], 0, 10);
    $days[$d] = isset($days[$d]) ? $days[$d] + 1 : 1;
    $pages[$f[1]] = isset($pages[$f[1]]) ? $pages[$f[1]] + 1 : 1;
    $places[$f[2]] = isset($places[$f[2]]) ? $places[$f[2]] + 1 : 1;
    $recent[] = $f;
  }
}
krsort($days); arsort($pages); arsort($places);
$today = gmdate('Y-m-d'); $d7 = 0; $d30 = 0;
foreach ($days as $d => $n) { $age = (strtotime($today) - strtotime($d)) / 86400; if ($age < 7) $d7 += $n; if ($age < 30) $d30 += $n; }
$names = array('float' => 'Floating button', 'band' => 'Band above the footer', 'inline' => 'Link inside a page');
function h($s) { return htmlspecialchars((string) $s, ENT_QUOTES, 'UTF-8'); }
function rows($a, $limit, $names = array()) { $o = ''; $i = 0; foreach ($a as $k => $n) { if ($i++ >= $limit) break; $o .= '<tr><td>' . h(isset($names[$k]) ? $names[$k] : $k) . '</td><td class="n">' . (int) $n . '</td></tr>'; } return $o === '' ? '<tr><td colspan="2">No clicks yet</td></tr>' : $o; }
header('Content-Type: text/html; charset=utf-8');
?><!doctype html><html lang="en"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1"><meta name="robots" content="noindex,nofollow"><title>WhatsApp clicks</title>
<style>body{font:16px/1.5 system-ui,sans-serif;margin:0;background:#f6f6f4;color:#111}main{max-width:860px;margin:0 auto;padding:24px 16px 60px}h1{font-size:26px;margin:0 0 4px}h2{font-size:18px;margin:28px 0 8px}.sub{color:#555;margin:0 0 20px}.k{display:grid;grid-template-columns:repeat(auto-fit,minmax(150px,1fr));gap:12px}.k div{background:#fff;border:1px solid #ddd;border-radius:12px;padding:14px}.k b{display:block;font-size:30px}.k span{color:#555;font-size:14px}table{width:100%;border-collapse:collapse;background:#fff;border:1px solid #ddd}td,th{padding:8px 12px;border-bottom:1px solid #eee;text-align:left;word-break:break-word}.n{text-align:right;font-variant-numeric:tabular-nums;white-space:nowrap}</style></head><body><main>
<h1>WhatsApp clicks</h1><p class="sub">www.rankempire.us. Times are UTC. A click means a visitor pressed a WhatsApp button; it does not confirm a message was sent.</p>
<div class="k"><div><b><?php echo (int) (isset($days[$today]) ? $days[$today] : 0); ?></b><span>Today</span></div><div><b><?php echo $d7; ?></b><span>Last 7 days</span></div><div><b><?php echo $d30; ?></b><span>Last 30 days</span></div><div><b><?php echo $total; ?></b><span>All time</span></div></div>
<h2>By day</h2><table><tr><th>Date</th><th class="n">Clicks</th></tr><?php echo rows($days, 60); ?></table>
<h2>By page</h2><table><tr><th>Page</th><th class="n">Clicks</th></tr><?php echo rows($pages, 100); ?></table>
<h2>By button</h2><table><tr><th>Button</th><th class="n">Clicks</th></tr><?php echo rows($places, 10, $names); ?></table>
<h2>Latest 25 clicks</h2><table><tr><th>Time (UTC)</th><th>Page</th><th>Button</th></tr><?php $r = array_slice(array_reverse($recent), 0, 25); if (!$r) echo '<tr><td colspan="3">No clicks yet</td></tr>'; foreach ($r as $f) echo '<tr><td>' . h(str_replace(array('T', 'Z'), array(' ', ''), $f[0])) . '</td><td>' . h($f[1]) . '</td><td>' . h(isset($names[$f[2]]) ? $names[$f[2]] : $f[2]) . '</td></tr>'; ?></table>
</main></body></html>
