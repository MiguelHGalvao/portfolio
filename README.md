# Portfólio de Miguel Galvão

Portfólio pessoal em português brasileiro. Python transforma dados editoriais e estudos de caso em um site estático para miguelgalvao.com.br. A raiz do checkout contém o index histórico. Para ver a reconstrução, sirva o diretório gerado em dist.

## Windows · PowerShell

Na raiz do repositório, com Python 3.14 instalado:

```powershell
py -3.14 -m venv .venv
.\.venv\Scripts\python -m pip install -r requirements-dev.txt
.\.venv\Scripts\python -m app.build
.\.venv\Scripts\python -m app.preview
```

Abra http://127.0.0.1:8765/. Interrompa o servidor com Ctrl+C. Após editar um conteúdo, execute o build novamente em outro terminal e atualize a página.

## Linux

```sh
python3.14 -m venv .venv
. .venv/bin/activate
python -m pip install -r requirements-dev.txt
python -m app.build
python -m app.preview
```

## Verificar

Com o ambiente virtual ativo (`.\.venv\Scripts\Activate.ps1` no PowerShell):

```sh
python -m playwright install chromium
python -m pytest -q
ruff check app scripts tests
ruff format --check app scripts tests
python -m pip check
python scripts/audit_dependencies.py
python scripts/check_security.py
```

Em um Windows com Edge instalado, `$env:BROWSER_CHANNEL='msedge'` permite testar com o navegador local. No Linux de CI, o comando de instalação do Chromium inclui `--with-deps`.

## Manter

- Edite o perfil, os cursos e a seleção manual em [content](content/). Para um estudo de caso, edite também o Markdown com o mesmo slug.
- Use `python -m app.github` para atualizar metadados públicos antes do build. A geração funciona offline com as dependências instaladas.
- Para gerar o artefato indexável, use `python -m app.build --production`. O build padrão produz homologação com noindex.
- O build de hospedagem requer apenas [requirements.txt](requirements.txt). A lista de desenvolvimento fixa o conjunto usado nos testes.

Consulte [arquitetura](docs/ARCHITECTURE.md), [guia editorial](docs/CONTENT_GUIDE.md), [design](docs/DESIGN_SYSTEM.md), [segurança](docs/SECURITY.md), [publicação e rollback](docs/DEPLOYMENT.md) e [estado de homologação](docs/STATUS.md). Licença do repositório em [LICENSE](LICENSE). As fontes têm licenças próprias junto aos arquivos.
