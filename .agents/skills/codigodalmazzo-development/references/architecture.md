# Arquitetura e componentes

## Rotas e organização
A raiz do site apresenta software, SaaS, web e design; `studio/index.html` apresenta marketing e criação; `tech/index.html` apresenta infraestrutura e suporte. `design-system/index.html` é catálogo de desenvolvimento, fora da navegação comercial e do sitemap, com noindex (não é controle de acesso).

Estrutura proposta, não uma obrigação de criar diretórios vazios:

```text
index.html
studio/index.html
tech/index.html
styles/{reset,variaveis,typography,base,layout,utilities,animations,themes,main}.css
scripts/main.js
scripts/core/
scripts/animations/
components/<nome>/<nome>.html
components/<nome>/<nome>.css
components/<nome>/<nome>.js
pages/home.css
pages/home.js
assets/{images,icons,fonts,videos}/
vendor/lucide/
design-system/index.html
docs/
README.md
```

Preserve a estrutura efetivamente adotada no repositório quando ela já existir. Estilos e scripts particulares de Studio e Tech podem ficar ao lado das respectivas páginas. Não reorganize por preferência pessoal durante uma tarefa pequena.

## CSS
- Separe reset, tokens, tipografia, base, layout, utilitários, temas e animações conforme necessidade real.
- Use BEM ou convenção já estabelecida; escopo por classes raiz de componente/página. `@layer` pode organizar precedência; `@scope` é opcional, com fallback quando necessário.
- Evite seletores globais que contaminem outras páginas, `!important` sem justificativa e valores duplicados. Preserve estados focus-visible, disabled e active.

## Componentes
- Header, footer, menu desktop/mobile, switcher de tema, botões, cards, tabelas, formulários, inputs, badges, modal, accordion, breadcrumbs, títulos de seção, marquee e barra de progresso são candidatos à reutilização.
- Consulte o catálogo e componentes existentes primeiro. Use variantes, não cópias. Ex.: button primary, secondary, outline, ghost, icon; card base para serviço, projeto e colaborador.
- Cada pasta contém HTML/CSS/JS apenas se útil. Componentes puramente visuais não precisam de JS. Fragmentos de exemplo podem documentar componentes sem impor carregamento via JS.
- Use estratégia nativa consistente: markup semântico estático para conteúdo essencial, templates ou módulos para comportamento, custom elements/fragmentos via fetch somente quando apropriado. Preserve links e navegação essencial sem JS; evite depender de fetch para toda a página. Não mude a estratégia já documentada sem motivo.
- Ao usar fetch, valide response.ok, trate falhas e resolva URLs por base explícita/import.meta.url quando pertinente. Inicialize comportamentos depois de inserir markup. Evite eventos duplicados e IDs repetidos.
- Teste caminhos e assets na raiz, rotas internas e publicação em subdiretório quando suportada. Não presuma que `/` sempre aponta para a pasta do projeto.
- Módulos devem tolerar páginas onde seu componente não está presente. Evite globais desnecessários e listeners duplicados; limpe observers/loops quando necessário. Não injete dados não confiáveis em innerHTML.

## Execução e manutenção
Use servidor HTTP local (Live Server ou `python -m http.server 8000` na raiz, se Python estiver instalado). `file://` não é ambiente de teste confiável para ES Modules ou fetch. Não exija Node em produção. Preserve os scripts e comandos existentes; não instale ferramentas adicionais sem autorização.
Documente decisões arquiteturais, como criar páginas/componentes, configurar tokens, rodar e publicar. Não inclua segredos ou caminhos absolutos da máquina no código publicado.
