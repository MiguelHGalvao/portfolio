# Como editar e verificar conteúdo

## Perfil e formação

Edite profile.json para o texto pessoal e a data da página Agora. Em education.json, registre instituição, natureza, descrição e fonte. Um README público pode sustentar a descrição de uma atividade. Uma certificação exige confirmação específica. Só publique carga horária atribuída claramente àquele curso. Preserve módulos dentro do total de sua formação.

skills.json separa conhecimento prático, aprendizado, formação, experiência em projetos e interesse futuro. Categorias sem evidência podem ficar vazias. Cada nova competência prática precisa de validação de aplicação autônoma por Miguel.

## Projetos e laboratório

Selecione manualmente cada registro de projects.json. Defina slug em minúsculas com hífens, título, resumo, período do registro, área, natureza, status, participação, crédito, tecnologias, ilustração e repositório. Registre orientação, colaboração e assistência de IA quando confirmadas. A ordem da lista determina a seleção inicial.

Adicione a narrativa em content/projects/SLUG.md. Descreva a pergunta, o método e o resultado que o leitor pode conferir. Diferencie um resultado do código de um efeito comercial. Marque dashboard como true para incluir um projeto na galeria. Use apenas imagens próprias ou autorizadas. Para um exercício independente de produto, use lab.json.

## Artigos

Em articles.json, cada objeto tem slug, title, description, category, date no formato AAAA-MM-DD e published booleano. Crie o Markdown correspondente em content/articles/SLUG.md. Um rascunho com published igual a false fica fora do índice, da busca, do RSS e do sitemap. Aprove título, texto e autoria antes de habilitá-lo. O build limpa a rota de um artigo retirado.

Use títulos de segundo nível, parágrafos, listas e ênfase. O renderizador escapa HTML e desativa mídia e links no Markdown. Registre os endereços oficiais em campos estruturados.

## Contato e privacidade

O perfil aceita e-mail somente após confirmação da caixa profissional. Exiba o endereço selecionável e o link mailto junto ao botão de cópia. Para fotografia, exporte um novo arquivo sem EXIF, verifique a imagem e substitua a composição tipográfica. Publique um PDF de currículo somente após revisar texto, metadados e links. O currículo HTML já pode ser impresso.
