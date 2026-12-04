# Identidade e temas

A marca provisória usa o nome codigodalmazzo em DM Sans. A Home combina um título editorial com uma prancha de estudo geométrico. As três formas originais acompanham a empresa, o Studio e a Tech. O visitante pode alternar a forma da Home pelos botões da legenda.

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

A família DM Sans está hospedada localmente, com o subconjunto latino e a licença em `assets/fonts/`. A iconografia utiliza os caminhos de Font Awesome Free 6.7.2 em um sprite local, conforme a instrução de iconografia da sessão. O tamanho usa `--icon-size` e a cor herda `currentColor`. A atribuição acompanha o sprite, o favicon e o pacote. [Licença Font Awesome Free](https://fontawesome.com/license/free)

As imagens WebP têm versões de 480 e 960 pixels de largura. O HTML informa o tamanho intrínseco e permite ao navegador escolher via `srcset`. Para editar a geometria, a ferramenta opcional `tools/render_studies.py` descreve as superfícies e as lâminas. A regeneração usa uma instalação de Python que já disponha de Pillow e NumPy. Os arquivos de imagem já estão prontos para servir.
