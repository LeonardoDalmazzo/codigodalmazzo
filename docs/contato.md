# Contato comercial

A Home e o Design System usam o fragmento em `components/forms/contact.html`. O sincronizador gera os grupos de assunto a partir de `components/forms/subjects.json`. As chaves são estáveis e permitem links como `index.html?assunto=web#contato`. O mesmo catálogo valida o assunto no PHP.

O módulo Team guarda os três números e monta a apresentação, o link e a mensagem editável de WhatsApp durante a sincronização. Para trocar um canal, edite `CHANNELS` em `tools/team.py` e execute `py -B tools/sync_components.py`. Os links funcionam sem JavaScript.

## Executar localmente

Use PHP 8.2 ou superior em uma versão mantida, com OpenSSL, filtros e JSON. No Windows, habilite a extensão OpenSSL no PHP usado pela linha de comando. Confira com `php -m`. Inicie o servidor na raiz do repositório.

```powershell
$env:CONTACT_MAIL_CONFIG = Join-Path $env:LOCALAPPDATA 'codigodalmazzo/contact-private/mail.local.php'
php -S 127.0.0.1:8765 -t .
```

Abra `http://127.0.0.1:8765/#contato`. Sem uma conta SMTP configurada, dados válidos recebem HTTP 503 e continuam no formulário. Campos incorretos recebem 422. Live Server, Python HTTP Server e GitHub Pages servem a interface estática. O processamento exige PHP na mesma origem.

## Configurar o envio na HostGator

1. Ative HTTPS e selecione uma versão mantida de PHP para o domínio no Gerenciador de MultiPHP. Confirme OpenSSL e os certificados de confiança do servidor. [Configuração de PHP da HostGator](https://suporte.hostgator.com.br/hc/pt-br/articles/30807998885395-Como-alterar-a-vers%C3%A3o-do-PHP-na-hospedagem)
2. No cPanel, consulte as configurações seguras da caixa de saída. Copie `config/mail.example.php` para `contact-private/mail.local.php`, um diretório acima do **DocumentRoot** do domínio. Para outra localização, configure a variável de ambiente `CONTACT_MAIL_CONFIG` com o caminho absoluto fora da área pública. A pasta deve ser privada e gravável pelo processo PHP para o controle temporário de tentativas. Use permissões restritas ao usuário da aplicação, por exemplo 0700 na pasta e 0600 no arquivo.
3. Preencha `host`, `port`, `security`, `username` e `password` com os dados da caixa autenticada. Use `smtps` com a porta 465 ou `starttls` com a 587 conforme as instruções da conta. Mantenha a verificação do certificado ativa. [Portas SMTP da HostGator](https://suporte.hostgator.com.br/hc/pt-br/articles/30812710494739-Quais-portas-s%C3%A3o-liberadas-por-padr%C3%A3o-nos-servidores-na-HostGator-Brasil)
4. Configure `from_address` com o endereço da caixa autenticada e `from_name` com o nome de exibição da empresa. Em `recipient`, use o destinatário acordado com a equipe. O arquivo privado local já contém o destinatário provisório. O endereço do visitante entra somente em Reply-To. A substituição do destinatário exige apenas uma alteração no arquivo privado.
5. Em Entregabilidade de e-mail no cPanel, confira os registros recomendados para o domínio do remetente. Publique o DKIM e autorize o provedor no SPF existente no DNS autoritativo. Verifique o alinhamento com From. Configure o DMARC em `_dmarc`, iniciando com monitoramento e revisando relatórios antes de adotar uma política de bloqueio.
6. Gere o pacote com `py -B tools/sync_components.py` e `py -B tools/package_site.py`. Extraia o ZIP em `public_html` ou no DocumentRoot indicado pelo cPanel. O ZIP inclui o endpoint, a biblioteca SMTP e suas licenças. A configuração privada é instalada separadamente. Preserve o filtro de publicação dos projetos.
7. Na homologação, envie uma solicitação controlada e confira caixa de entrada, spam, acentos, texto simples, Reply-To e autenticação nos cabeçalhos. HTTP 200 indica aceitação pelo SMTP. A confirmação de chegada depende da caixa destinatária.

## Operação e privacidade

`api/contact/index.php` recebe POST codificado como formulário, limita o corpo a 64 KiB, valida origem quando informada, tipo, assunto, conteúdo e comprimentos. O honeypot fica fora da navegação. O caminho de origem é reduzido a uma página institucional conhecida. `response.php` responde em JSON ao Fetch ou renderiza uma página HTML com os dados escapados para correção no envio convencional.

`delivery.php` usa PHPMailer 7.4.1 para SMTP autenticado, TLS, MIME e endereçamento de cabeçalhos. As três classes necessárias e a licença LGPL estão em `api/contact/lib/PHPMailer/`. Para atualizar, revise a versão oficial e repita os testes de SMTP. O ícone de marca WhatsApp vem do Font Awesome Free 6.7.2, com licença em `assets/icons/fontawesome-LICENSE.txt`. [PHPMailer](https://github.com/PHPMailer/PHPMailer) · [Font Awesome Free](https://fontawesome.com/license/free)

O limite padrão é de cinco tentativas por IP a cada dez minutos, com até 500 reservas por janela para o site. O arquivo privado `contact-rate.json` usa trava entre processos e identificadores HMAC. Registros vencidos são descartados na próxima atualização. Mensagens idênticas em andamento ou aceitas são bloqueadas na janela. Falhas de transporte liberam a reserva da mensagem e contam como tentativa. O servidor deve manter `display_errors=Off` e limitar POST também na hospedagem. O aplicativo não registra o corpo do formulário em logs.

O conteúdo fica na caixa de atendimento, sem banco de leads. A equipe precisa definir acesso, retenção e exclusão de e-mails e backups, além de publicar a política de privacidade quando aprovada. Contatar a equipe não inscreve visitantes em campanhas.

## Mensuração e catálogo

O módulo dispara CustomEvents no documento: `contact_form_start` no primeiro preenchimento, `contact_form_submit` na tentativa válida no navegador, `contact_form_error` em uma falha de envio e `generate_lead` após confirmação positiva do PHP. `whatsapp_click` indica intenção e recebe apenas método, apelido do canal, posição e divisão da página. Para reutilizar em outra divisão, indique `data-contact-division` no contêiner. Não há tags, cookies publicitários nem transmissão a ferramentas de analytics.

No Design System, use o seletor de prévia para inspecionar foco, preenchimento, campo inválido, botão desabilitado, carregamento e feedback. O hover pode ser verificado nos próprios botões. A prévia de estado não envia e-mail nem dispara conversões.
