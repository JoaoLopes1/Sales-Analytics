import pandas as pd
import numpy as np
import matplotlib.pyplot as plt
import seaborn as sns
from datetime import datetime
import warnings
warnings.filterwarnings('ignore')

# Configurações para melhor visualização
plt.style.use('seaborn-v0_8')
sns.set_palette("husl")

def carregar_dados():
    """Carrega o dataset e retorna informações básicas"""
    print("=== CARREGANDO DATASET ===")
    
    # Tentar diferentes encodings
    encodings = ['utf-8', 'latin1', 'iso-8859-1', 'cp1252', 'windows-1252']
    
    for encoding in encodings:
        try:
            df = pd.read_csv('Sample - Superstore.csv', encoding=encoding)
            print(f"Dataset carregado com sucesso usando encoding: {encoding}")
            print(f"Dimensões: {df.shape[0]} linhas x {df.shape[1]} colunas")
            print(f"Tamanho do arquivo: {df.memory_usage(deep=True).sum() / 1024 / 1024:.2f} MB")
            return df
        except Exception as e:
            print(f"Falha com encoding {encoding}: {e}")
            continue
    
    print("Não foi possível carregar o arquivo com nenhum encoding testado")
    return None

def analise_inicial(df):
    """Realiza análise inicial do dataset"""
    print("\n=== ANÁLISE INICIAL ===")
    
    # Informações gerais
    print("\n1. INFORMAÇÕES GERAIS:")
    print(f"Colunas: {list(df.columns)}")
    print(f"Tipos de dados:")
    print(df.dtypes)
    
    # Estatísticas descritivas
    print("\n2. ESTATÍSTICAS DESCRITIVAS:")
    print(df.describe())
    
    # Verificação de valores nulos
    print("\n3. VALORES NULOS:")
    null_counts = df.isnull().sum()
    if null_counts.sum() > 0:
        print(null_counts[null_counts > 0])
    else:
        print("Nenhum valor nulo encontrado!")
    
    # Verificação de duplicatas
    print(f"\n4. DUPLICATAS:")
    duplicates = df.duplicated().sum()
    print(f"Linhas duplicadas: {duplicates}")
    
    return df

def limpeza_dados(df):
    """Realiza limpeza dos dados"""
    print("\n=== LIMPEZA DE DADOS ===")
    df_original = df.copy()
    
    # 1. Remover duplicatas
    df_limpo = df.drop_duplicates()
    print(f"Duplicatas removidas: {len(df_original) - len(df_limpo)} linhas")
    
    # 2. Verificar e tratar valores nulos
    if df_limpo.isnull().sum().sum() > 0:
        print("\nTratando valores nulos...")
        for col in df_limpo.columns:
            if df_limpo[col].isnull().sum() > 0:
                if df_limpo[col].dtype in ['object', 'string']:
                    df_limpo[col] = df_limpo[col].fillna('Não informado')
                else:
                    df_limpo[col] = df_limpo[col].fillna(df_limpo[col].median())
    
    # 3. Converter colunas de data
    date_columns = [col for col in df_limpo.columns if 'date' in col.lower() or 'order' in col.lower() and 'date' in col.lower()]
    for col in date_columns:
        try:
            df_limpo[col] = pd.to_datetime(df_limpo[col])
            print(f"Coluna {col} convertida para datetime")
        except:
            print(f"Não foi possível converter {col} para datetime")
    
    # 4. Limpar strings (remover espaços extras)
    string_columns = df_limpo.select_dtypes(include=['object']).columns
    for col in string_columns:
        df_limpo[col] = df_limpo[col].astype(str).str.strip()
    
    # 5. Verificar e tratar outliers em colunas numéricas
    numeric_columns = df_limpo.select_dtypes(include=[np.number]).columns
    print(f"\nColunas numéricas encontradas: {list(numeric_columns)}")
    
    return df_limpo

def analise_qualidade(df):
    """Analisa a qualidade dos dados"""
    print("\n=== ANÁLISE DE QUALIDADE ===")
    
    # 1. Análise de completude
    completude = (df.notnull().sum() / len(df)) * 100
    print("\n1. COMPLETUDE DOS DADOS (%):")
    for col, pct in completude.items():
        print(f"{col}: {pct:.1f}%")
    
    # 2. Análise de valores únicos
    print("\n2. VALORES ÚNICOS POR COLUNA:")
    for col in df.columns:
        unique_count = df[col].nunique()
        total_count = len(df)
        print(f"{col}: {unique_count} valores únicos ({unique_count/total_count*100:.1f}%)")
    
    # 3. Análise de distribuição para colunas numéricas
    numeric_cols = df.select_dtypes(include=[np.number]).columns
    if len(numeric_cols) > 0:
        print("\n3. ANÁLISE DE OUTLIERS (colunas numéricas):")
        for col in numeric_cols:
            Q1 = df[col].quantile(0.25)
            Q3 = df[col].quantile(0.75)
            IQR = Q3 - Q1
            outliers = df[(df[col] < Q1 - 1.5*IQR) | (df[col] > Q3 + 1.5*IQR)]
            print(f"{col}: {len(outliers)} outliers ({len(outliers)/len(df)*100:.1f}%)")

def criar_metricas_bi(df):
    """Cria métricas específicas para BI"""
    print("\n=== CRIAÇÃO DE MÉTRICAS PARA BI ===")
    
    # 1. Métricas de vendas
    if 'Sales' in df.columns:
        df['Sales'] = pd.to_numeric(df['Sales'], errors='coerce')
        print(f"Total de vendas: ${df['Sales'].sum():,.2f}")
        print(f"Venda média: ${df['Sales'].mean():,.2f}")
        print(f"Venda mediana: ${df['Sales'].median():,.2f}")
    
    # 2. Métricas de lucro
    if 'Profit' in df.columns:
        df['Profit'] = pd.to_numeric(df['Profit'], errors='coerce')
        print(f"Total de lucro: ${df['Profit'].sum():,.2f}")
        print(f"Margem de lucro: {(df['Profit'].sum() / df['Sales'].sum() * 100):.2f}%")
    
    # 3. Criar colunas derivadas para análise temporal
    date_columns = [col for col in df.columns if 'date' in col.lower() or 'order' in col.lower() and 'date' in col.lower()]
    for col in date_columns:
        if pd.api.types.is_datetime64_any_dtype(df[col]):
            df[f'{col}_year'] = df[col].dt.year
            df[f'{col}_month'] = df[col].dt.month
            df[f'{col}_quarter'] = df[col].dt.quarter
            print(f"Colunas temporais criadas para {col}")
    
    # 4. Criar métricas de performance
    if 'Sales' in df.columns and 'Profit' in df.columns:
        df['Profit_Margin'] = (df['Profit'] / df['Sales']) * 100
        print("Métrica de margem de lucro criada")
    
    return df

def salvar_dados_limpos(df, nome_arquivo='superstore_limpo.csv'):
    """Salva os dados limpos"""
    print(f"\n=== SALVANDO DADOS LIMPOS ===")
    try:
        df.to_csv(nome_arquivo, index=False)
        print(f"Dados limpos salvos em: {nome_arquivo}")
        print(f"Tamanho do arquivo limpo: {df.memory_usage(deep=True).sum() / 1024 / 1024:.2f} MB")
    except Exception as e:
        print(f"Erro ao salvar arquivo: {e}")

def gerar_relatorio_final(df_original, df_limpo):
    """Gera relatório final da limpeza"""
    print("\n=== RELATÓRIO FINAL ===")
    print(f"Linhas originais: {len(df_original)}")
    print(f"Linhas após limpeza: {len(df_limpo)}")
    print(f"Redução: {len(df_original) - len(df_limpo)} linhas ({((len(df_original) - len(df_limpo))/len(df_original)*100):.1f}%)")
    
    print(f"\nColunas originais: {len(df_original.columns)}")
    print(f"Colunas após limpeza: {len(df_limpo.columns)}")
    
    # Comparação de tamanho de arquivo
    size_original = df_original.memory_usage(deep=True).sum() / 1024 / 1024
    size_limpo = df_limpo.memory_usage(deep=True).sum() / 1024 / 1024
    print(f"\nTamanho original: {size_original:.2f} MB")
    print(f"Tamanho após limpeza: {size_limpo:.2f} MB")
    print(f"Economia de espaço: {size_original - size_limpo:.2f} MB")

def main():
    """Função principal"""
    print("=== ANÁLISE E LIMPEZA DO DATASET SUPERSTORE ===")
    print("Preparando dados para Power BI...\n")
    
    # 1. Carregar dados
    df = carregar_dados()
    if df is None:
        return
    
    # 2. Análise inicial
    df = analise_inicial(df)
    
    # 3. Limpeza dos dados
    df_limpo = limpeza_dados(df)
    
    # 4. Análise de qualidade
    analise_qualidade(df_limpo)
    
    # 5. Criar métricas para BI
    df_limpo = criar_metricas_bi(df_limpo)
    
    # 6. Salvar dados limpos
    salvar_dados_limpos(df_limpo)
    
    # 7. Relatório final
    gerar_relatorio_final(df, df_limpo)
    
    print("\n=== PROCESSO CONCLUÍDO ===")
    print("O dataset está pronto para uso no Power BI!")
    print("Arquivo gerado: superstore_limpo.csv")

if __name__ == "__main__":
    main()
  