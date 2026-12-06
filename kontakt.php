<?php
// Kontaktformular der Startseite (#kontakt) – sendet eine E-Mail an info@bbrd.ch.
$to = 'info@bbrd.ch';

if ($_SERVER['REQUEST_METHOD'] !== 'POST') {
    header('Location: ./#kontakt');
    exit;
}

function field($k, $max = 5000) {
    $v = isset($_POST[$k]) ? trim((string) $_POST[$k]) : '';
    return mb_substr($v, 0, $max);
}

// Honeypot: echte Besucher lassen das versteckte Feld leer.
if (field('website') !== '') {
    header('Location: ./?gesendet=1#kontakt');
    exit;
}

$name    = str_replace(["\r", "\n"], ' ', field('name', 200));
$telefon = str_replace(["\r", "\n"], ' ', field('telefon', 60));
$email   = field('email', 200);
$msg     = field('nachricht');

if ($name === '' || $msg === '' || !filter_var($email, FILTER_VALIDATE_EMAIL)) {
    header('Location: ./?gesendet=0#kontakt');
    exit;
}

$body = "Neue Anfrage über bbrd.ch\n\n"
      . "Name: $name\n"
      . "Telefon: $telefon\n"
      . "E-Mail: $email\n\n"
      . "Nachricht:\n$msg\n";

$headers = [
    'From: BBRD Website <' . $to . '>',
    'Reply-To: ' . $email,
    'Content-Type: text/plain; charset=UTF-8',
];

$ok = mail($to, '=?UTF-8?B?' . base64_encode('Kontaktanfrage von ' . $name) . '?=', $body, implode("\r\n", $headers));
header('Location: ./?gesendet=' . ($ok ? '1' : '0') . '#kontakt');
