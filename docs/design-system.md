# Identidade e temas

A assinatura combina o símbolo da Código Dalmazzo com o nome codigodalmazzo em DM Sans. O cabeçalho, o rodapé e o favicon usam o mesmo arquivo, `assets/icons/site.svg`. O símbolo preserva o traço branco e o fundo `#0F0F0F` em ambos os temas. A Home combina um título editorial com uma prancha de estudo geométrico. As três formas originais acompanham a empresa, o Studio e a Tech. O visitante pode alternar a forma da Home pelos botões da legenda.

## Tokens

| Arquivo | Responsabilidade |
| --- | --- |
| `styles/variaveis.css` | Primitivos monocromáticos, cores semânticas, fontes, tamanhos fluidos, espaçamento, bordas, estados e tempos |
| `styles/themes.css` | Mapeamento de cores do tema escuro e preferência do sistema |
| `styles/typography.css` | Fonte local, títulos, texto introdutório e legendas |
| `styles/layout.css` | Contêiner fluido, seções, colunas e grades |
| `styles/animations.css` | Entrada, progresso e preferência de movimento |

Use tokens semânticos nas regras dos componentes. Para introduzir cor de destaque, redefina `--color-accent`, `--color-accent-contrast`, `--color-hover` e `--color-focus` nos temas e confira os estados no catálogo. A escala `--space-*` controla recuos e intervalos. `--gutter` e `--container` limitam a largura de leitura.

O tema segue o sistema até a primeira escolha manual. O botão indica o estado escuro por `aria-pressed`. A chave `codigodalmazzo.theme` guarda a escolha para a origem. A aplicação também acompanha mudanças de tema em outras abas. Com o armazenamento indisponível, a escolha permanece válida na página atual.

## Recursos gráficos

### Recortes de seção

A classe `.section-surface` pinta o fundo em um pseudo-elemento. Sem atributos, a superfície é retangular. Use `data-cut="top"`, `data-cut="bottom"` ou `data-cut="top bottom"` para escolher as extremidades. A Metodologia aplica o último formato à seção de largura total e usa o contêiner interno para alinhar as duas colunas.

O token `--section-cut-depth` limita o desnível entre 1,25 e 6 rem. Cada extremidade inclinada recebe metade desse desnível como espaço adicional. Para personalizar uma instância, ajuste a profundidade, o recuo de base (`--surface-inset`) ou a cor (`--surface-fill`). Para inverter a diagonal ascendente, use `--surface-direction: -1`. [Exemplos no catálogo](../design-system/index.html#recortes)

### Tipografia e ícones

A família DM Sans está hospedada localmente, com o subconjunto latino e a licença em `assets/fonts/`. Os ícones de interface usam os desenhos do Lucide 0.468.0. O sprite local em `assets/icons/lucide.svg` funciona com HTML estático. A classe `.icon` herda a cor de `currentColor` e aplica os tokens `--icon-size` e `--icon-stroke`. As licenças acompanham o pacote em `assets/icons/LICENSE.txt`. [Lucide Icons](https://lucide.dev/icons/)

## Formas de identificação

Em Serviços, cada forma é um link de índice com nome visível e foco de teclado. Os accordions da Home usam `data-shape` para associar o traço do item aberto à mesma especialidade. As chamadas externas dos produtos usam a seta diagonal Lucide 0.468.0 via CDN como máscara decorativa. O texto do link continua disponível se a imagem externa falhar.

| Área | Forma | Conceito |
| --- | --- | --- |
| codigodalmazzo | Toro | Integração e continuidade |
| Studio | Hélice | Criatividade e movimento |
| Tech | Torre | Estrutura e engenharia |

Cada forma está disponível no catálogo interno, em **Formas da marca**, como SVG com traço escuro e fundo transparente. Preserve as proporções e use traço claro sobre fundos escuros. Os desenhos podem acompanhar a assinatura em propostas, relatórios, vídeos, redes sociais e cartões de visita.

Nos heroes e cards, `--study-ink` define o traço monocromático do tema. Apenas o hover revela os tokens `--toro-hover` (#EF233C), `--helice-hover` (#FF008A) e `--torre-hover` (#7C3AED). A interação de toque conserva a tinta do tema.

As páginas e as peças externas podem usar os mesmos originais de `assets/images/`. Para regenerá-los, execute `py -B tools/render_studies.py`, que usa a biblioteca padrão do Python.
