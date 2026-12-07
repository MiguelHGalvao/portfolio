# Segurança e privacidade

O build publica arquivos gerados e uma lista restrita de assets. HTML editorial passa pelo escape do Jinja. O Markdown desativa HTML bruto, imagens e links. JavaScript filtra elementos existentes e usa textContent para mensagens. CSS, fontes e imagens são locais. A CSP, a política de referência e os controles de enquadramento estão em config/headers.txt.

O sincronizador consulta exclusivamente nomes selecionados de repositórios do proprietário, via API HTTPS. A coleta usa timeout e substituição atômica do arquivo de cache. O campo de linguagem descreve o repositório. O token opcional vem de GITHUB_TOKEN e não é serializado.

Execute scripts/check_security.py após gerar dist. Ele verifica padrões de chaves em arquivos rastreados e no build, nomes de arquivos privados e alguns padrões de dados pessoais na saída. A revisão visual e editorial continua necessária. Para dependências, execute pip check e scripts/audit_dependencies.py. Este último consulta avisos das versões fixadas no PyPI.

As ilustrações são sintetizadas a partir de coordenadas e cores, sem dados fotográficos pessoais. Fontes incluem licença OFL. Ao adicionar fotos ou documentos, remova metadados e confira identificadores antes de copiar o arquivo para app/static.

Se um segredo for identificado, retire-o do artefato e revogue a credencial no provedor. Avalie a exposição no histórico separadamente com o proprietário. O procedimento de implantação não reescreve o histórico Git.
