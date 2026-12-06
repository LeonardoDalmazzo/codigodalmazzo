<?php
declare(strict_types=1);
ini_set('display_errors', '0');
require __DIR__ . '/response.php';
require __DIR__ . '/delivery.php';

const FAILURE = 'Não foi possível enviar sua mensagem. Tente novamente ou entre em contato pelo WhatsApp.';
try {
    if ($_SERVER['REQUEST_METHOD'] !== 'POST') {
        header('Allow: POST');
        reply(405, 'Use o formulário de contato para enviar uma mensagem.');
    }
    if (strtolower(trim(explode(';', $_SERVER['CONTENT_TYPE'] ?? '')[0])) !== 'application/x-www-form-urlencoded') {
        reply(415, 'Formato de formulário inválido.');
    }
    if ((int)($_SERVER['CONTENT_LENGTH'] ?? 0) > 65536 || strlen(file_get_contents('php://input', false, null, 0, 65537)) > 65536) {
        reply(413, 'O formulário excedeu o tamanho permitido.');
    }
    $origin = ((!empty($_SERVER['HTTPS']) && $_SERVER['HTTPS'] !== 'off') ? 'https://' : 'http://') . $_SERVER['HTTP_HOST'];
    if (($_SERVER['HTTP_SEC_FETCH_SITE'] ?? '') === 'cross-site'
        || (isset($_SERVER['HTTP_ORIGIN']) && $_SERVER['HTTP_ORIGIN'] !== $origin)
        || (isset($_SERVER['HTTP_REFERER']) && !str_starts_with($_SERVER['HTTP_REFERER'], $origin . '/'))) {
        reply(403, 'Abra o formulário no site da codigodalmazzo.');
    }
    if (($_POST['website'] ?? '') !== '') reply(422, 'Não foi possível validar o formulário.');
    $data = [];
    foreach (['name','subject','email','phone','message'] as $key) {
        $value = $_POST[$key] ?? '';
        if (!is_string($value) || !preg_match('//u', $value)) reply(422, 'Formato de campo inválido.');
        $data[$key] = trim($value);
    }
    // A submissão HTML usa CRLF e Fetch pode fornecer LF no mesmo texto.
    $data['message'] = str_replace(["\r\n", "\r"], "\n", $data['message']);
    $errors = [];
    if (!preg_match('/\A[^\p{Cc}]{1,100}\z/u', $data['name']) || !preg_match('/\p{L}/u', $data['name'])) $errors['name'] = 'Informe seu nome com até 100 caracteres.';
    $subjects = array_merge(...array_values(subjectGroups()));
    if (!isset($subjects[$data['subject']])) $errors['subject'] = 'Escolha um assunto da lista.';
    if (!filter_var($data['email'], FILTER_VALIDATE_EMAIL) || strlen($data['email']) > 254 || preg_match('/[\r\n]/', $data['email'])) $errors['email'] = 'Informe um e-mail válido.';
    if ($data['phone'] !== '' && (strlen($data['phone']) > 32 || !preg_match('/^\+?[\d ().-]+$/D', $data['phone']) || !preg_match('/^(55)?\d{10,11}$/D', preg_replace('/\D/', '', $data['phone'])))) $errors['phone'] = 'Informe DDD e número ou deixe em branco.';
    if (!preg_match('/\A.{10,4000}\z/su', $data['message']) || !preg_match('/\S/u', $data['message']) || preg_match('/[\x00-\x08\x0B\x0C\x0E-\x1F\x7F]/', $data['message'])) $errors['message'] = 'Escreva uma mensagem entre 10 e 4.000 caracteres.';
    if ($errors) reply(422, 'Revise os campos indicados.', $errors, $data);
    $config = mailSettings();
    $mailData = $data;
    $mailData['subject'] = $subjects[$data['subject']];
    $slot = deliverySlot($config, $mailData);
    if ($slot === 409) reply(409, 'Esta solicitação já foi recebida ou está em processamento.', [], $data);
    if ($slot === 429) { header('Retry-After: 600'); reply(429, 'Limite de tentativas atingido. Tente novamente em dez minutos.', [], $data); }
    $path = parse_url($_SERVER['HTTP_REFERER'] ?? '', PHP_URL_PATH) ?: '';
    // Registra apenas a rota institucional conhecida. Exclui parâmetros e identificadores.
    $source = match (basename(rtrim(dirname(str_ends_with($path, '/') ? $path . 'index.html' : $path), '/'))) {
        'studio' => 'Studio', 'tech' => 'Tech', 'design-system' => 'Design System', default => $path ? 'Site institucional' : ''
    };
    try {
        deliver($config, $mailData, $source);
    } catch (Throwable $error) {
        deliverySlot($config, $mailData, true);
        throw $error;
    }
    reply(200, 'Mensagem enviada com sucesso! Recebemos sua solicitação e entraremos em contato assim que possível.');
} catch (Throwable $error) {
    reply(503, FAILURE, [], $data ?? []);
}
