import pandas as pd
import os

# CAMADA BRONZE (Ingestão do CSV Local)


def executar_bronze():
    print("==== EXECUTANDO CAMADA BRONZE ====")
    
    caminho_csv = r"C:\camadas\precos_gasolina_etanol_12.csv"
    
    if not os.path.exists(caminho_csv):
        print(f"Erro: Arquivo não encontrado em {caminho_csv}")
        return
    
    # Lendo o CSV original com o separador ';' da ANP
    df_bronze = pd.read_csv(caminho_csv, sep=";", encoding="utf-8")
    
    # Criando a estrutura de pastas local (simulando o Data Lake)
    os.makedirs("data/bronze", exist_ok=True)
    
    # Salvando como Parquet 
    df_bronze.to_parquet("data/bronze/dados_brutos.parquet", engine='pyarrow', index=False)
    print("Sucesso: Dados convertidos para Parquet na pasta data/bronze/")
    return df_bronze

# CAMADA SILVER (Limpeza e Tratamento) ---
def executar_silver(df):
    print("==== EXECUTANDO CAMADA SILVER ====")
    
    # Selecionando apenas as colunas que importam para o projeto
    colunas_interesse = [
        'Regiao - Sigla', 'Estado - Sigla', 'Municipio', 
        'Produto', 'Data da Coleta', 'Valor de Venda', 'Bandeira'
    ]
    df_silver = df[colunas_interesse].copy()
    
    # Renomeando para facilitar o uso no Databricks depois
    df_silver.columns = ['regiao', 'uf', 'municipio', 'produto', 'data_coleta', 'preco_venda', 'bandeira']
    
    # TRATAMENTO DE DADOS
    # 1. Preço: Substitui vírgula por ponto e converte para decimal
    df_silver['preco_venda'] = df_silver['preco_venda'].astype(str).str.replace(',', '.').astype(float)
    
    # 2. Data: Converte para formato de data real
    df_silver['data_coleta'] = pd.to_datetime(df_silver['data_coleta'], format='%d/%m/%Y')
    
    # Salvando a Silver
    os.makedirs("data/silver", exist_ok=True)
    df_silver.to_parquet("data/silver/dados_limpos.parquet", index=False)
    print("Sucesso: Camada Silver salva em data/silver/")
    return df_silver

# CAMADA GOLD (Agregação Final) 
def executar_gold(df):
    print("==== EXECUTANDO CAMADA GOLD ====")
    
    # Criando a visão de média de preço por UF e por Produto
    df_gold = df.groupby(['uf', 'produto'])['preco_venda'].mean().reset_index()
    df_gold = df_gold.sort_values(by=['uf', 'preco_venda'], ascending=[True, False])
    
    # Salvando a Gold em CSV para levar para o Databricks com facilidade
    os.makedirs("data/gold", exist_ok=True)
    df_gold.to_csv("data/gold/preco_medio_uf.csv", index=False)
    
    print("==== PIPELINE FINALIZADO COM SUCESSO! ====")
    print(df_gold.head(10))

# Execução Principal
if __name__ == "__main__":
    try:
        dados_brutos = executar_bronze()
        dados_tratados = executar_silver(dados_brutos)
        executar_gold(dados_tratados)
    except Exception as e:
        print(f"Erro no pipeline: {e}")