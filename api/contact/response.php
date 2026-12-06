<?php
declare(strict_types=1);

function subjectGroups(): array
{
    return json_decode(file_get_contents(__DIR__ . '/../../components/forms/subjects.json'), true, 8, JSON_THROW_ON_ERROR);
}

function escapeText(string $text): string
{
    return htmlspecialchars($text, ENT_QUOTES | ENT_SUBSTITUTE, 'UTF-8');
}

function retryForm(array $data, array $errors): string
{
    $template = file_get_contents(__DIR__ . '/../../components/forms/contact.html');
    $form = substr($template, strpos($template, '<form '));
    $options = '';
    foreach (subjectGroups() as $group => $subjects) {
        $options .= '<optgroup label="' . escapeText($group) . '">';
        foreach ($subjects as $key => $title) {
            $selected = ($data['subject'] ?? '') === $key ? ' selected' : '';
            $options .= '<option value="' . escapeText($key) . '"' . $selected . '>' . escapeText($title) . '</option>';
        }
        $options .= '</optgroup>';
    }
    $replace = ['{{options}}' => $options, '{{root}}' => '../../'];
    foreach (['name','email','phone'] as $key) {
        $attr = 'name="' . $key . '"';
        $replace[$attr] = $attr . ' value="' . escapeText($data[$key] ?? '') . '"';
    }
    $replace['</textarea>'] = escapeText($data['message'] ?? '') . '</textarea>';
    foreach ($errors as $key => $error) {
        $id = 'error-' . $key;
        $replace['id="' . $id . '">'] = 'id="' . $id . '">' . escapeText($error);
        $replace['aria-describedby="' . $id . '"'] = 'aria-invalid="true" aria-describedby="' . $id . '"';
    }
    return strtr($form, $replace);
}

function reply(int $status, string $message, array $errors = [], array $data = []): never
{
    http_response_code($status);
    header('Cache-Control: no-store');
    header('X-Content-Type-Options: nosniff');
    header('Referrer-Policy: same-origin');
    if (str_contains($_SERVER['HTTP_ACCEPT'] ?? '', 'application/json')) {
        header('Content-Type: application/json; charset=UTF-8');
        echo json_encode(['ok' => $status === 200, 'message' => $message, 'errors' => (object)$errors], JSON_UNESCAPED_UNICODE);
    } else {
        header('Content-Type: text/html; charset=UTF-8');
        header("Content-Security-Policy: default-src 'self'; form-action 'self'; base-uri 'none'; frame-ancestors 'none'");
        echo '<!doctype html><html lang="pt-BR"><meta charset="utf-8"><meta name="viewport" content="width=device-width, initial-scale=1"><title>Contato · codigodalmazzo</title><link rel="stylesheet" href="../../styles/main.css"><main class="section container stack"><h1>Contato</h1><p>' . escapeText($message) . '</p>';
        if ($data && $status !== 200) echo retryForm($data, $errors);
        echo '<a href="../../index.html#contato">Voltar aos canais de contato</a></main></html>';
    }
    exit;
}
