import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns
import numpy as np
from datetime import datetime
import warnings
warnings.filterwarnings('ignore')

# Configurações para melhor visualização
plt.style.use('seaborn-v0_8')
sns.set_palette("husl")
plt.rcParams['figure.figsize'] = (12, 8)
plt.rcParams['font.size'] = 10

def carregar_dados_limpos():
    """Carrega os dados limpos"""
    try:
        df = pd.read_csv('superstore_limpo.csv')
        print(f"Dados limpos carregados: {df.shape[0]} linhas x {df.shape[1]} colunas")
        return df
    except Exception as e:
        print(f"Erro ao carregar dados limpos: {e}")
        return None

def analise_vendas_temporais(df):
    """Análise de vendas ao longo do tempo"""
    print("\n=== ANÁLISE DE VENDAS TEMPORAIS ===")
    
    # Converter colunas de data
    df['Order Date'] = pd.to_datetime(df['Order Date'])
    df['Ship Date'] = pd.to_datetime(df['Ship Date'])
    
    # Vendas por mês
    df['Order Month'] = df['Order Date'].dt.to_period('M')
    vendas_mensais = df.groupby('Order Month')['Sales'].sum().reset_index()
    vendas_mensais['Order Month'] = vendas_mensais['Order Month'].astype(str)
    
    plt.figure(figsize=(15, 6))
    plt.plot(vendas_mensais['Order Month'], vendas_mensais['Sales'], marker='o', linewidth=2)
    plt.title('Evolução das Vendas por Mês', fontsize=16, fontweight='bold')
    plt.xlabel('Mês')
    plt.ylabel('Vendas ($)')
    plt.xticks(rotation=45)
    plt.grid(True, alpha=0.3)
    plt.tight_layout()
    plt.savefig('vendas_mensais.png', dpi=300, bbox_inches='tight')
    plt.show()
    
    # Vendas por trimestre
    df['Order Quarter'] = df['Order Date'].dt.quarter
    vendas_trimestrais = df.groupby('Order Quarter')['Sales'].sum()
    print(f"\nVendas por trimestre:")
    for quarter, sales in vendas_trimestrais.items():
        print(f"Q{quarter}: ${sales:,.2f}")

def analise_categorias_produtos(df):
    """Análise por categorias e sub-categorias"""
    print("\n=== ANÁLISE POR CATEGORIAS ===")
    
    # Vendas por categoria
    vendas_categoria = df.groupby('Category')['Sales'].sum().sort_values(ascending=False)
    
    plt.figure(figsize=(12, 6))
    vendas_categoria.plot(kind='bar', color=['#FF6B6B', '#4ECDC4', '#45B7D1'])
    plt.title('Vendas por Categoria', fontsize=16, fontweight='bold')
    plt.xlabel('Categoria')
    plt.ylabel('Vendas ($)')
    plt.xticks(rotation=0)
    plt.tight_layout()
    plt.savefig('vendas_categoria.png', dpi=300, bbox_inches='tight')
    plt.show()
    
    # Top 10 sub-categorias
    vendas_subcategoria = df.groupby('Sub-Category')['Sales'].sum().sort_values(ascending=False).head(10)
    
    plt.figure(figsize=(12, 8))
    vendas_subcategoria.plot(kind='barh', color='skyblue')
    plt.title('Top 10 Sub-Categorias por Vendas', fontsize=16, fontweight='bold')
    plt.xlabel('Vendas ($)')
    plt.tight_layout()
    plt.savefig('top_subcategorias.png', dpi=300, bbox_inches='tight')
    plt.show()
    
    print(f"\nTop 5 sub-categorias:")
    for i, (subcat, sales) in enumerate(vendas_subcategoria.head().items(), 1):
        print(f"{i}. {subcat}: ${sales:,.2f}")

def analise_regioes(df):
    """Análise por regiões e estados"""
    print("\n=== ANÁLISE POR REGIÕES ===")
    
    # Vendas por região
    vendas_regiao = df.groupby('Region')['Sales'].sum().sort_values(ascending=False)
    
    plt.figure(figsize=(10, 6))
    colors = ['#FF6B6B', '#4ECDC4', '#45B7D1', '#96CEB4']
    plt.pie(vendas_regiao.values, labels=vendas_regiao.index, autopct='%1.1f%%', colors=colors)
    plt.title('Distribuição de Vendas por Região', fontsize=16, fontweight='bold')
    plt.tight_layout()
    plt.savefig('vendas_regiao.png', dpi=300, bbox_inches='tight')
    plt.show()
    
    # Top 10 estados
    vendas_estado = df.groupby('State')['Sales'].sum().sort_values(ascending=False).head(10)
    
    plt.figure(figsize=(12, 8))
    vendas_estado.plot(kind='barh', color='lightcoral')
    plt.title('Top 10 Estados por Vendas', fontsize=16, fontweight='bold')
    plt.xlabel('Vendas ($)')
    plt.tight_layout()
    plt.savefig('top_estados.png', dpi=300, bbox_inches='tight')
    plt.show()
    
    print(f"\nTop 5 estados:")
    for i, (state, sales) in enumerate(vendas_estado.head().items(), 1):
        print(f"{i}. {state}: ${sales:,.2f}")

def analise_lucratividade(df):
    """Análise de lucratividade"""
    print("\n=== ANÁLISE DE LUCRATIVIDADE ===")
    
    # Margem de lucro por categoria
    lucro_categoria = df.groupby('Category').agg({
        'Sales': 'sum',
        'Profit': 'sum'
    }).reset_index()
    lucro_categoria['Profit_Margin'] = (lucro_categoria['Profit'] / lucro_categoria['Sales']) * 100
    
    plt.figure(figsize=(12, 6))
    bars = plt.bar(lucro_categoria['Category'], lucro_categoria['Profit_Margin'], 
                   color=['#FF6B6B', '#4ECDC4', '#45B7D1'])
    plt.title('Margem de Lucro por Categoria', fontsize=16, fontweight='bold')
    plt.xlabel('Categoria')
    plt.ylabel('Margem de Lucro (%)')
    plt.xticks(rotation=0)
    
    # Adicionar valores nas barras
    for bar in bars:
        height = bar.get_height()
        plt.text(bar.get_x() + bar.get_width()/2., height + 0.5,
                f'{height:.1f}%', ha='center', va='bottom')
    
    plt.tight_layout()
    plt.savefig('margem_lucro_categoria.png', dpi=300, bbox_inches='tight')
    plt.show()
    
    # Scatter plot: Vendas vs Lucro
    plt.figure(figsize=(10, 6))
    plt.scatter(df['Sales'], df['Profit'], alpha=0.6, color='steelblue')
    plt.title('Relação entre Vendas e Lucro', fontsize=16, fontweight='bold')
    plt.xlabel('Vendas ($)')
    plt.ylabel('Lucro ($)')
    plt.grid(True, alpha=0.3)
    plt.tight_layout()
    plt.savefig('vendas_vs_lucro.png', dpi=300, bbox_inches='tight')
    plt.show()

def analise_clientes(df):
    """Análise de clientes"""
    print("\n=== ANÁLISE DE CLIENTES ===")
    
    # Vendas por segmento
    vendas_segmento = df.groupby('Segment')['Sales'].sum().sort_values(ascending=False)
    
    plt.figure(figsize=(10, 6))
    colors = ['#FF6B6B', '#4ECDC4', '#45B7D1']
    vendas_segmento.plot(kind='bar', color=colors)
    plt.title('Vendas por Segmento de Cliente', fontsize=16, fontweight='bold')
    plt.xlabel('Segmento')
    plt.ylabel('Vendas ($)')
    plt.xticks(rotation=0)
    plt.tight_layout()
    plt.savefig('vendas_segmento.png', dpi=300, bbox_inches='tight')
    plt.show()
    
    # Top 10 clientes
    vendas_cliente = df.groupby('Customer Name')['Sales'].sum().sort_values(ascending=False).head(10)
    
    plt.figure(figsize=(12, 8))
    vendas_cliente.plot(kind='barh', color='lightgreen')
    plt.title('Top 10 Clientes por Vendas', fontsize=16, fontweight='bold')
    plt.xlabel('Vendas ($)')
    plt.tight_layout()
    plt.savefig('top_clientes.png', dpi=300, bbox_inches='tight')
    plt.show()
    
    print(f"\nTop 5 clientes:")
    for i, (cliente, sales) in enumerate(vendas_cliente.head().items(), 1):
        print(f"{i}. {cliente}: ${sales:,.2f}")

def gerar_metricas_principais(df):
    """Gera métricas principais para dashboard"""
    print("\n=== MÉTRICAS PRINCIPAIS PARA DASHBOARD ===")
    
    # Métricas gerais
    total_vendas = df['Sales'].sum()
    total_lucro = df['Profit'].sum()
    margem_lucro = (total_lucro / total_vendas) * 100
    total_pedidos = df['Order ID'].nunique()
    total_clientes = df['Customer ID'].nunique()
    total_produtos = df['Product ID'].nunique()
    
    print(f"📊 MÉTRICAS GERAIS:")
    print(f"• Total de Vendas: ${total_vendas:,.2f}")
    print(f"• Total de Lucro: ${total_lucro:,.2f}")
    print(f"• Margem de Lucro: {margem_lucro:.2f}%")
    print(f"• Total de Pedidos: {total_pedidos:,}")
    print(f"• Total de Clientes: {total_clientes:,}")
    print(f"• Total de Produtos: {total_produtos:,}")
    
    # Métricas por categoria
    print(f"\n📈 MÉTRICAS POR CATEGORIA:")
    categoria_metrics = df.groupby('Category').agg({
        'Sales': 'sum',
        'Profit': 'sum',
        'Order ID': 'nunique'
    }).round(2)
    categoria_metrics['Profit_Margin'] = (categoria_metrics['Profit'] / categoria_metrics['Sales']) * 100
    
    for categoria in categoria_metrics.index:
        sales = categoria_metrics.loc[categoria, 'Sales']
        profit = categoria_metrics.loc[categoria, 'Profit']
        margin = categoria_metrics.loc[categoria, 'Profit_Margin']
        orders = categoria_metrics.loc[categoria, 'Order ID']
        print(f"• {categoria}: Vendas ${sales:,.2f} | Lucro ${profit:,.2f} | Margem {margin:.1f}% | {orders} pedidos")
    
    # Métricas por região
    print(f"\n🌍 MÉTRICAS POR REGIÃO:")
    regiao_metrics = df.groupby('Region').agg({
        'Sales': 'sum',
        'Profit': 'sum',
        'Customer ID': 'nunique'
    }).round(2)
    regiao_metrics['Profit_Margin'] = (regiao_metrics['Profit'] / regiao_metrics['Sales']) * 100
    
    for regiao in regiao_metrics.index:
        sales = regiao_metrics.loc[regiao, 'Sales']
        profit = regiao_metrics.loc[regiao, 'Profit']
        margin = regiao_metrics.loc[regiao, 'Profit_Margin']
        customers = regiao_metrics.loc[regiao, 'Customer ID']
        print(f"• {regiao}: Vendas ${sales:,.2f} | Lucro ${profit:,.2f} | Margem {margin:.1f}% | {customers} clientes")

def criar_arquivo_metricas(df):
    """Cria arquivo com métricas principais para Power BI"""
    print("\n=== CRIANDO ARQUIVO DE MÉTRICAS ===")
    
    # Métricas por categoria
    categoria_metrics = df.groupby('Category').agg({
        'Sales': 'sum',
        'Profit': 'sum',
        'Order ID': 'nunique',
        'Customer ID': 'nunique'
    }).reset_index()
    categoria_metrics['Profit_Margin'] = (categoria_metrics['Profit'] / categoria_metrics['Sales']) * 100
    
    # Métricas por região
    regiao_metrics = df.groupby('Region').agg({
        'Sales': 'sum',
        'Profit': 'sum',
        'Order ID': 'nunique',
        'Customer ID': 'nunique'
    }).reset_index()
    regiao_metrics['Profit_Margin'] = (regiao_metrics['Profit'] / regiao_metrics['Sales']) * 100
    
    # Métricas por segmento
    segmento_metrics = df.groupby('Segment').agg({
        'Sales': 'sum',
        'Profit': 'sum',
        'Order ID': 'nunique',
        'Customer ID': 'nunique'
    }).reset_index()
    segmento_metrics['Profit_Margin'] = (segmento_metrics['Profit'] / segmento_metrics['Sales']) * 100
    
    # Salvar métricas
    categoria_metrics.to_csv('metricas_categoria.csv', index=False)
    regiao_metrics.to_csv('metricas_regiao.csv', index=False)
    segmento_metrics.to_csv('metricas_segmento.csv', index=False)
    
    print("Arquivos de métricas criados:")
    print("• metricas_categoria.csv")
    print("• metricas_regiao.csv")
    print("• metricas_segmento.csv")

def main():
    """Função principal"""
    print("=== ANÁLISE VISUAL E INSIGHTS DO SUPERSTORE ===")
    
    # Carregar dados
    df = carregar_dados_limpos()
    if df is None:
        return
    
    # Executar análises
    analise_vendas_temporais(df)
    analise_categorias_produtos(df)
    analise_regioes(df)
    analise_lucratividade(df)
    analise_clientes(df)
    gerar_metricas_principais(df)
    criar_arquivo_metricas(df)
    
    print("\n=== ANÁLISE CONCLUÍDA ===")
    print("✅ Visualizações salvas como imagens PNG")
    print("✅ Arquivos de métricas criados para Power BI")
    print("📊 Dados prontos para criação de dashboards!")

if __name__ == "__main__":
    main() 