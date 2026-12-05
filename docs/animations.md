# Movimento e rolagem

| Momento | Técnica e comportamento |
| --- | --- |
| Abertura | `data-arrive` aplica opacidade e deslocamento vertical curto. `--arrival-delay` escalona as linhas do título. |
| Entrada na viewport | `data-reveal` usa IntersectionObserver e executa uma entrada por elemento. Um contêiner `data-stagger` acrescenta um intervalo de 70 ms entre os filhos diretos. O conteúdo começa visível no HTML. |
| Leitura da página | A barra fixa usa `scaleX` com o progresso entre o topo e o fim do documento. |
| Faixa de especialidades | Duas cópias de largura igual permitem repetir o percurso sem salto. A cópia adicional fica oculta para leitores de tela. A pausa é um botão nativo; fora da viewport, o observer suspende a animação. |
| Composição cinética | O painel usa `position: sticky`. As palavras convergem com deslocamento, rotação, escala e opacidade até 38% do percurso. Permanecem alinhadas até 66% e depois se dispersam. A rolagem inversa percorre a mesma sequência. |
| Estudos geométricos | Na Home, no Studio e na Tech, o mesmo módulo inclina o SVG em perspectiva sobre a moldura fixa. Os botões da Home trocam os estudos com uma fusão de opacidade. O hover revela a cor das linhas em 320 ms. |
| Nossas divisões | Quando as três colunas cabem na viewport, o percurso original ocupa 120svh. O Toro desce da direita entre 10% e 70%, a Hélice sobe entre 20% e 80% e a Torre vem da esquerda entre 30% e 90% desse percurso. O painel permanece fixo por mais 40svh, ajustáveis em `--division-hold` de `pages/home.css`. |
| Interação | Botões, links, accordions e controles da galeria respondem ao ponteiro ou teclado. A galeria avança apenas sob comando. |

O módulo `scripts/animations/scroll.js` calcula a extensão da página e a faixa de cada cena quando o layout muda. Um listener passivo solicita no máximo uma atualização pendente por frame. O CSS transforma as palavras a partir de variáveis; o JavaScript atualiza somente os valores de progresso. As palavras ficam centralizadas e a amplitude lateral diminui com a largura da tela.

Com movimento reduzido, a faixa quebra em linhas estáticas e os textos cinéticos seguem o fluxo da página. O painel sticky também fica estático em telas muito baixas. Sem JavaScript, navegação, conteúdo, primeira geometria e serviços permanecem disponíveis. Para uma nova cena, use o HTML da cena cinética do catálogo e preserve o painel como primeiro filho de `[data-kinetic]`.

Em `pages/divisions.js`, a distância inicial de cada símbolo deriva das bordas de sua moldura e do painel. O SVG se desloca em relação à própria posição de repouso, chegando a uma translação de zero. Durante o percurso, o navegador identifica qual forma está sob as últimas coordenadas do ponteiro depois de aplicar as translações de cada frame. Isso atualiza a cor mesmo com o mouse parado e respeita a sobreposição. Cada card ganha sua área inteira de hover assim que seu símbolo chega. Em uma coluna, com altura insuficiente ou movimento reduzido, os símbolos ficam nos cards e o painel segue o fluxo da página.

### Pintura experimental na Home

O painel de Processo criativo aproveita o mesmo sticky da tipografia. O contato acontece no alinhamento original, após 38% da faixa cinética de 75svh. A partir daí, `--ink-paint` reserva 75svh para ruptura e pintura, e `--ink-hold` reserva 30svh para leitura final. Ambos estão em `pages/ink.css`. Com movimento reduzido, a composição final aparece no fluxo normal. A URL `?tinta=0` permite comparar com a cinética anterior.

Em `index.html`, marque uma única letra com `data-impact`. Em `pages/ink.js`, `surfaces` associa a cada símbolo a borda de chegada, a mira relativa ao longo dela e o ângulo de pintura. O módulo mede o primeiro pixel de tinta dessa borda na fonte atual e posiciona a esfera a um raio desse ponto. A máscara avança no eixo configurado e preenche também a região atrás do impacto. Ajuste a ondulação em `settings.ripple`, a amplitude do splash em `settings.splashScale` e a distribuição das gotas na lista `sprayDrops`.
