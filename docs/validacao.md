# Validação da primeira versão

Verificação local em 4 de dezembro de 2026, com servidor HTTP restrito ao endereço de loopback.

| Verificação | Resultado observado |
| --- | --- |
| Rotas | Home, Studio, Tech e catálogo carregados no Chrome e no Edge. Títulos individuais, um H1 por página, descrição, Open Graph e IDs únicos. |
| Navegação | 34 destinos distintos de links examinados, incluindo âncoras e caminhos de subpáginas. Os símbolos usados pelos SVGs existem no sprite. |
| Layout | Verificação de overflow horizontal em 320 × 640, 360 × 800, 768 × 1024, 1024 × 768, 1440 × 900 e 2560 × 1080. |
| Conferência visual | Inspeção das capturas das quatro rotas em 360, 768 e 1440 px. Revisão da abertura, divisões, formulário e cena cinética também no tema escuro. |
| Teclado | Link de salto, menu com Enter, saída por Escape e retorno de foco, navegação por âncora, accordion e diálogo do catálogo. |
| Temas | Tema escuro preservado ao mudar de página e recarregar. Preferência do sistema respeitada. Alternância funcional em sessão com armazenamento bloqueado. |
| Movimento | Progresso, convergência, pausa central e dispersão nos dois sentidos, em desktop e celular. Pausa manual da faixa e layout estático com movimento reduzido. |
| Conteúdo sem JavaScript | Títulos, conteúdo institucional, menu nativo e links do rodapé disponíveis nas quatro rotas. Tema escuro automático confirmado. |
| Interações | Troca de estudos geométricos nos dois sentidos. Formulário valida mensagem obrigatória e gera download com o texto digitado. |
| Pacote | Integridade do ZIP conferida. 44 arquivos públicos, com três documentos HTML. Testes das três rotas extraídas em uma subpasta, com 28 destinos de links. |
| SEO de publicação | JSON-LD da organização conferido. Canonical, `og:url`, robots e sitemap com três rotas verificados usando uma URL local de ensaio. O ZIP de entrega usa a configuração sem domínio. |
| Console e rede | As execuções completas por navegador e no pacote extraído terminaram sem erros de console ou respostas HTTP de erro. |

## Desempenho observado

Uma navegação da Home no Chrome, a 1440 × 900, com cache inicial vazio, registrou LCP de 448 ms e CLS de 0,020. A amostra usou o servidor local, sem limitação artificial de CPU ou rede. O navegador registrou 33 requisições e cerca de 228 KiB de conteúdo codificado. Todos os recursos carregados vieram da origem local. A avaliação de campo depende da futura hospedagem, da rede e dos dispositivos reais.

## Reproduzir

Com o servidor da raiz em execução, estes comandos reproduzem as verificações individuais. Em um ensaio concorrente, o servidor local recusou algumas conexões. Os mesmos testes passaram quando executados individualmente.

```powershell
py -B tools/check_site.py http://127.0.0.1:8765/ --screenshots
py -B tools/check_site.py http://127.0.0.1:8765/ --channel msedge
```

Para repetir o ensaio do pacote, extraia o ZIP em uma subpasta servida por HTTP e passe a URL dessa subpasta a `tools/check_site.py` com `--public`. A verificação usa Playwright para Python e navegadores já instalados. Esses recursos são opcionais e pertencem apenas ao ambiente de teste.

As dimensões móveis e ultrawide foram emuladas em navegadores de desktop. Permanecem fora desta verificação a experiência em aparelhos físicos, Safari, Firefox, leitores de tela e uma auditoria completa de conformidade WCAG 2.2 AA.
