<?php
// RankEmpire MCP server (Model Context Protocol, Streamable HTTP transport, JSON responses).
// Read-only and public: it searches the site's pages and returns any page as Markdown.
// Page data comes from the static build: /mcp/pages.json and each page's index.md.
// Card: /.well-known/mcp/server-card.json

const SERVER_NAME = 'rankempire-site';
const SERVER_VERSION = '1.0.0';
const SITE = 'https://www.rankempire.us';
const PROTOCOLS = ['2025-11-25', '2025-06-18', '2025-03-26', '2024-11-05'];
const MAX_MD = 60000;

if (!function_exists('array_is_list')) { function array_is_list(array $a) { return $a === [] || array_keys($a) === range(0, count($a) - 1); } }

header('Access-Control-Allow-Origin: *');
header('Access-Control-Allow-Methods: POST, GET, OPTIONS');
header('Access-Control-Allow-Headers: Content-Type, Accept, Mcp-Session-Id, Mcp-Protocol-Version');
header('Cache-Control: no-store');
header('X-Robots-Tag: noindex');

$method = $_SERVER['REQUEST_METHOD'] ?? 'GET';
if ($method === 'OPTIONS') { http_response_code(204); exit; }
if ($method !== 'POST') {
  http_response_code(405);
  header('Allow: POST, OPTIONS');
  header('Content-Type: application/json');
  echo json_encode(['error' => 'This is an MCP endpoint. Send JSON-RPC 2.0 messages with POST.', 'card' => SITE . '/.well-known/mcp/server-card.json']);
  exit;
}

$raw = file_get_contents('php://input', false, null, 0, 65536);
$msg = json_decode($raw ?: '', true);
if (!is_array($msg)) { reply(rpc_error(null, -32700, 'Parse error')); }

$batch = array_is_list($msg) && $msg !== [];
$out = [];
foreach ($batch ? $msg : [$msg] as $m) {
  $r = handle(is_array($m) ? $m : []);
  if ($r !== null) $out[] = $r;
}
if (!$out) { http_response_code(202); exit; }
reply($batch ? $out : $out[0]);

function reply($data) {
  header('Content-Type: application/json');
  echo json_encode($data, JSON_UNESCAPED_SLASHES | JSON_UNESCAPED_UNICODE);
  exit;
}
function rpc_error($id, $code, $message) { return ['jsonrpc' => '2.0', 'id' => $id, 'error' => ['code' => $code, 'message' => $message]]; }
function ok($id, $result) { return ['jsonrpc' => '2.0', 'id' => $id, 'result' => $result]; }

function tools() {
  return [
    [
      'name' => 'search_pages',
      'title' => 'Search RankEmpire pages',
      'description' => 'Search the RankEmpire website (SEO, AEO and GEO services, industry playbooks, US city pages, guides and free SEO tools). Returns matching page paths, titles and summaries.',
      'inputSchema' => ['type' => 'object', 'properties' => [
        'query' => ['type' => 'string', 'description' => 'Words to search for, e.g. "local seo pricing" or "seo for dentists"'],
        'limit' => ['type' => 'integer', 'minimum' => 1, 'maximum' => 25, 'description' => 'Maximum results (default 8)'],
      ], 'required' => ['query']],
      'annotations' => ['readOnlyHint' => true, 'openWorldHint' => false],
    ],
    [
      'name' => 'get_page',
      'title' => 'Read a RankEmpire page as Markdown',
      'description' => 'Return the full text of one RankEmpire page as Markdown. Pass the page path, e.g. "/seo-packages/" or "/locations/chicago/".',
      'inputSchema' => ['type' => 'object', 'properties' => [
        'path' => ['type' => 'string', 'description' => 'Page path starting with /, e.g. /local-seo/'],
      ], 'required' => ['path']],
      'annotations' => ['readOnlyHint' => true, 'openWorldHint' => false],
    ],
    [
      'name' => 'list_pages',
      'title' => 'List RankEmpire pages',
      'description' => 'List the pages in one section of the site: services, industries, locations, blog, tools or company.',
      'inputSchema' => ['type' => 'object', 'properties' => [
        'section' => ['type' => 'string', 'enum' => ['services', 'industries', 'locations', 'blog', 'tools', 'company']],
      ], 'required' => ['section']],
      'annotations' => ['readOnlyHint' => true, 'openWorldHint' => false],
    ],
  ];
}

function pages() {
  static $p = null;
  if ($p === null) { $p = json_decode(@file_get_contents(__DIR__ . '/pages.json') ?: '[]', true) ?: []; }
  return $p;
}

function text_result($text, $structured = null, $isError = false) {
  $r = ['content' => [['type' => 'text', 'text' => $text]]];
  if ($structured !== null) $r['structuredContent'] = $structured;
  if ($isError) $r['isError'] = true;
  return $r;
}

function call_tool($name, $args) {
  if ($name === 'search_pages') {
    $q = strtolower(trim((string)($args['query'] ?? '')));
    $limit = max(1, min(25, (int)($args['limit'] ?? 8)));
    $terms = array_values(array_filter(preg_split('/[^a-z0-9]+/', $q), fn($t) => strlen($t) > 1));
    if (!$terms) return text_result('Give a search query.', null, true);
    $scored = [];
    foreach (pages() as $pg) {
      $t = strtolower($pg['title']); $d = strtolower($pg['description']); $u = strtolower($pg['path']);
      $s = 0;
      foreach ($terms as $w) { $s += 3 * substr_count($t, $w) + 2 * substr_count($u, $w) + substr_count($d, $w); }
      if ($s > 0) $scored[] = [$s, $pg];
    }
    usort($scored, fn($a, $b) => $b[0] <=> $a[0]);
    $hits = array_map(fn($x) => ['url' => SITE . $x[1]['path'], 'path' => $x[1]['path'], 'title' => $x[1]['title'], 'description' => $x[1]['description']], array_slice($scored, 0, $limit));
    if (!$hits) return text_result('No pages matched.', ['results' => []]);
    $lines = array_map(fn($h) => "- {$h['title']} ({$h['url']}): {$h['description']}", $hits);
    return text_result(implode("\n", $lines), ['results' => $hits]);
  }
  if ($name === 'get_page') {
    $path = '/' . trim((string)($args['path'] ?? ''), '/') . '/';
    if ($path === '//') $path = '/';
    if (!preg_match('#^/([a-z0-9-]+/)*$#', $path)) return text_result('Invalid path. Use a site path like /local-seo/.', null, true);
    $root = realpath(dirname(__DIR__));
    $file = realpath($root . $path . 'index.md');
    if (!$file || strpos($file, $root . DIRECTORY_SEPARATOR) !== 0) return text_result("No page at $path. Use search_pages to find pages.", null, true);
    $md = file_get_contents($file);
    if (strlen($md) > MAX_MD) $md = substr($md, 0, MAX_MD) . "\n\n[Truncated. Full page: " . SITE . $path . "]";
    return text_result($md);
  }
  if ($name === 'list_pages') {
    $sec = (string)($args['section'] ?? '');
    $list = array_values(array_filter(pages(), fn($p) => $p['section'] === $sec));
    if (!$list) return text_result("No pages in section '$sec'. Sections: services, industries, locations, blog, tools, company.", null, true);
    $items = array_map(fn($p) => ['url' => SITE . $p['path'], 'path' => $p['path'], 'title' => $p['title']], $list);
    return text_result(implode("\n", array_map(fn($i) => "- {$i['title']} ({$i['url']})", $items)), ['pages' => $items]);
  }
  return null;
}

function handle($m) {
  $id = $m['id'] ?? null;
  $method = $m['method'] ?? null;
  if (($m['jsonrpc'] ?? '') !== '2.0' || !is_string($method)) return array_key_exists('id', $m) ? rpc_error($id, -32600, 'Invalid Request') : null;
  if (!array_key_exists('id', $m)) return null; // notification
  $params = is_array($m['params'] ?? null) ? $m['params'] : [];
  switch ($method) {
    case 'initialize':
      $want = (string)($params['protocolVersion'] ?? '');
      return ok($id, [
        'protocolVersion' => in_array($want, PROTOCOLS, true) ? $want : PROTOCOLS[1],
        'capabilities' => ['tools' => ['listChanged' => false]],
        'serverInfo' => ['name' => SERVER_NAME, 'title' => 'RankEmpire', 'version' => SERVER_VERSION, 'websiteUrl' => SITE . '/'],
        'instructions' => 'Read-only access to www.rankempire.us, a US SEO, AEO and GEO agency. Use search_pages to find pages, get_page to read one as Markdown, list_pages to browse a section. Pricing: /seo-packages/. Contact: /contact-us/.',
      ]);
    case 'ping':
      return ok($id, new stdClass());
    case 'tools/list':
      return ok($id, ['tools' => tools()]);
    case 'tools/call':
      $r = call_tool((string)($params['name'] ?? ''), is_array($params['arguments'] ?? null) ? $params['arguments'] : []);
      return $r === null ? rpc_error($id, -32602, 'Unknown tool') : ok($id, $r);
    case 'resources/list':
      return ok($id, ['resources' => []]);
    case 'prompts/list':
      return ok($id, ['prompts' => []]);
    default:
      return rpc_error($id, -32601, 'Method not found');
  }
}
