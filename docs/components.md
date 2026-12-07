# Componentes

O catálogo em `design-system/index.html` apresenta instâncias que usam as mesmas classes e o mesmo comportamento das páginas públicas.

| Componente | Implementação e uso |
| --- | --- |
| Header e menu | `components/header/`. O cabeçalho permanece no topo. Ao descer, o fundo ganha transparência. Ao subir, recupera a cor sólida do tema. O mega menu editorial usa `details` e `summary`, com links institucionais e acesso destacado a Studio e Tech. Escape devolve o foco ao acionador. |
| Tema | `scripts/core/theme.js`. Botão nativo com `data-theme-toggle` e estado pressionado acessível. |
| Rodapé | `components/footer/`. Links institucionais, divisões, contato e situação dos documentos legais. |
| Botões e links | `.button`, `.button--outline`, `.button--icon`, `.text-link`. Use `a` para navegação e `button` para ações. |
| Cards | `.card` é a base de serviços e registros. A variante `.division-card` associa toro, hélice e torre à codigodalmazzo, ao Studio e à Tech. `.card--archive` atende às seções editoriais de clientes e colaboradores. |
| Modelos de acervo | `components/cards/models.html`. Exemplos identificados para projetos, clientes e colaboradores. Mostram campos de conteúdo e orientam o uso de imagens e links reais. `.card__logo` oferece uma apresentação monocromática. |
| Prancha geométrica | `components/study/study.css` e `study.js` compartilham perspectiva, inclinação e retorno ao repouso entre os três heroes. `pages/gallery.js` controla a seleção dos estudos na Home. As pranchas e os cards referenciam os contornos originais com SVG `use`. |
| Accordion | `components/accordion/`. Títulos em `summary`; conteúdo em `details`. |
| Contato | `components/forms/`. Campos com validação, envio por PHP e canais de WhatsApp gerados pelo módulo Team. Consulte [Contato](contato.md). |
| Colaboradores | `components/team/`. Cards e perfis estáticos compartilham retrato, alternador de fotografia e área de links pessoais. O cadastro em `members.json` associa cada pessoa à geometria, aos WebP transparentes e aos links. |
| Tabela e diálogo | `components/tables/` e `components/modal/`. O catálogo demonstra cabeçalhos de tabela e diálogo modal nativo com gerenciamento de foco. |

Para criar um componente, comece pelo HTML semântico e pelos tokens existentes. Coloque o CSS em `components/<nome>/` e importe-o na camada `components`. Se houver uma interação, inicialize o módulo na página que a utiliza ou em `scripts/main.js` para comportamentos compartilhados. Acrescente um exemplo ao catálogo e registre os arquivos usados nas rotas públicas na lista do empacotador.

Para concluir um perfil provisório, adicione seu próprio fragmento de biografia junto a `profile.html` e preencha `biography`, `intro`, `description`, `card_bio`, `full_name` e `links` no cadastro, conforme as informações confirmadas. Os destaques do card podem ser definidos em `tags`. Remova `provisional` depois da revisão e execute `py -B tools/sync_components.py` para regenerar as páginas e os cards.

Para publicar um primeiro case, substitua o estado de acervo em preparação por um card com nome, imagem dimensionada e texto alternativo, categoria, descrição, tecnologias e serviços prestados. Inclua URLs verificadas e resultados documentados quando existirem. Para clientes e colaboradores, use imagens e dados autorizados e retire campos sem conteúdo.
