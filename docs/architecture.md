# Arquitetura

## Entrega estática

A Home e `services.html` estão na raiz. Studio e Tech têm diretórios com um `index.html` próprio. Links relativos preservam a navegação quando toda a estrutura é copiada para uma subpasta. O conteúdo, a navegação, os títulos e os metadados já estão na resposta HTML.

O catálogo `design-system/` usa os mesmos estilos e módulos das rotas públicas. A diretiva `noindex` orienta rastreadores. Controle de acesso exige configuração do servidor. O catálogo fica fora do pacote comercial.

## Composição das páginas

As regiões `<!-- shared:header -->`, `<!-- shared:footer -->` e `<!-- shared:contact -->` delimitam cópias estáticas geradas a partir de `components/`. Os modelos de acervo usam a região `archive` no catálogo. Altere o fragmento original e execute `py -B tools/sync_components.py`. Repetir o comando preserva o resultado. O marcador `{{root}}` recebe o caminho relativo até a raiz do site. IDs de formulário pressupõem uma instância do componente por página.

Para criar uma rota, copie a estrutura de uma página interna, atualize o título, a descrição, o Open Graph, o H1, o conteúdo e os caminhos dos assets. Cadastre a rota em `PAGES` no sincronizador. Se for pública, registre-a também em `ROUTES` no empacotador e em `PUBLIC` na verificação de navegador.

Os perfis de `team/` são gerados pelo mesmo sincronizador a partir de `components/team/profile.html` e `members.json`. O cadastro fornece as rotas individuais ao sincronizador, ao empacotador e aos testes de navegador. Edite os [componentes e dados da equipe](components.md) para atualizar essas páginas.

## CSS e JavaScript

O sincronizador usa `ServiceCatalog` em `tools/services.py` para compor o resumo da Home, o índice geométrico, o catálogo por divisão e as chamadas dos produtos. O cadastro de especialidades associa cada área à sua forma, ao destino institucional e aos produtos do portfólio. Os links comerciais incluem os dois SaaS indicados pela empresa. A seleção de fichas completas e capturas do portfólio no ZIP continua condicionada a `publicationStatus`.

`styles/main.css` declara a ordem das camadas e importa a fundação e os componentes. Os estilos de Home e de divisões usam a camada `pages`. O catálogo importa os estilos de tabela e diálogo utilizados apenas nele.

O script pequeno `theme-initial.js` lê a preferência antes do CSS. O módulo `scripts/main.js` inicializa os comportamentos após a análise do HTML. Cada inicializador atua somente sobre as instâncias presentes. Os módulos específicos da galeria e do catálogo são carregados nas respectivas páginas.

## Pacote público

`tools/package_site.py` trabalha com uma lista explícita de arquivos de runtime. Registre novos recursos públicos em `ASSETS`. O ZIP inclui a Home, Serviços, Studio, Tech, a página de colaboradores e os perfis individuais com seus recursos, licenças e o `robots.txt`. A geração acontece em um arquivo temporário no destino e a troca do ZIP ocorre quando a escrita termina.

A opção `--base-url` aceita a URL confirmada de produção, inclusive com subdiretório. Com ela, o empacotador acrescenta canonical, `og:url` e um sitemap com Home, Serviços, Studio e Tech. As rotas de `team/` usam `noindex`. O endereço do sitemap também entra no `robots.txt`. Em hospedagem por subpasta, a configuração de rastreamento da origem deve ser coordenada com o arquivo `robots.txt` da raiz do domínio.
