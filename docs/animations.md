# Movimento e rolagem

| Momento | Técnica e comportamento |
| --- | --- |
| Abertura | `data-arrive` aplica opacidade e deslocamento vertical curto. `--arrival-delay` escalona as linhas do título. |
| Entrada na viewport | `data-reveal` usa IntersectionObserver e executa uma entrada por elemento. Um contêiner `data-stagger` acrescenta um intervalo de 70 ms entre os filhos diretos. O conteúdo começa visível no HTML. |
| Leitura da página | A barra fixa usa `scaleX` com o progresso entre o topo e o fim do documento. |
| Faixa de especialidades | Duas cópias de largura igual permitem repetir o percurso sem salto. A cópia adicional fica oculta para leitores de tela. A pausa é um botão nativo; fora da viewport, o observer suspende a animação. |
| Composição cinética | O painel usa `position: sticky`. As palavras convergem com deslocamento, rotação, escala e opacidade até 38% do percurso. Permanecem alinhadas até 66% e depois se dispersam. A rolagem inversa percorre a mesma sequência. |
| Interação | Botões, links, accordions e controles da galeria respondem ao ponteiro ou teclado. A galeria avança apenas sob comando. |

O módulo `scripts/animations/scroll.js` calcula a extensão da página e a faixa de cada cena quando o layout muda. Um listener passivo solicita no máximo uma atualização pendente por frame. O CSS transforma as palavras a partir de variáveis; o JavaScript atualiza somente os valores de progresso. As palavras ficam centralizadas e a amplitude lateral diminui com a largura da tela.

Com movimento reduzido, a faixa quebra em linhas estáticas e os textos cinéticos seguem o fluxo da página. O painel sticky também fica estático em telas muito baixas. Sem JavaScript, navegação, conteúdo, primeira geometria e serviços permanecem disponíveis. Para uma nova cena, use o HTML da cena cinética do catálogo e preserve o painel como primeiro filho de `[data-kinetic]`.
