# Design System e direção visual

## Identidade
Marca textual provisória `codigodalmazzo`; Studio e Tech compartilham o sistema. Estética editorial contemporânea, Swiss Design, brutalismo digital moderado, geometria abstrata, tipografia expressiva, espaços negativos e grids claros. Evite aparência genérica, excesso de cards arredondados, ornamentos sem função e gradientes coloridos. Logotipo definitivo e cores de destaque dependem de decisão do usuário.

## Tokens e temas
`variaveis.css` concentra tokens primitivos e semânticos. Valores são exemplos iniciais, não substitua os existentes sem necessidade.
- Primitivos: preto, branco, escala de cinza.
- Semânticos: `--color-background`, `--color-surface`, `--color-text-primary`, `--color-text-secondary`, `--color-border`, `--color-accent`, `--color-accent-contrast`, `--color-focus`.
- Escalas: tipografia, pesos, espaçamento, dimensões, containers, radius, sombra, opacidade, z-index, tamanho de ícones, duração e easing de animações.
- Tema claro: fundo branco, texto preto. Escuro: fundo preto, texto branco. Superfícies secundárias cinza adequadas ao contraste. Cores de destaque inicialmente monocromáticas.
- Componentes consomem tokens semânticos; futuras alterações de cor devem ser centralizadas.
- Use `data-theme` ou convenção existente e `color-scheme`; respeite preferência do sistema até haver escolha manual. Persista escolha em localStorage com tratamento de indisponibilidade. Inicialize antes da pintura quando viável para evitar flash. Sincronize entre páginas e exponha estado acessível no alternador.

## Tipografia e iconografia
Use escalas fluidas (clamp) e hierarquia clara. Preserve legibilidade, quebras naturais e largura de leitura. Prefira fontes locais ou sistema; licenças devem permitir o uso.
Lucide SVG é o padrão: `currentColor`, tamanhos/stroke coerentes, versão fixa ou SVG local, licença preservada. Ícones decorativos recebem aria-hidden; botões apenas com ícone precisam de nome acessível. Não misture bibliotecas nem use emoji como ícone funcional.

## Responsividade e interação
Mobile-first, Grid/Flexbox, unidades relativas, media queries; container queries quando úteis. Use svh/dvh com fallbacks onde pertinente. Não corte conteúdo ou masque overflow global para ocultar erro de layout. Hover não é requisito para acessar conteúdo. Mantenha foco visível, ordem natural de tabulação e alvos de interação adequados. Objetivo WCAG 2.2 AA; não declare conformidade sem auditoria.

## Catálogo interno
Ao alterar componentes compartilhados, atualize seu exemplo real em `/design-system/` se existente. Mostre tokens, títulos, botões, cards, tabelas, inputs, ícones, estados, temas e animações pertinentes. Reutilize os mesmos assets do site, sem versões paralelas. Não adicione a página ao sitemap comercial; noindex não protege conteúdo privado.
