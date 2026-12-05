# Conteúdo, SEO e critérios de qualidade

## Conteúdo empresarial
- Home `/`: marca guarda-chuva; software, SaaS, web, websites, landing pages, sistemas, integrações, automações, hospedagem e design UI/UX. Serviços adicionais são propostas a validar.
- Studio `/studio/`: marketing digital, Google Ads, Meta Ads, TikTok Ads, SEO, criação de conteúdo/postagens, edição de vídeo (YouTube, Reels, Shorts), analytics e dashboards. Não apresente certificações ou capacidade não confirmada.
- Tech `/tech/`: infraestrutura, redes, manutenção, diagnóstico, montagem, instalação, upgrades, suporte, armazenamento e backup. Valide ofertas antes de apresentá-las como compromissos comerciais.
- Home deve comportar header, hero, sobre nós, serviços/divisões, portfólio, clientes, colaboradores, metodologia, contato e footer. Marquee e seção cinética são recursos previstos, não obrigatórios em toda página.
- Modelo de gestão horizontal e colaborativa; não descreva como cooperativa ou invente estrutura jurídica, cargos ou hierarquia.
- Projetos: título, categoria, descrição, tecnologias, serviços, imagem e link real; resultados somente com evidência. Clientes e colaboradores: dados confirmados e autorizados; não fabrique nomes, depoimentos, logos, números ou contatos. Placeholders devem estar identificados. Não publique textos de exemplo como dados reais.
- Contato: canais fornecidos e formulário modular quando solicitado. Sem backend, informe indisponibilidade de envio; nunca simule sucesso. Não acrescente rastreamento, pixels, cookies publicitários ou serviços de terceiros sem pedido.

## SEO e desempenho
- HTML inicial rastreável; títulos semânticos, H1 coerente, meta title/description próprios, links internos válidos, alt adequado, Open Graph com dados reais. Canonical, sitemap e robots dependem do domínio e ambiente definidos; não invente URLs oficiais. Dados estruturados apenas com informações verdadeiras.
- Preserve Core Web Vitals como objetivo. Imagens dimensionadas e responsivas, lazy load fora da primeira dobra, fontes eficientes, JS modular, poucos loops, animações baseadas em transform/opacity quando adequadas. Não declare pontuação ou ganhos sem medição.

## Verificações proporcionais ao escopo
1. Inspecione diff, caminhos, sintaxe e uso de tokens; procure referências quebradas e regressões. Rode verificações já existentes no repositório.
2. Se possível, sirva o projeto via HTTP e abra as rotas alteradas e dependentes. Confira erros de console/rede e navegação; teste links raiz/subpáginas.
3. Para mudanças de interface, use como amostra viewports 360x800, 768x1024, 1440x900 (ajuste conforme tarefa). Verifique overflow, texto cortado, menu, header/footer, estado de foco e layout.
4. Confira light/dark, preferência persistida entre páginas, tema do sistema, reduced motion, teclado e comportamento sem JS para conteúdo essencial. Teste modais e menus com foco, Escape e retorno ao acionador quando aplicável. Teste envio real somente se integração e autorização existirem.
5. Para alterações em componentes comuns, confira suas variantes no Design System e consumidores afetados. Para mudanças SEO, confira HTML renderizado e metadados. Para animação, teste início/meio/fim, scroll reverso e mobile.
6. Documente comandos e resultado (passou/falhou/não executado). Não declare auditoria visual, WCAG ou desempenho que não ocorreu. Se não houver navegador disponível, indique a limitação e forneça roteiro de validação manual.
