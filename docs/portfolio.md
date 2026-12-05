# Portfólio editorial

A Home e o Design System exibem o mesmo catálogo. As fichas, seus links e o índice já estão no HTML que o navegador recebe. A ordem de leitura e a numeração seguem a ordem de `components/portfolio/projects.json`.

## Fontes e atribuição

Os caminhos da tabela se referem aos repositórios locais de consulta. A descrição dos serviços de marketing também considera o briefing do responsável. O catálogo não apresenta indicadores comerciais quantitativos.

| Trabalho | Evidência consultada e material utilizado | Atribuição na ficha |
| --- | --- | --- |
| LocTubo | Site e landing page de locação de andaimes. Capturas do catálogo no desktop e da página de campanha no celular. A busca, os filtros e o contato pelo WhatsApp são visíveis no projeto. SEO, Google Ads e dashboards constam do briefing. | Experiência profissional dos colaboradores |
| Aryá Mecânica | Site de oficina de motocicletas, galeria, apresentação de serviços e formulário com processamento em PHP. Capturas desktop e mobile do site. | Experiência profissional dos colaboradores |
| Podologia Sandra Barreto | Site do consultório, tratamentos, conteúdo regional e agendamento por WhatsApp. Capturas desktop e mobile. Serviços de mensuração, mídia paga e gestão da hospedagem descritos no briefing. | Experiência profissional dos colaboradores |
| Hospedagem gerenciada | Página de Leonardo Dalmazzo em `pages/hospedagem-de-sites.html`. Apresenta HTTPS, backup, publicação de versões, planos e condições. Capturas desktop e mobile da oferta. | Serviço próprio de Leonardo Dalmazzo |
| The Oficina System | Projeto .NET/Blazor, arquivos de persistência, páginas e manual do ERP/CRM de oficinas. Foram usados o índice desktop e um capítulo mobile do manual em `artifacts/documentacao/`. | Produto próprio em desenvolvimento |
| 3Finances | Projeto Blazor Server, componentes de lançamentos, categorias, autenticação e configuração de EF Core. Imagens de boas-vindas e entrada do acervo do portfólio profissional. | Produto próprio em desenvolvimento |

A página `Leonardo-Dalmazzo/projects.html` foi usada para conferir descrições anteriores, galerias, categorias e links. Os sistemas de acesso restrito desse acervo ficaram fora da seleção. As duas fichas SaaS usam capturas existentes que dispensam expor cadastros, saldos ou sessões autenticadas. Tecnologias da ficha de hospedagem descrevem a página da oferta.

## Composição e navegação

- `components/portfolio/card.html` compõe cada artigo. A primeira imagem ocupa a moldura principal. Uma segunda captura vertical entra na moldura de celular, e uma segunda captura horizontal entra como detalhe. As cores das interfaces são preservadas.
- `components/portfolio/portfolio.html` reúne a introdução, o índice, o atalho para o fim, a área de leitura e os controles. `portfolio.css` usa os tokens de tema existentes. As fichas alternam texto e imagem em desktops e passam para uma coluna em telas estreitas.
- `portfolio.js` ativa a cena sticky a partir de 60 rem de largura e 38 rem de altura, quando a composição cabe na janela e a preferência de movimento permite. A distância percorrida corresponde à largura da faixa que excede a área visível. A seleção, o contador, a barra e o parallax dos mockups acompanham a posição do documento nos dois sentidos.
- Os botões e o seletor nativo deslocam a página para o projeto escolhido e aceitam teclado. O índice também funciona na leitura vertical. O atalho “Pular portfólio” leva ao fim da seção. A entrada do título usa o módulo de reveal compartilhado.
- Em movimento reduzido, telas menores ou sem JavaScript, os artigos permanecem em fluxo normal. Uma seleção pública com um único projeto também usa esse modo.

## Cadastrar um projeto

1. Reserve um `slug` único em letras minúsculas com números e hífens. Em `assets/images/projects/<slug>/`, salve uma ou duas capturas reais otimizadas em WebP. Revise os pixels para remover informações privadas e prefira uma captura de origem que já seja adequada à divulgação.
2. Acrescente um registro a `components/portfolio/projects.json`. Preencha `slug`, `title`, `category`, `nature`, `headline`, `description`, `services`, `technologies`, `caption` e `publicationStatus`. Em `images`, informe `file`, `width`, `height` reais e um `alt` descritivo para cada captura. Use `status` para o estágio do produto.
3. Inclua `websiteUrl` quando houver um destino confirmado. Use `repositoryUrl` somente para um repositório público com divulgação autorizada e `results` somente para resultados documentados. Para um futuro estudo individual, crie a página, inclua-a nas rotas de publicação e então informe `caseStudyUrl`, por exemplo `projetos/loctubo/`, relativo à raiz do site.
4. Execute `py -B tools/sync_components.py` e revise a Home e o Design System via servidor local. Com o servidor ativo, execute `py -B tools/check_site.py http://127.0.0.1:8765/`. A numeração, os controles e a distância de rolagem são calculados a partir da seleção.

## Autorização e pacote público

Os seis registros iniciais têm `publicationStatus` igual a `em-revisao`. Permanecem pendentes de confirmação o uso das marcas, a atribuição profissional ou titularidade, os textos comerciais, os destinos externos e as capturas. A aprovação das telas e da descrição dos dois SaaS também deve considerar seu estágio atual.

Após autorização dos responsáveis por um trabalho, altere o respectivo registro para `aprovado`. Gere o ZIP com `py -B tools/package_site.py`. O empacotador renderiza a seleção pública novamente e inclui apenas as imagens referenciadas por ela. Com zero aprovações, conserva a âncora da seção e apresenta uma mensagem de preparação. Os templates de autoria, o JSON, o catálogo interno e esta documentação ficam fora do ZIP.

## Verificação da primeira seleção

- Chrome e Edge passaram nas quatro rotas locais e em seis larguras de 320 a 2560 px. O teste verifica rolagem para a frente e para trás, fixação e saída do painel, seletor, setas, teclado, atalho para o fim, movimento reduzido e leitura sem JavaScript. Também verifica links internos, carregamento de imagens, erros de console e regressões nos controles existentes.
- A revisão visual cobriu os temas claro e escuro em desktop, tablet e celular emulado. As 12 imagens WebP somam 556.140 bytes.
- O ZIP local com zero aprovações passou nos testes das três rotas públicas. Em uma cópia temporária do catálogo, uma única aprovação incluiu exatamente a ficha e as duas imagens correspondentes no pacote. Um sétimo registro de teste apareceu na prévia sem alterações na lógica do componente.
