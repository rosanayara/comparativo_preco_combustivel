## Descrição do Projeto

Este projeto apresenta um pipeline de dados que integra o desenvolvimento local em Python com a análise em nuvem. O foco principal é o tratamento de dados reais da ANP utilizando a biblioteca Pandas no VS Code, seguindo os princípios da Arquitetura de Medalhão para organizar o fluxo de dados desde a coleta até a visualização final.
Diferente de pipelines 100% em nuvem, este projeto destaca a versatilidade de processar dados localmente e utilizar o Databricks como uma plataforma poderosa de Business Intelligence e Visualização.

## Arquitetura do Pipeline:

O projeto foi dividido em camadas de maturidade para garantir a integridade dos dados:

 * Desenvolvimento Local (VS Code & Pandas):

   * Camada Bronze: Scripts Python para ingestão e armazenamento dos dados brutos.
   * Camada Silver: Limpeza profunda dos dados (conversão de tipos, tratamento de valores nulos e padronização de strings) utilizando Pandas.
   * Camada Gold: Agregação dos dados para gerar a média de preços por UF e Produto.

 * Visualização (Databricks):

   * Os dados tratados (Camada Gold) foram carregados no Databricks Community Edition.
   * Criação de um dashboard interativo para comparação de preços entre os 27 estados brasileiros.

## Tecnologias Utilizadas:

 * IDE: VS Code (Ambiente de desenvolvimento local).
 * Linguagem: Python.
 * Biblioteca Principal: Pandas (Tratamento e Engenharia de Dados).
 * Plataforma de Analytics: Databricks (Visualização e Dashboard).
 * Formato de Armazenamento: Delta Lake / Parquet.

## Visualização e Insights:

O dashboard no Databricks foi projetado para oferecer uma visão clara do mercado nacional:

 * Comparativo por UF: Gráficos de barras que exibem simultaneamente todos os estados, permitindo identificar onde o combustível é mais caro.
 * Filtros de Combustível: Widgets dinâmicos para alternar a visão entre Gasolina, Etanol e outros derivados.
 * Otimização Visual: Configuração de eixos e labels para suportar a visualização de grandes categorias sem perda de informação.

## Veja a seguir o gráfico gerado:

Comparativo do preço médio de venda da gasolina aditivada

![Texto Alternativo](C:\camadas\imagens\aditivada.png)

Comparativo do preço médio de venda do etanol

![Texto Alternativo](C:\camadas\imagens\etanol.png)

Comparativo do preço médio de venda da gasolina 

![Texto Alternativo](C:\camadas\imagens\gasolina.png)

## Como Executar
 * Os scripts de tratamento estão na pasta /scripts e podem ser executados localmente em qualquer ambiente Python com Pandas instalado.
 * O resultado do processamento (pasta /gold) pode ser importado no Databricks para recriar as visualizações conforme as instruções no arquivo visualizacao.md.
