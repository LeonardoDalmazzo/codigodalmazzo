---
name: codigodalmazzo-development
description: Desenvolver, modificar ou revisar o website codigodalmazzo, incluindo Home, Studio, Tech, Design System, componentes Vanilla, temas, animações de scroll, responsividade, SEO e acessibilidade. Use para tarefas de código e interface deste repositório; não use para projetos externos ou tarefas comerciais sem alteração técnica.
---

# codigodalmazzo — Desenvolvimento do website

## Objetivo
Evoluir o ecossistema institucional sem perder a identidade, reutilização de componentes ou qualidade técnica. Implementar o escopo pedido, não reconstruir o projeto inteiro a cada solicitação.

## Fluxo de trabalho
1. Inspecione `AGENTS.md`, arquivos afetados, estrutura, documentação e estado Git (quando disponível). Identifique o comportamento existente e restrições da tarefa. Se houver conflito relevante entre instruções e implementação, explique e preserve as alterações não relacionadas.
2. Carregue apenas as referências necessárias, relativas à pasta desta skill:
   - `references/architecture.md`: rotas, componentes, CSS e JavaScript, organização e hospedagem.
   - `references/design-system.md`: identidade monocromática, temas, tipografia, iconografia, UI e acessibilidade.
   - `references/motion-design.md`: efeitos da referência Aishiteru, scroll, sticky, desempenho e movimento reduzido.
   - `references/content-and-quality.md`: conteúdo por divisão, SEO, testes e critérios de aceite.
3. Identifique o menor conjunto de mudanças que entrega o pedido. Priorize componentes, tokens e APIs existentes. Para mudanças maiores, apresente um plano curto e implemente em etapas coerentes.
4. Implemente diretamente no repositório atual. Separe responsabilidades; evite duplicação, arquivos vazios, abstrações antecipadas e dependências novas. Não altere outros projetos nem extrapole o escopo.
5. Atualize a página de Design System e a documentação pertinente quando modificar padrões compartilhados; não crie catálogo paralelo. Mantenha as demais páginas compatíveis.
6. Valide os arquivos e fluxos alterados. Execute as verificações existentes. Se houver navegador disponível, teste as páginas relevantes nos temas e viewports afetados, com teclado e movimento reduzido. Corrija regressões que estejam no escopo.
7. Responda em pt-BR com resumo do que foi implementado, arquivos principais, testes e seus resultados, limitações e próximos passos realmente pendentes. Distinga o que verificou no código do que testou no navegador.

## Regras de implementação
- HTML5 + CSS + JavaScript Vanilla; hospedagem estática sem build obrigatório. Lucide SVG para ícones.
- Design System único para Home, Studio e Tech. Não redefina cores e espaçamentos em componentes sem necessidade; use tokens semânticos. Identidade monocromática até decisão explícita de mudança.
- Use JS como aprimoramento progressivo; HTML inicial contém conteúdo institucional e navegação essenciais.
- Animações intencionais, sem scroll hijacking, sem conflito de transforms e com fallback de movimento reduzido.
- Nunca publique, faça commit/push, altere arquivos de outro projeto ou acrescente integração externa sem solicitação.
- Não invente dados de negócio. Não alegue sucesso de envio sem backend real.

## Definição de pronto
O comportamento pedido foi implementado; os padrões compartilhados foram respeitados; caminhos e interações relevantes foram verificados; não foram introduzidas regressões conhecidas de tema, acessibilidade, responsividade ou conteúdo; resultados de testes e limitações foram comunicados. Se não houver ferramentas para uma verificação, informe-a como não executada.
