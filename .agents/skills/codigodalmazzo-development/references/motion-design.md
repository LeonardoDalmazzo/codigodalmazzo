# Motion Design — referência Aishiteru

## Origem e limites
Referência original fornecida: `C:\Users\ADML\Desktop\repositories\onGitHub\Aishiteru\eu-te-amo-site\` (`index.html`, `style.css`, `script.js`). O caminho é apenas informativo e pode não existir em outra máquina. Não modifique o projeto de referência. Esta descrição deriva da leitura dos três arquivos; não representa validação visual. Transfira técnicas e posicionamento, nunca temática romântica, cores, textos ou emojis.

## Catálogo de efeitos e viewport
| Efeito | Localização/comportamento original | Adaptação sugerida |
|---|---|---|
| Scroll progress | `.page-progress`, fixa na borda superior; largura acompanha scroll | Linha monocromática discreta |
| Ambient background | `.ambient`, manchas fixas nas laterais e parte inferior, blur estático | Geometria/iluminação neutra opcional |
| Floating particles | `.floaties` fixa; `rise` sobe da borda inferior e sai pelo topo | Formas abstratas esparsas, somente se necessário |
| Staggered hero entrance | `.hero-title-line`, centro do hero; `hero-arrive` fade + translateY + scale + blur, segunda linha após 180 ms | Títulos com entrada escalonada |
| Floating & orbit | `.hero-sticker`, laterais; `.orbit` atrás do título com rotações opostas | Formas geométricas, anéis ou linhas discretos |
| Scroll indicator | `.hero-scroll-note`, centro inferior do hero | Indicador de rolagem acessível quando interativo |
| Marquee | `.marquee-band`, faixa após hero; trilha se move para esquerda | Serviços/tecnologias; pausa e versão estática |
| Scroll reveal | `.reveal`, IntersectionObserver; entra por lados, cima, baixo, diagonais, zoom e rotação 2D; executa uma vez | Seções/cards com stagger local |
| Kinetic typography | `.kinetic-section` de 235vh, `.kinetic-sticky` de 100svh; palavras convergem no centro e depois dispersam | Mensagem institucional em uma seção sticky |
| Spatial reveal | `.note-scene`, cards nos cantos e elemento central pulsante | Composição editorial de serviços ou valores |
| Pop-in | `.central-card`, centro da seção; escala e rotação | Destaque de projeto ou CTA, se adequado |
| Modal | `.modal`, centro da viewport; backdrop escurecido/desfocado, escala e translação; confetes opcionais sobre a camada | Modal acessível, sem confete por padrão |
| Microinteractions | Botões/cards: hover, sombra, escala, active | Feedback discreto e equivalente por teclado |

No original, `script.js` tenta parallax em `.hero-sticker` por `style.translate`, mas o keyframe `sticker-float` controla `translate` enquanto ativo. Não copie esse conflito. A classe `flip-in` representa rotação 2D, não flip 3D. Efeitos opcionais não são uma lista obrigatória.

## Implementação modular
- Animações de entrada: CSS + IntersectionObserver; mantenha conteúdo visível por padrão e habilite o estado inicial oculto apenas após inicialização bem-sucedida. Reveal pode executar uma vez; preserve links focáveis.
- Scroll-driven: CSS scroll/view timeline com detecção de suporte ou JS com listener passivo e requestAnimationFrame. Evite executar dois motores sobre a mesma propriedade. Use progresso normalizado 0..1 com clamp. Calcule dimensões com resize quando necessário, separe leituras e escritas de layout.
- Sticky: wrapper mais alto que viewport; painel sticky com top ajustado para header quando existir. Evite ancestrais com overflow que quebrem sticky. Preserve scroll natural e conteúdo estático como fallback.
- Tipografia cinética: entrada dispersa -> convergência -> pausa legível -> saída. Também pode usar zoom-in a partir do centro ou zoom-out de fora para o centro. O conteúdo deve permanecer legível e não ultrapassar limites de forma acidental; em mobile, adapte composição e amplitude.
- Loops: CSS keyframes, pausa quando fora da tela ou aba inativa quando pertinente; controle de pausa para movimento contínuo relevante. Não gere elementos indefinidamente; limite quantidade e limpe ao fim.
- Microinterações: transições breves, hover/active/focus-visible coerentes. Não anime propriedades de layout sem motivo; prefira transform e opacity. Blur e sombras extensas podem custar desempenho.
- Atributos sugeridos: `data-reveal="fade-up"`, `data-reveal="fade-left"`, `data-reveal="zoom-in"`, `data-stagger`, `data-parallax`, `data-scroll-driven`; preserve convenções existentes.
- Componha efeitos em wrappers independentes ou tokens de transformação; não deixe CSS e JS competirem pelo mesmo transform/translate.
- `prefers-reduced-motion: reduce`: remover loops e deslocamentos desnecessários, deixar conteúdo visível e reduzir/desativar sticky cinético com layout estático quando pertinente. Respeite mudanças de preferência quando a arquitetura permitir.

## Verificação
Teste início, centro e fim de cada animação; rolagem nos dois sentidos; resize; touch; navegação por âncoras; movimento reduzido; ausência de JS. Verifique clipping e overflow em telas estreitas e estabilidade de layout. Não introduza scroll hijacking.
