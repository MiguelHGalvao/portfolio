## A pergunta

Como muda a leitura de um catálogo musical quando escolhemos um artista? O exercício propõe comparar visualizações no YouTube e reproduções no Spotify, mantendo cada indicador em sua própria unidade.

## Do arquivo ao painel

O aplicativo lê Dados_Artistas.parquet com Pandas. O seletor de artista define o recorte usado para contar músicas e somar visualizações e reproduções. A opção de catálogo completo permite recuperar o conjunto inicial.

## O que o código entrega

A interface reúne os três indicadores, gráficos e uma tabela com as dez faixas mais reproduzidas no recorte. O leitor pode conferir os cálculos em app.py no repositório.

## Um detalhe de leitura

O ranking geral rotulado como popularidade no YouTube conta ocorrências de artistas no catálogo. Interpretar essa contagem como um ranking de visualizações levaria a outra conclusão. Conferir a agregação é parte da leitura do dashboard.
