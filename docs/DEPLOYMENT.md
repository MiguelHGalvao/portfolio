# Homologação, domínio e reversão

## Preview local e artefato de CI

Execute o build padrão e `python -m app.preview`. A página inicial responde em http://127.0.0.1:8765/ e URLs inexistentes recebem o documento personalizado com HTTP 404. O workflow verify.yml testa o código e entrega o artefato portfolio-preview para revisão. Os jobs têm apenas contents: read.

## Cloudflare Pages

O site requer apenas hospedagem de arquivos estáticos. Cloudflare Pages aceita diretório de saída e comando de build próprios. A documentação atual também sugere Workers Static Assets para projetos novos. Pages foi escolhido pelo fluxo de preview por branch solicitado e pela ausência de processamento no servidor. [Guia oficial](https://developers.cloudflare.com/pages/framework-guides/deploy-anything/)

1. Com acesso à conta do proprietário, crie um projeto Pages no plano gratuito e conecte apenas este repositório. Defina main como produção. Desabilite deploys automáticos de produção até a aprovação. Habilite previews da branch feature/portfolio-v2. [Previews](https://developers.cloudflare.com/pages/configuration/preview-deployments/)
2. Selecione preset None, raiz do repositório, Python 3.14.5 e saída dist. Use o comando abaixo. A variável CF_PAGES_BRANCH vem da hospedagem. Somente main gera páginas indexáveis. A sincronização usa fallback e pode ser omitida para repetir um build totalmente offline.

   ```sh
   python -m pip install -r requirements.txt && python -m app.github && python -m scripts.cloudflare
   ```
3. Abra a URL efetivamente entregue pela Cloudflare. Confira páginas, canonical, links, 404, cache, X-Robots-Tag, console e navegação mobile. A marca noindex orienta robôs, mas um preview público pode ser visitado por qualquer pessoa com o endereço.
4. Após aprovação explícita, permita o merge e o deploy de main. Revise o artefato e o HTTPS antes de iniciar o corte do domínio.

## DNS e HTTPS

Exporte a zona completa pelo painel autoritativo antes de qualquer alteração. Guarde a cópia fora do repositório. Consultas DNS isoladas não enumeram a zona. Confira NS, A, AAAA, CNAME, MX, TXT, CAA, DKIM, DMARC, verificações e DNSSEC. Ao mover nameservers, replique os registros e coordene DS com o registrador.

Associe miguelgalvao.com.br e www.miguelgalvao.com.br ao projeto no painel. O apex exige zona Cloudflare. Verifique emissão dos certificados. Configure uma Single Redirect Rule para o host www com destino `concat("https://miguelgalvao.com.br", http.request.uri.path)`, 301 e preservação da query. Valide HTTPS e caminho em ambos os hosts. O escopo de DNS é exclusivamente miguelgalvao.com.br. [Domínios personalizados](https://developers.cloudflare.com/pages/configuration/custom-domains/)

## Cache, recuperação e alternativa

O arquivo _headers pede revalidação, adequada aos nomes de assets estáveis. Verifique as respostas reais após cada deploy. Evite uma regra externa de cache longo para HTML. Se necessário, invalide URLs afetadas no cache da zona.

Antes do corte, registre a versão ativa e os registros DNS originais. Se um deploy falhar, selecione o deploy **de produção** anterior em Deployments e use Rollback to this deployment. Na primeira migração, restaure os registros do serviço anterior se preciso. A página GitHub Pages original continua disponível. [Rollback](https://developers.cloudflare.com/pages/configuration/rollbacks/)

GitHub Pages com domínio próprio na raiz é a alternativa. Após aprovação, adote upload-pages-artifact e deploy-pages em um job protegido pelo ambiente github-pages, com pages:write e id-token:write somente no deploy. Os caminhos deste build começam em / e exigem um domínio na raiz. Para hospedar sob /portfolio/, adapte primeiro o prefixo de links e assets. GitHub Pages não aplica _headers. A instalação vigente do legado permanece independente deste workflow. [Workflows do GitHub Pages](https://docs.github.com/en/pages/getting-started-with-github-pages/using-custom-workflows-with-github-pages)

## Analytics opcional

A configuração padrão é desativada. Se Miguel aprovar, registre o site em Cloudflare Web Analytics e escolha instalação manual. Forneça o identificador **público** do beacon, 32 dígitos hexadecimais, em CF_ANALYTICS_SITE_ID no build de produção. O gerador atualiza a CSP e a página de privacidade junto com a inclusão do script. Mantenha a injeção automática do painel desligada para evitar duplicação. Remover a variável e reconstruir desativa a integração. [Documentação do provedor](https://developers.cloudflare.com/web-analytics/get-started/)

## Contato com domínio próprio

Proposta: contato@miguelgalvao.com.br encaminhado ao Gmail profissional confirmado. Antes de ativar, revisar MX, SPF e DKIM existentes, validar o destino e preservar serviços já ativos. Cloudflare Email Routing recebe e encaminha; envio autenticado pelo domínio requer configuração separada. Testar a entrega antes de substituir o contato no perfil. Não alterar A, AAAA ou CNAME do site nesta etapa. [Guia oficial](https://developers.cloudflare.com/email-service/get-started/route-emails/).
