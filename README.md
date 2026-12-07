# codigodalmazzo

Website institucional da codigodalmazzo, empresa de software, design, marketing digital e serviços de TI com gestão horizontal. A Home apresenta o ecossistema. O Studio reúne marketing e produção criativa. A Tech apresenta infraestrutura, manutenção e suporte.

## Executar localmente

Abra a pasta do repositório no VS Code. Se a extensão Live Server já estiver disponível, abra o `index.html` da raiz com **Open with Live Server**. Outra opção no Windows é executar o comando abaixo no terminal da raiz.

```powershell
py -B -m http.server 8765 --bind 127.0.0.1
```

Acesse a [Home](http://127.0.0.1:8765/), o [Studio](http://127.0.0.1:8765/studio/), a [Tech](http://127.0.0.1:8765/tech/) ou o [Design System interno](http://127.0.0.1:8765/design-system/). Use Ctrl+C para encerrar um servidor iniciado no terminal. Em ambientes com o comando `python3`, ele pode substituir `py`. O servidor HTTP permite carregar ES Modules e o sprite SVG na mesma origem.

## Organização

| Caminho | Conteúdo |
| --- | --- |
| `index.html`, `services.html`, `studio/`, `tech/` | Rotas comerciais em HTML5 semântico |
| `design-system/` | Catálogo interno de tokens, componentes e movimento |
| `styles/`, `pages/` | CSS em camadas, tokens globais, estilos de página e galeria da Home |
| `components/` | Fragmentos compartilhados, estilos e comportamentos específicos |
| `scripts/` | Inicialização Vanilla JS, tema e animações com APIs nativas |
| `assets/` | Fonte DM Sans, ícones Lucide, licenças e formas vetoriais da marca |
| `tools/` | Utilitários locais de autoria, sincronização, teste e empacotamento |
| `docs/` | Decisões e instruções de manutenção |

## Trabalhar no projeto

A [página de serviços](services.html) e os accordions da Home compartilham o cadastro em `components/services/catalog.json`. Cada especialidade possui um resumo, uma descrição comercial e uma lista de serviços. Os produtos referenciam o portfólio pelo slug e usam seu nome, estágio e endereço. Após editar os cadastros, execute `py -B tools/sync_components.py`.

- **Nova página ou componente.** Siga os exemplos de Studio e Tech. Edite o fragmento compartilhado em `components/` e sincronize com `py -B tools/sync_components.py`. [Arquitetura](docs/architecture.md) e [componentes](docs/components.md)
- **Tema e identidade.** O botão no cabeçalho alterna o tema. Edite os primitivos e tokens em `styles/variaveis.css` e o mapeamento escuro em `styles/themes.css`. Confira as mudanças no catálogo. [Design System](docs/design-system.md)
- **Animações.** Use `data-reveal` nos elementos e `data-stagger` no grupo. O catálogo inclui a cena sticky usada na Home. [Movimento](docs/animations.md)
- **Portfólio.** Cadastre os projetos em `components/portfolio/projects.json` e sincronize as páginas. A prévia local inclui os trabalhos em revisão. O ZIP seleciona somente fichas e imagens aprovadas. [Cadastro, fontes e autorização](docs/portfolio.md)
- **Validação.** Com o servidor ativo e o Playwright para Python e Chrome já disponíveis, execute `py -B tools/check_site.py http://127.0.0.1:8765/ --screenshots`. A opção de capturas grava em `.verificacao/`. [Testes da primeira versão](docs/validacao.md)

## Preparar o pacote de publicação

```powershell
py -B tools/sync_components.py
py -B tools/package_site.py
```

O arquivo `publicacao/codigodalmazzo.zip` contém a lista permitida de arquivos públicos. O site funciona em hospedagem estática que sirva `index.html`, CSS, JavaScript e assets, inclusive dentro de uma subpasta. Quando o endereço de produção estiver confirmado, passe-o em `--base-url` para gerar as URLs canônicas e o sitemap. Para publicar em uma etapa futura, extraia o conteúdo do ZIP no diretório público da hospedagem.

## Conteúdo pendente

Os estudos geométricos são ilustrações da identidade provisória. A publicação de cases, marcas e perfis depende de material real autorizado. O envio do formulário depende da configuração privada de SMTP na hospedagem PHP. Consulte [Contato e publicação na HostGator](docs/contato.md).
