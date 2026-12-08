# Editorial Tech

A composição principal combina o nome de Miguel em duas linhas, uma gravura de relevo e o monograma. A gravura, o vinil e as curvas batimétricas são ilustrações criadas para este portfólio. A arte é gerada localmente por scripts/illustrate.py e distribuída em WebP. Nenhuma delas é uma fotografia de Miguel ou uma captura de relatório.

| Uso | Claro | Escuro |
|---|---|---|
| Fundo | #F7F5EF | #0B1422 |
| Títulos | #14243A | #E8EAF0 |
| Ação e assinatura | #426957 | #91B5A1 |
| Texto | #25282D | #D5DAE1 |

Playfair Display organiza títulos e Inter atende textos e controles. Georgia em itálico dá forma à assinatura. Metadados usam a fonte monoespaçada do sistema. As licenças OFL acompanham as fontes em app/static/fonts.

A largura útil tem limite de 1180 px. A navegação se recolhe até 780 px e as colunas se empilham até 620 px. O menu, a busca e o tema usam controles com nomes acessíveis. O link de salto leva ao conteúdo. Foco visível, contraste, navegação por teclado e preferência por movimento reduzido fazem parte dos estilos base.

Para revisar um componente, execute tests/test_browser.py e compare as capturas em .cache/screenshots. Teste também com ampliação e tecnologia assistiva antes de uma grande revisão visual.
