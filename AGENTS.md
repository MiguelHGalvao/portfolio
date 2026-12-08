# Manutenção do portfólio

Leia docs/STATUS.md e confira a branch antes de editar. A main e o index da raiz conservam a versão inicial até a troca de produção aprovada pelo proprietário.

1. Mantenha conteúdo em JSON/Markdown e componentes em app/templates. Edite dados profissionais a partir de fontes públicas confirmadas ou da aprovação direta de Miguel.
2. Registre incertezas em docs/STATUS.md. Linguagens de repositório pertencem ao projeto. Use as cinco classificações de skills.json para o perfil.
3. Preserve o build offline. A sincronização de metadados é opcional. Publique apenas dist.
4. Antes de concluir uma alteração, rode o build, Ruff, Pytest e a varredura descritos no README. Atualize o status e as evidências relevantes.
5. Faça commits por mudança verificável. Merge para produção, DNS e corte de hospedagem exigem aprovação explícita.
