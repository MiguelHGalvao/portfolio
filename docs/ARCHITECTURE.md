# Arquitetura e leitura do código

O visitante recebe HTML pronto. Um build gera a página inicial, as páginas internas, as fichas de projeto, os arquivos de descoberta e a página 404. Isso elimina um processo Python permanentemente ligado e permite revisar o site em qualquer servidor estático com domínio na raiz.

| Camada | Responsabilidade |
|---|---|
| content | JSON para campos repetidos. Markdown para narrativas. |
| app/content.py | Carregamento UTF-8, slugs, endereços e Markdown restrito. |
| app/build.py | Rotas de pages.json, renderização Jinja, sitemap e RSS. |
| app/templates | base.html define a moldura. pages contém o corpo de cada rota. components contém cartões e controles compartilhados. |
| app/static | CSS, JavaScript, imagens WebP, monograma e fontes locais. |
| app/github.py | Coleta opcional de metadados de projetos selecionados. |
| app/preview.py | Servidor local com HTTP 404 e os cabeçalhos da hospedagem proposta. |
| config, scripts, tests | Cabeçalhos, operações de manutenção e testes. |
| dist | Resultado descartável do build. Somente este diretório deve chegar à hospedagem. |

## Flask e Jinja

Em Flask, uma rota como `@app.get("/sobre/")` executaria uma função Python a cada visita, e `render_template` produziria o HTML com Jinja. Neste projeto os caminhos são conhecidos de antemão. O gerador percorre as rotas uma vez e escreve, por exemplo, dist/sobre/index.html. A decisão economiza uma dependência de aplicação e simplifica a publicação.

Em templates/pages/inicio.html, `{{ profile.role }}` exibe o posicionamento de profile.json. O laço `{% for p in projects[:2] %}` escolhe os dois primeiros projetos na ordem editorial. O macro card em components/cards.html define o cartão usado pela página inicial e pelo catálogo. StrictUndefined detecta campos ausentes durante a geração.

## CSS e JavaScript

Em base.css, `--paper` define a cor do fundo. O atributo data-theme altera as variáveis e a preferência do sistema cobre a primeira visita. layout.css controla os grids e a impressão A4. O navegador baixa os recursos do mesmo host.

O catálogo contém todos os cartões no HTML. O script site.js compara o texto digitado e os campos data-area e data-status, alterna hidden e atualiza uma região de status. Sem JavaScript, o visitante percorre todos os cartões e links. O dialog nativo gerencia foco modal. A página /busca/ oferece um índice navegável.

## Build e dependências

Jinja2 usa MarkupSafe para escape. markdown-it-py usa mdurl e renderiza o subconjunto editorial. Pytest verifica os contratos, Playwright dirige o navegador e Ruff verifica e formata Python. O gerador de ilustrações usa Pillow apenas para redesenhar as imagens já versionadas.

O gerador prepara os arquivos em uma pasta temporária antes de copiá-los para dist e remove rotas antigas listadas no manifesto. Cada job de publicação deve usar seu próprio checkout e diretório de saída. A publicação usa um artefato completo após o sucesso da validação.

## Idiomas

LOCALE define o idioma público inicial. Há uma única árvore pt-BR. Para inglês, adicionar catálogo editorial revisado, traduzir rótulos compartilhados e gerar caminhos /en/ completos com canonical, sitemap, RSS e hreflang correspondentes. O conteúdo pessoal e os slugs são dados independentes dos estilos e do comportamento.
