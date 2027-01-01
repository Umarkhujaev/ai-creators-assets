<?php
// Zarvon namuna sayti: ochiq bron, rahbar kirishi, Telegram xabari.
// Ma'lumot veb-papkadan tashqarida (~/toyxona_data) turadi. Parol bcrypt izi bilan saqlanadi.
declare(strict_types=1);
date_default_timezone_set('Asia/Tashkent');
header('Content-Type: application/json; charset=utf-8');
header('Cache-Control: no-store');
header('X-Content-Type-Options: nosniff');

function out($o, int $code = 200): void { http_response_code($code); echo json_encode($o, JSON_UNESCAPED_UNICODE | JSON_UNESCAPED_SLASHES); }
function bad(string $m, int $code = 400): void { out(['err' => $m], $code); exit; }

$DIR = getenv('TOYXONA_DATA') ?: (preg_match('~^(/home\d*/[^/]+)/~', __DIR__, $mm) ? $mm[1] . '/toyxona_data' : dirname(__DIR__, 2) . '/toyxona_data');
if (!is_dir($DIR) && !@mkdir($DIR, 0700, true)) bad('Server papkasi ochilmadi.', 500);
if (!is_file($DIR . '/.htaccess')) @file_put_contents($DIR . '/.htaccess', "Require all denied\nDeny from all\n");

try {
  $db = new PDO('sqlite:' . $DIR . '/baza.sqlite');
  $db->setAttribute(PDO::ATTR_ERRMODE, PDO::ERRMODE_EXCEPTION);
  $db->exec('PRAGMA busy_timeout=5000');
  $db->exec('CREATE TABLE IF NOT EXISTS doc(c TEXT NOT NULL,id TEXT NOT NULL,j TEXT NOT NULL,PRIMARY KEY(c,id));
    CREATE TABLE IF NOT EXISTS meta(k TEXT PRIMARY KEY,v TEXT);
    CREATE TABLE IF NOT EXISTS sess(h TEXT PRIMARY KEY,exp INTEGER);
    CREATE TABLE IF NOT EXISTS rl(k TEXT,t INTEGER);
    CREATE INDEX IF NOT EXISTS rl_k ON rl(k,t);');
} catch (Throwable $e) { bad('Baza ochilmadi.', 500); }

// ---- Doimiy qiymatlar: data.js bilan bir xil bo'lishi shart
const HALLS = ['gold' => ['Gold Hall', 550, 6e6], 'silver' => ['Silver Hall', 250, 4e6], 'kichik' => ['Kichik zal', 60, 1.5e6],
  'k1' => ['VIP kabina 1', 12, 5e5], 'k2' => ['VIP kabina 2', 12, 5e5], 'k3' => ['VIP kabina 3', 12, 5e5], 'k4' => ['VIP kabina 4', 12, 5e5]];
const TY = ['toy' => ["To'y", 200, 360, 1380], 'osh' => ['Osh', 250, 300, 480], 'yub' => ['Yubiley', 200, 360, 1380], 'korp' => ['Korporativ', 550, 360, 1380]];
const MENU = ['a' => ['Klassik', 800e3], 'b' => ['Saroy', 1e6], 'c' => ['Imperial', 1.3e6]];
const DEC = ['gold' => ["Zarvon bog'i", 0], 'oq' => ['Oq klassika', 12e6], 'milliy' => ['Milliy', 9e6]];
const EX = ['foto' => ['Foto va video jamoasi', 14e6], 'kvartet' => ['Torli kvartet', 8e6], 'boshlovchi' => ['Boshlovchi va DJ', 12e6], 'karnay' => ['Karnay-surnay', 3e6],
  'led' => ['Ikki LED ekran', 7e6], 'tort' => ["To'y torti", 5e6], 'favvora' => ['Sovuq uchqun', 4e6], 'valet' => ['Avtomobil qabuli', 3e6], 'tutun' => ['Birinchi raqs tutuni', 4e6],
  'kortej' => ['Oq avtomobillar korteji', 9e6], 'mushak' => ['Mushakbozlik', 10e6]];
const GAP = 60;
const COL = ['ev', 'busy', 'task', 'staff', 'exp', 'stock', 'cfg'];
const OY = ['yanvar', 'fevral', 'mart', 'aprel', 'may', 'iyun', 'iyul', 'avgust', 'sentabr', 'oktabr', 'noyabr', 'dekabr'];
const HF = ['yakshanba', 'dushanba', 'seshanba', 'chorshanba', 'payshanba', 'juma', 'shanba'];
const CHAT0 = '8771797230';

// ---- Yordamchilar
function meta(PDO $db, string $k, ?string $v = null, bool $set = false) {
  if ($set) { if ($v === null) $db->prepare('DELETE FROM meta WHERE k=?')->execute([$k]); else $db->prepare('INSERT INTO meta(k,v) VALUES(?,?) ON CONFLICT(k) DO UPDATE SET v=excluded.v')->execute([$k, $v]); return $v; }
  $q = $db->prepare('SELECT v FROM meta WHERE k=?'); $q->execute([$k]); $r = $q->fetchColumn(); return $r === false ? null : $r;
}
function bump(PDO $db): void { $db->exec("INSERT INTO meta(k,v) VALUES('ver','1') ON CONFLICT(k) DO UPDATE SET v=CAST(v AS INTEGER)+1"); }
function docs(PDO $db, string $c): array { $q = $db->prepare('SELECT id,j FROM doc WHERE c=?'); $q->execute([$c]); $r = []; foreach ($q as $x) { $o = json_decode($x['j'], true); if (is_array($o)) { $o['id'] = $x['id']; $r[] = $o; } } return $r; }
function getdoc(PDO $db, string $c, string $id): ?array { $q = $db->prepare('SELECT j FROM doc WHERE c=? AND id=?'); $q->execute([$c, $id]); $j = $q->fetchColumn(); $o = $j === false ? null : json_decode($j, true); return is_array($o) ? $o : null; }
function putdoc(PDO $db, string $c, string $id, ?array $o): void {
  if ($o === null) { $db->prepare('DELETE FROM doc WHERE c=? AND id=?')->execute([$c, $id]); return; }
  unset($o['id']); $db->prepare('INSERT INTO doc(c,id,j) VALUES(?,?,?) ON CONFLICT(c,id) DO UPDATE SET j=excluded.j')->execute([$c, $id, json_encode($o, JSON_UNESCAPED_UNICODE | JSON_UNESCAPED_SLASHES)]);
}
function ip(): string { return (string)($_SERVER['REMOTE_ADDR'] ?? '0'); }
function rlCount(PDO $db, string $k, int $win): int { $q = $db->prepare('SELECT COUNT(*) FROM rl WHERE k=? AND t>?'); $q->execute([$k, time() - $win]); return (int)$q->fetchColumn(); }
function rlHit(PDO $db, string $k): void { $db->prepare('DELETE FROM rl WHERE t<?')->execute([time() - 90000]); $db->prepare('INSERT INTO rl(k,t) VALUES(?,?)')->execute([$k, time()]); }
function https(): bool { return (!empty($_SERVER['HTTPS']) && $_SERVER['HTTPS'] !== 'off') || (($_SERVER['HTTP_X_FORWARDED_PROTO'] ?? '') === 'https'); }
function mahalliy(): bool { return (bool)preg_match('/^(localhost|127\.0\.0\.1)(:\d+)?$/', (string)($_SERVER['HTTP_HOST'] ?? '')); }
function sitePath(): string { return rtrim(str_replace('\\', '/', dirname(dirname($_SERVER['SCRIPT_NAME'] ?? '/api/index.php'))), '/') . '/'; }
function siteUrl(): string { return (https() ? 'https' : 'http') . '://' . preg_replace('/[^A-Za-z0-9.:\-]/', '', (string)($_SERVER['HTTP_HOST'] ?? 'localhost')) . sitePath(); }
function cookie(string $v, int $exp): void { setcookie('zs', $v, ['expires' => $exp, 'path' => sitePath(), 'secure' => https(), 'httponly' => true, 'samesite' => 'Strict']); }
function inside(PDO $db): bool {
  $t = (string)($_COOKIE['zs'] ?? ''); if (!preg_match('/^[a-f0-9]{64}$/', $t)) return false;
  $q = $db->prepare('SELECT exp FROM sess WHERE h=?'); $q->execute([hash('sha256', $t)]); $e = $q->fetchColumn(); return $e !== false && (int)$e > time();
}
function enter(PDO $db, bool $remember): void {
  $t = bin2hex(random_bytes(32)); $db->prepare('DELETE FROM sess WHERE exp<?')->execute([time()]);
  $db->prepare('INSERT INTO sess(h,exp) VALUES(?,?)')->execute([hash('sha256', $t), time() + ($remember ? 30 * 86400 : 12 * 3600)]); cookie($t, $remember ? time() + 30 * 86400 : 0);
}
function kir(PDO $db): ?array { $j = meta($db, 'kirish'); $o = $j ? json_decode($j, true) : null; return is_array($o) && !empty($o['h']) ? $o : null; }
function tgdoc(PDO $db, string $DIR): array {
  $o = getdoc($db, 'sozlama', 'telegram') ?? ['on' => true, 'chat' => CHAT0, 'nom' => '@segment_admin', 'bot' => '', 'dan' => 0];
  $o['token'] = is_file($DIR . '/telegram_token.txt') && filesize($DIR . '/telegram_token.txt') > 20; return $o;
}
function token(string $DIR): string { $t = trim((string)@file_get_contents($DIR . '/telegram_token.txt')); return preg_match('/^\d{6,12}:[A-Za-z0-9_-]{30,60}$/', $t) ? $t : ''; }
function tgcall(string $tok, string $m, array $p): array {
  if (!function_exists('curl_init')) return ['ok' => false, 'code' => 'Serverda curl yo\'q'];
  $c = curl_init("https://api.telegram.org/bot$tok/$m");
  curl_setopt_array($c, [CURLOPT_POST => true, CURLOPT_POSTFIELDS => $p, CURLOPT_RETURNTRANSFER => true, CURLOPT_TIMEOUT => 8, CURLOPT_CONNECTTIMEOUT => 5]);
  $r = curl_exec($c); $j = is_string($r) ? json_decode($r, true) : null; curl_close($c);
  if (is_array($j) && !empty($j['ok'])) return ['ok' => true, 'r' => $j['result'] ?? null];
  return ['ok' => false, 'code' => is_array($j) ? (string)($j['description'] ?? 'xato') : 'Telegram serveriga ulanib bo\'lmadi'];
}
function tgsend(PDO $db, string $DIR, string $text): array {
  $tok = token($DIR); $s = tgdoc($db, $DIR); if ($tok === '') return ['ok' => false, 'code' => 'Bot tokeni kiritilmagan'];
  $p = ['chat_id' => (string)($s['chat'] ?: CHAT0), 'text' => $text, 'disable_web_page_preview' => 'true'];
  $u = siteUrl(); if (strpos($u, 'https://') === 0) $p['reply_markup'] = json_encode(['inline_keyboard' => [[['text' => 'Rahbar sahifasini ochish', 'url' => $u . '#rahbar']]]]);
  return tgcall($tok, 'sendMessage', $p);
}
function T(int $m): string { return sprintf('%02d:%02d', intdiv($m, 60), $m % 60); }
function fd(string $d): string { $t = strtotime($d . ' 12:00'); return (int)date('j', $t) . '-' . OY[(int)date('n', $t) - 1] . ', ' . HF[(int)date('w', $t)]; }
function num(float $n): string { return number_format(round($n), 0, '', ' '); }
function prices(PDO $db): array {
  $c = getdoc($db, 'cfg', 'narx') ?? []; $P = ['menu' => [], 'dec' => [], 'ex' => []];
  foreach (['menu' => MENU, 'dec' => DEC, 'ex' => EX] as $g => $L) foreach ($L as $k => $v) { $q = $g . '_' . $k; $P[$g][$k] = (isset($c[$q]) && is_numeric($c[$q]) && $c[$q] >= 0) ? (float)$c[$q] : (float)$v[1]; }
  return $P;
}
function total(PDO $db, array $e): float {
  $P = prices($db); $m = $P['menu'][$e['menu']] * $e['g']; $x = $P['dec'][$e['dec']]; foreach ($e['ex'] as $k) $x += $P['ex'][$k];
  $w = (int)date('w', strtotime($e['date'] . ' 12:00')); $off = ($w > 0 && $w < 5) ? $m * .15 : 0;
  $hr = max(0, (int)ceil(($e['b'] - $e['a'] - 300) / 60)); return $m + $x + $hr * HALLS[$e['hall']][2] - $off;
}
function live(array $q): bool { return ($q['st'] ?? '') !== 'ushlab' || (float)($q['until'] ?? 0) > microtime(true) * 1000; }
function clashMsg(PDO $db, array $e, string $skip): string {
  $pk = [];
  foreach (docs($db, 'busy') as $q) {
    if ($q['id'] === $skip || ($q['d'] ?? '') !== $e['date'] || !live($q)) continue; $qa = (int)($q['a'] ?? 0); $qb = (int)($q['b'] ?? 0);
    if (($q['h'] ?? '') === $e['hall'] && $e['a'] < $qb + GAP && $e['b'] + GAP > $qa) return 'Bu vaqt band: ' . T($qa) . '–' . T($qb) . ', keyin ' . GAP . ' daqiqa tozalash.';
    if ($e['a'] < $qb + 30 && $e['b'] + 30 > $qa) foreach ((array)($q['pk'] ?? []) as $p) $pk[$p] = 1;
  }
  $z = array_values(array_filter((array)($e['pk'] ?? []), fn($p) => isset($pk[$p])));
  return $z ? 'Avtoturargoh joyi band: ' . implode(', ', $z) . '. Boshqa joy tanlang.' : '';
}
function toBusy(array $e): array { $b = ['h' => $e['hall'], 'd' => $e['date'], 'a' => $e['a'], 'b' => $e['b'], 'pk' => array_values((array)($e['pk'] ?? [])), 'st' => $e['st'], 'until' => $e['until'] ?? 0]; if (!empty($e['demo'])) $b['demo'] = 1; return $b; }
function matn(array $e): string {
  $x = $e['ex'] ? 'Xizmatlar: ' . implode(', ', array_map(fn($k) => EX[$k][0], $e['ex'])) . "\n" : ''; $u = (int)($e['until'] / 1000);
  return "🔔 Yangi zakaz: Zarvon\n\nIsm: {$e['nm']}\nTelefon: {$e['tel']}\n\n" . TY[$e['type']][0] . ', ' . HALLS[$e['hall']][0] . "\n" . fd($e['date']) . ', ' . substr($e['date'], 0, 4) . "-yil\n" . T($e['a']) . '–' . T($e['b']) . ", {$e['g']} mehmon\nMenyu: " . MENU[$e['menu']][0] . "\nBezak: " . DEC[$e['dec']][0] . "\n{$x}Avtoturargoh: " . count($e['pk']) . " joy\n\nNarxi: " . num((float)$e['total']) . " so'm\nVaqt 48 soatga ushlandi: " . date('d.m.Y, H:i', $u) . ' gacha';
}
function addlog(PDO $db, string $who, string $x): void {
  $id = date('Y-m-d') . '-server'; $o = getdoc($db, 'log', $id) ?? ['d' => date('Y-m-d'), 'it' => []];
  $o['it'][] = ['t' => (int)(microtime(true) * 1000), 'who' => $who, 'x' => $x]; $o['it'] = array_slice($o['it'], -300); putdoc($db, 'log', $id, $o);
}
function finish(): void { if (function_exists('fastcgi_finish_request')) fastcgi_finish_request(); elseif (function_exists('litespeed_finish_request')) litespeed_finish_request(); else { @ob_flush(); @flush(); } }
function body(): array {
  if (($_SERVER['REQUEST_METHOD'] ?? '') !== 'POST' || ($_SERVER['HTTP_X_ZARVON'] ?? '') !== '1') bad('Noto\'g\'ri so\'rov.', 400);
  $r = file_get_contents('php://input', false, null, 0, 600001); if ($r === false || strlen($r) > 600000) bad('So\'rov juda katta.', 413);
  $j = json_decode($r, true); if (!is_array($j)) bad('Noto\'g\'ri so\'rov.', 400); return $j;
}
function sid(string $s): bool { return (bool)preg_match('/^[A-Za-z0-9_.\-]{1,64}$/', $s); }
function state(PDO $db, string $DIR, bool $in): array {
  $k = kir($db); $o = ['v' => (int)(meta($db, 'ver') ?? 0), 'me' => ['in' => $in, 'setup' => (bool)$k, 'login' => $in && $k ? (string)$k['l'] : '']];
  if ($in) { foreach (COL as $c) $o[$c] = docs($db, $c); $o['log'] = docs($db, 'log'); $t = tgdoc($db, $DIR); $t['id'] = 'telegram'; $o['sozlama'] = [$t]; }
  else { $o['busy'] = array_map(function ($q) { unset($q['why'], $q['t']); return $q; }, docs($db, 'busy')); $o['cfg'] = array_values(array_filter(docs($db, 'cfg'), fn($q) => $q['id'] === 'narx')); }
  return $o;
}

$a = (string)($_GET['a'] ?? '');
$in = inside($db);

try {
  if ($a === 'sync') {
    $v = (int)($_GET['v'] ?? -1); $cv = (int)(meta($db, 'ver') ?? 0);
    if ($v === $cv && (($_GET['i'] ?? '') === ($in ? '1' : '0'))) { out(['same' => 1]); exit; }
    out(state($db, $DIR, $in)); exit;
  }

  if (in_array($a, ['login', 'setup', 'setpw'], true) && !https() && !mahalliy()) bad('Kirish faqat https:// manzilda ishlaydi. Manzil boshiga https:// yozib oching.', 400);

  if ($a === 'login') {
    $b = body(); $k = kir($db); if (!$k) bad('Avval login va parol qo\'yilishi kerak.');
    if (rlCount($db, 'lg:' . ip(), 600) >= 5 || rlCount($db, 'lg:*', 3600) >= 40) bad('Ko\'p xato kiritildi. 10 daqiqadan keyin urining.', 429);
    $l = strtolower(trim((string)($b['l'] ?? ''))); $p = (string)($b['p'] ?? '');
    $ok = hash_equals((string)$k['l'], $l) & password_verify($p, (string)$k['h']);
    if (!$ok) { rlHit($db, 'lg:' . ip()); rlHit($db, 'lg:*'); usleep(350000); bad('Login yoki parol noto\'g\'ri.', 401); }
    enter($db, !empty($b['r'])); out(['ok' => 1]); exit;
  }

  if ($a === 'setup') {
    $b = body(); $rs = $DIR . '/parolni-tikla.txt';
    if (kir($db) && !is_file($rs)) bad('Login va parol allaqachon qo\'yilgan.', 403);
    if (rlCount($db, 'st:' . ip(), 3600) >= 10) bad('Keyinroq urinib ko\'ring.', 429); rlHit($db, 'st:' . ip());
    $l = strtolower(trim((string)($b['l'] ?? ''))); $p = (string)($b['p'] ?? '');
    if (mb_strlen($l) < 3 || mb_strlen($l) > 40) bad('Login kamida 3 belgi bo\'lsin.'); if (strlen($p) < 8 || strlen($p) > 100) bad('Parol kamida 8 belgi bo\'lsin.');
    meta($db, 'kirish', json_encode(['l' => $l, 'h' => password_hash($p, PASSWORD_BCRYPT, ['cost' => 11]), 'at' => time()]), true);
    if (is_file($rs)) @unlink($rs); $db->exec('DELETE FROM sess'); enter($db, !empty($b['r'])); bump($db); out(['ok' => 1]); exit;
  }

  if ($a === 'reserve') {
    $b = body(); $e = $b['e'] ?? null; if (!is_array($e)) bad('Noto\'g\'ri so\'rov.');
    $id = (string)($e['id'] ?? ''); if (!sid($id)) bad('Noto\'g\'ri so\'rov.');
    if ($in) { // rahbar: o'zi kiritgan bron, faqat vaqt to'qnashuvi tekshiriladi
      foreach (['hall', 'date', 'a', 'b', 'st'] as $k) if (!isset($e[$k])) bad('Noto\'g\'ri so\'rov.');
      if (!isset(HALLS[$e['hall']]) || !preg_match('/^\d{4}-\d\d-\d\d$/', (string)$e['date'])) bad('Noto\'g\'ri so\'rov.');
      $e['a'] = (int)$e['a']; $e['b'] = (int)$e['b']; $db->beginTransaction();
      $m = clashMsg($db, $e, $id); if ($m !== '') { $db->rollBack(); out(['err' => $m]); exit; }
      putdoc($db, 'ev', $id, $e); putdoc($db, 'busy', $id, toBusy($e));
      foreach ((array)($b['extra'] ?? []) as $x) if (is_array($x) && count($x) === 3 && in_array($x[0], COL, true) && sid((string)$x[1])) putdoc($db, $x[0], (string)$x[1], is_array($x[2]) ? $x[2] : null);
      bump($db); $db->commit(); out(['ok' => 1]); exit;
    }
    // mijoz: hamma maydon tekshiriladi, narx serverda qayta hisoblanadi
    $hall = (string)($e['hall'] ?? ''); $type = (string)($e['type'] ?? ''); $date = (string)($e['date'] ?? ''); $menu = (string)($e['menu'] ?? ''); $dec = (string)($e['dec'] ?? '');
    if (!isset(HALLS[$hall], TY[$type], MENU[$menu], DEC[$dec]) || !preg_match('/^\d{4}-\d\d-\d\d$/', $date) || !checkdate((int)substr($date, 5, 2), (int)substr($date, 8, 2), (int)substr($date, 0, 4))) bad('Ariza to\'liq emas. Sahifani yangilab, qayta urinib ko\'ring.');
    if ($date <= date('Y-m-d') || $date > date('Y-m-d', time() + 730 * 86400)) bad('Bu kunga bron qilib bo\'lmaydi. Boshqa kun tanlang.');
    $A = (int)($e['a'] ?? -1); $B = (int)($e['b'] ?? -1); $g = (int)($e['g'] ?? 0); $mn = $type === 'osh' ? 60 : 120;
    if ($A % 30 || $B % 30 || $A < TY[$type][2] || $B > TY[$type][3] || $B - $A < $mn) bad('Vaqt noto\'g\'ri tanlangan.');
    if ($g < 1 || $g > min(HALLS[$hall][1], TY[$type][1])) bad('Mehmonlar soni bu zalga to\'g\'ri kelmaydi.');
    $ex = array_values(array_unique(array_filter((array)($e['ex'] ?? []), fn($k) => is_string($k) && isset(EX[$k]))));
    $pk = array_values(array_unique(array_filter((array)($e['pk'] ?? []), fn($p) => is_string($p) && preg_match('/^[A-D]\d{1,2}$/', $p)))); if (count($pk) > 108) bad('Noto\'g\'ri so\'rov.');
    $nm = trim(preg_replace('/[\x00-\x1f\x7f<>]/u', '', (string)($e['nm'] ?? '')) ?? ''); $td = preg_replace('/\D/', '', (string)($e['tel'] ?? '')) ?? '';
    if ($nm === '' || mb_strlen($nm) > 60) bad('Ismingizni yozing.'); if (strlen($td) === 9) $td = '998' . $td; if (strlen($td) < 11 || strlen($td) > 15) bad('Telefon raqamini to\'liq yozing.');
    if (rlCount($db, 'rs:' . ip(), 3600) >= 6 || rlCount($db, 'rs:*', 86400) >= 80) bad('Bugun juda ko\'p ariza yuborildi. Keyinroq urinib ko\'ring yoki qo\'ng\'iroq qiling.', 429);
    $now = (int)(microtime(true) * 1000);
    $ev = ['nm' => $nm, 'tel' => '+' . $td, 'type' => $type, 'hall' => $hall, 'date' => $date, 'a' => $A, 'b' => $B, 'g' => $g, 'menu' => $menu, 'dec' => $dec, 'ex' => $ex, 'pk' => $pk, 'seat' => new stdClass,
      'st' => 'ushlab', 'src' => 'Sayt', 'at' => $now, 'until' => $now + 48 * 3600000, 'pay' => [], 'chk' => array_fill(0, 7, false), 'note' => '', 'team' => []];
    $db->beginTransaction();
    if (getdoc($db, 'ev', $id) || getdoc($db, 'busy', $id)) { $db->rollBack(); bad('Noto\'g\'ri so\'rov.'); }
    $m = clashMsg($db, $ev, $id); if ($m !== '') { $db->rollBack(); out(['err' => $m]); exit; }
    $ev['total'] = total($db, $ev); $arr = json_decode(json_encode($ev), true); putdoc($db, 'ev', $id, $arr); putdoc($db, 'busy', $id, toBusy($ev));
    addlog($db, 'Sayt', $nm . ': ' . HALLS[$hall][0] . ', ' . fd($date) . ', ' . T($A) . '–' . T($B) . ' ushlandi'); rlHit($db, 'rs:' . ip()); rlHit($db, 'rs:*'); bump($db); $db->commit();
    out(['ok' => 1, 'e' => ['total' => $ev['total'], 'until' => $ev['until'], 'at' => $ev['at'], 'tel' => $ev['tel'], 'nm' => $nm]]); finish();
    $s = tgdoc($db, $DIR);
    if (!empty($s['on']) && $s['token']) { $r = tgsend($db, $DIR, matn($ev)); $y = getdoc($db, 'ev', $id); if ($y) { $y['tg'] = ['st' => $r['ok'] ? 'bordi' : 'xato', 'code' => $r['ok'] ? '' : (string)$r['code'], 'at' => (int)(microtime(true) * 1000)]; putdoc($db, 'ev', $id, $y); bump($db); } }
    exit;
  }

  // ---- Bundan keyin faqat rahbar
  if (!$in) bad('Kirish kerak.', 401);

  if ($a === 'logout') { body(); $t = (string)($_COOKIE['zs'] ?? ''); $db->prepare('DELETE FROM sess WHERE h=?')->execute([hash('sha256', $t)]); cookie('', time() - 3600); out(['ok' => 1]); exit; }

  if ($a === 'setpw') {
    $b = body(); $k = kir($db); if (rlCount($db, 'lg:' . ip(), 600) >= 5) bad('Ko\'p xato kiritildi. 10 daqiqadan keyin urining.', 429);
    if (!$k || !password_verify((string)($b['cur'] ?? ''), (string)$k['h'])) { rlHit($db, 'lg:' . ip()); bad('Hozirgi parol noto\'g\'ri.', 401); }
    $l = strtolower(trim((string)($b['l'] ?? ''))); $p = (string)($b['p'] ?? '');
    if (mb_strlen($l) < 3 || mb_strlen($l) > 40) bad('Login kamida 3 belgi bo\'lsin.'); if (strlen($p) < 8 || strlen($p) > 100) bad('Parol kamida 8 belgi bo\'lsin.');
    meta($db, 'kirish', json_encode(['l' => $l, 'h' => password_hash($p, PASSWORD_BCRYPT, ['cost' => 11]), 'at' => time()]), true);
    $db->exec('DELETE FROM sess'); enter($db, true); bump($db); out(['ok' => 1]); exit;
  }

  if ($a === 'write') {
    $b = body(); $L = $b['L'] ?? null; if (!is_array($L) || count($L) > 400) bad('Noto\'g\'ri so\'rov.');
    $db->beginTransaction();
    foreach ($L as $x) {
      if (!is_array($x) || count($x) !== 3) continue; [$c, $id, $o] = $x; $id = (string)$id;
      if (!in_array($c, [...COL, 'log', 'sozlama'], true) || !sid($id)) continue;
      if ($c === 'sozlama') { if ($id !== 'telegram' || !is_array($o)) continue; $t = tgdoc($db, $DIR); unset($t['token']); $t['on'] = !empty($o['on']); $t['dan'] = (int)(microtime(true) * 1000); $o = $t; }
      putdoc($db, $c, $id, is_array($o) ? $o : null);
    }
    bump($db); $db->commit(); out(['ok' => 1]); exit;
  }

  if ($a === 'tgset') {
    $b = body(); $t = tgdoc($db, $DIR); unset($t['token']); $tok = trim((string)($b['token'] ?? ''));
    if ($tok !== '') {
      if (!preg_match('/^\d{6,12}:[A-Za-z0-9_-]{30,60}$/', $tok)) bad('Token shakli noto\'g\'ri. Uni @BotFather dan to\'liq nusxalab oling.');
      $r = tgcall($tok, 'getMe', []); if (!$r['ok']) bad('Telegram bu tokenni qabul qilmadi: ' . $r['code']);
      if (@file_put_contents($DIR . '/telegram_token.txt', $tok, LOCK_EX) === false) bad('Token saqlanmadi.', 500); @chmod($DIR . '/telegram_token.txt', 0600);
      $t['bot'] = '@' . (string)($r['r']['username'] ?? 'bot');
    }
    if (isset($b['chat'])) { $ch = trim((string)$b['chat']); if (!preg_match('/^-?\d{5,16}$/', $ch)) bad('Chat ID faqat raqamdan iborat bo\'ladi.'); if ($ch !== (string)$t['chat']) { $t['chat'] = $ch; $t['nom'] = $ch === CHAT0 ? '@segment_admin' : 'chat ' . $ch; } }
    putdoc($db, 'sozlama', 'telegram', $t); bump($db); out(['ok' => 1, 'bot' => $t['bot']]); exit;
  }

  if ($a === 'tgtest') { body(); $r = tgsend($db, $DIR, "✅ Zarvon: bron xabarlari ulandi. Yangi zakaz tushsa, ism, telefon va narxi shu yerga keladi."); out($r['ok'] ? ['ok' => 1] : ['err' => (string)$r['code']]); exit; }

  if ($a === 'tgsend') {
    $b = body(); $id = (string)($b['id'] ?? ''); $e = sid($id) ? getdoc($db, 'ev', $id) : null; if (!$e) bad('Bron topilmadi.', 404);
    foreach (['type' => TY, 'hall' => HALLS, 'menu' => MENU, 'dec' => DEC] as $k => $M) if (!isset($M[$e[$k] ?? ''])) bad('Bron to\'liq emas.');
    $e['ex'] = array_values(array_filter((array)($e['ex'] ?? []), fn($k) => isset(EX[$k]))); $e['pk'] = (array)($e['pk'] ?? []); $e['until'] = (float)($e['until'] ?? 0); $e['total'] = (float)($e['total'] ?? 0);
    $r = tgsend($db, $DIR, matn($e)); $e['tg'] = ['st' => $r['ok'] ? 'bordi' : 'xato', 'code' => $r['ok'] ? '' : (string)$r['code'], 'at' => (int)(microtime(true) * 1000)]; putdoc($db, 'ev', $id, $e); bump($db);
    out($r['ok'] ? ['ok' => 1] : ['err' => (string)$r['code']]); exit;
  }

  bad('Noma\'lum so\'rov.', 404);
} catch (Throwable $e) {
  if ($db->inTransaction()) $db->rollBack();
  bad('Serverda xato. Yana urinib ko\'ring.', 500);
}
