<?php
declare(strict_types=1);

use PHPMailer\PHPMailer\PHPMailer;

function mailSettings(): array
{
    $root = realpath($_SERVER['DOCUMENT_ROOT']);
    $path = realpath(getenv('CONTACT_MAIL_CONFIG') ?: dirname($root) . '/contact-private/mail.local.php');
    if (!$path || $path === $root || str_starts_with($path, $root . DIRECTORY_SEPARATOR)) {
        throw new RuntimeException('config');
    }
    $config = require $path;
    foreach (['host','security','username','password','from_address','from_name','recipient'] as $key) {
        if (!is_string($config[$key] ?? null) || trim($config[$key]) === '') {
            throw new RuntimeException('config');
        }
    }
    if (!in_array($config['security'], ['smtps','starttls'], true)
        || !filter_var($config['port'] ?? null, FILTER_VALIDATE_INT, ['options'=>['min_range'=>1,'max_range'=>65535]])
        || !filter_var($config['recipient'], FILTER_VALIDATE_EMAIL)
        || !filter_var($config['from_address'], FILTER_VALIDATE_EMAIL)
        || strcasecmp($config['username'], $config['from_address']) !== 0) {
        throw new RuntimeException('config');
    }
    $config['state'] = dirname($path) . '/contact-rate.json';
    return $config;
}

// Reserva antes da conexão SMTP. A trava pertence ao estado compartilhado, não à conexão.
function deliverySlot(array $config, array $data, bool $release = false): int
{
    $ip = hash_hmac('sha256', $_SERVER['REMOTE_ADDR'] ?? '', $config['password']);
    $digest = hash_hmac('sha256', serialize($data), $config['password']);
    $file = fopen($config['state'], 'c+b');
    if (!$file || !flock($file, LOCK_EX)) throw new RuntimeException('state');
    try {
        $raw = stream_get_contents($file);
        $rows = $raw === '' ? [] : json_decode($raw, true, 512, JSON_THROW_ON_ERROR);
        $rows = array_values(array_filter($rows, fn($row) => $row['at'] > time() - 600));
        if ($release) {
            foreach ($rows as &$row) {
                if ($row['digest'] === $digest) $row['digest'] = '';
            }
        } else {
            if (in_array($digest, array_column($rows, 'digest'), true)) return 409;
            if (count($rows) >= 500 || count(array_filter($rows, fn($r) => $r['ip'] === $ip)) >= 5) return 429;
            $rows[] = ['at' => time(), 'ip' => $ip, 'digest' => $digest];
        }
        $json = json_encode($rows, JSON_THROW_ON_ERROR);
        rewind($file);
        if (fwrite($file, $json) !== strlen($json) || !ftruncate($file, strlen($json)) || !fflush($file)) {
            throw new RuntimeException('state');
        }
        return 200;
    } finally {
        fclose($file);
    }
}

function deliver(array $config, array $data, string $source): void
{
    foreach (['Exception','SMTP','PHPMailer'] as $class) {
        require_once __DIR__ . '/lib/PHPMailer/' . $class . '.php';
    }
    $mail = new PHPMailer(true);
    $mail->isSMTP();
    $mail->Host = $config['host'];
    $mail->Port = (int)$config['port'];
    $mail->SMTPAuth = true;
    $mail->SMTPSecure = $config['security'] === 'smtps' ? PHPMailer::ENCRYPTION_SMTPS : PHPMailer::ENCRYPTION_STARTTLS;
    $mail->Username = $config['username'];
    $mail->Password = $config['password'];
    $mail->Timeout = 10;
    $mail->CharSet = 'UTF-8';
    $mail->setFrom($config['from_address'], $config['from_name']);
    $mail->addAddress($config['recipient']);
    $mail->addReplyTo($data['email'], $data['name']);
    $mail->Subject = '[codigodalmazzo] Nova solicitação — ' . $data['subject'];
    $lines = ['Nome' => $data['name'], 'Assunto' => $data['subject'], 'E-mail' => $data['email']];
    if ($data['phone'] !== '') $lines['Telefone'] = $data['phone'];
    $lines['Recebido em'] = (new DateTimeImmutable('now', new DateTimeZone('America/Sao_Paulo')))->format('d/m/Y H:i P');
    if ($source !== '') $lines['Página de origem'] = $source;
    $lines['Mensagem'] = $data['message'];
    $plain = [];
    $html = '<h1>Solicitação de contato</h1>';
    foreach ($lines as $label => $value) {
        $plain[] = $label . ":\n" . $value;
        $html .= '<p><strong>' . $label . '</strong><br>' . nl2br(htmlspecialchars($value, ENT_QUOTES | ENT_SUBSTITUTE, 'UTF-8')) . '</p>';
    }
    $mail->isHTML(true);
    $mail->Body = $html;
    $mail->AltBody = implode("\n\n", $plain);
    $mail->send();
}
