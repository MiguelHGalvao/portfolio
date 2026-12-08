# Homologação · 7 de dezembro de 2026

**GO para revisão local. NO-GO para a troca de produção.** A versão proposta gera 18 documentos HTML previstos, incluindo cinco estudos de caso e a página 404. O artefato padrão contém noindex e robots restritivo. Para retomar, confira `git status -sb`, execute o build padrão e abra o preview conforme o README.

## Entrega verificável

| Área | Estado observado |
|---|---|
| Histórico | feature/portfolio-v2 parte de 99ede45. O index na raiz e a main preservam o legado. |
| Conteúdo | YouTube & Spotify e Oceanic Clarity com participação e créditos. Laboratório com Brasileirão e CodeForge AI. Três registros de formação com carga horária e conclusão confirmadas. |
| Integrações | GitHub testado com os dois repositórios, cache local e fallback. RSS, busca, paleta, galeria e currículo A4 disponíveis. Analytics opt-in exclusivo de produção. |
| Interface | Revisão em Edge a 390×844, 768×1024 e 1440×900, temas e modo sem JavaScript. Verificação adicional de largura em 320 px e impressão. |
| Verificação | 12 testes Pytest passaram localmente. Incluem navegação, teclado, Markdown restrito, links internos, SEO, ciclo de publicação de artigos, XML e fallback de cache. |
| Segurança | Build de produção executado. pip check, auditoria dos pins no PyPI e varredura de assinaturas executadas. Pytest atualizado após aviso encontrado no primeiro conjunto de dependências. |
| Infraestrutura | Workflow de testes e artefatos preparado. Preview local em app.preview, Cloudflare sem credenciais de publicação disponíveis na sessão. |

## Decisões para Miguel

- Confirmar textos pessoais, participação independente, orientação, colaboração e uso de IA. A reconstrução deste portfólio teve assistência de IA. Não foi atribuída a Miguel como demonstração de domínio autônomo do stack.
- E-mail profissional e retrato confirmados por Miguel. Validar PDF de currículo e artigos antes da publicação. O contato usa Gmail, GitHub e LinkedIn.
- Formação principal confirmada diretamente por Miguel: Python/Fábrica de Programadores (260 h), IA Generativa independente (40 h) e Power BI (32 h), total de 332 h. Conferir datas exatas e certificados antes de publicar documentos. Excluir FGV e IFRS; certificados complementares relevantes ainda aguardam conferência.
- Para SSP-SP, confirmar onde está o relatório, quais imagens podem ser publicadas, os indicadores e os papéis de Mateus De Sousa, Fernando Figaro e Johnny. O repositório de Power BI consultado não comprova esses itens.
- Revisar a seleção do inventário em AUDIT.md. Obter autorização específica para materiais de terceiros e projetos comerciais.

## Antes da produção

Conectar a hospedagem gratuita, gerar e verificar um preview remoto. Conferir DNS no provedor autoritativo, e-mail, HTTPS, redirecionamento www, cache, HTTP 404 e retorno à versão anterior. Obter aprovação explícita antes de merge e DNS. O fallback de GitHub Pages pressupõe domínio na raiz. Nenhum serviço pago foi contratado.

As capturas locais ficam em .cache/screenshots. O CI também está configurado para preservá-las como artefato. A homologação com leitor de tela e a política efetiva de cabeçalhos do provedor ainda precisam de revisão. Consulte DEPLOYMENT.md para o corte e o rollback.

A branch de desenvolvimento foi enviada ao GitHub. O primeiro job identificou que o runner Ubuntu 26.04 não oferece o Python 3.14.5 no setup-python. O workflow agora usa Ubuntu 24.04, disponível no manifesto oficial dessa versão. Os checks e artefatos de cada revisão ficam no [histórico de homologação](https://github.com/MiguelHGalvao/portfolio/actions/workflows/verify.yml?query=branch%3Afeature%2Fportfolio-v2).

## Atualização editorial

Miguel autoavaliou 22 competências em 07/12/2026: 3 avançadas, 5 intermediárias, 9 básicas e 5 desconhecidas. Os níveis são autodeclarados; não incluir HTML5, CSS3, JavaScript, DAX ou Linux/Bash como competências pessoais. A próxima execução de CI deve validar esta atualização; os 12 testes anteriores referem-se ao checkpoint anterior.

## Seleção editorial · 08/12/2026

Participação confirmada diretamente por Miguel: SSP-SP (implementou a maior parte; proposta educacional), YouTube & Spotify, Chatte e CodeForge AI (desenvolvimento em conjunto em propostas educacionais), Finance Dashboard (desenvolvimento em conjunto com IA), Oceanic Clarity, Startup Tycoon e Encanto Moda Íntima (idealização, orientação e validação da implementação assistida por IA). SSP-SP foi incorporado à homologação com captura fornecida e contexto validado pelo proprietário. Encanto será apresentado futuramente pelo portfólio institucional da Bloco Paralelo, após autorização e avaliação de divulgação; Evolua fica excluído. Bloco Paralelo apresentada como iniciativa independente, não empresa formal. Finance Dashboard e Chatte ganham estudos de caso com base nos READMEs; Startup Tycoon integra o laboratório. O build atualizado prevê 18 HTMLs, sujeito à CI.

## SSP-SP · 08/12/2026

Captura original e arquivo PBIX fornecidos pelo proprietário. A captura comprova as visualizações; o modelo interno do PBIX não foi auditado. Valores aproximados exibidos são resultados do exercício, não estatísticas oficiais validadas. Miguel confirmou que as lacunas da base foram mantidas intencionalmente. O PBIX não é distribuído e o link aponta apenas ao material do curso. CI anterior (141b3e7) aprovada; nova revisão sujeita à CI.

## Identidade profissional · 08/12/2026

Miguel escolheu o posicionamento Programação Python | Dados e Business Intelligence e uma biografia profissional com trajetória pessoal. Atualizados o título, introdução, biografia, objetivo e momento atual. Encanto Moda Íntima fica reservado à apresentação institucional futura da Bloco Paralelo, sem estudo de caso pessoal, imagens comerciais ou link público por enquanto. Evolua permanece excluído. Sem alteração de main, DNS ou produção.

## Fotografia e contato · 08/12/2026

Retrato original fornecido pelo proprietário, otimizado em WebP sem metadados, exibido em Início e Sobre, não no currículo. E-mail profissional confirmado. Endereço no domínio próprio ainda não configurado; nenhuma alteração de DNS ou produção. A revisão visual e CI desta atualização seguem pendentes.
