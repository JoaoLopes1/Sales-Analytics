import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns
import numpy as np
from datetime import datetime
import warnings
warnings.filterwarnings('ignore')

# Imports para análise de sazonalidade e tendências
from scipy import stats
from statsmodels.tsa.seasonal import seasonal_decompose
from statsmodels.tsa.stattools import adfuller
from sklearn.linear_model import LinearRegression
from sklearn.preprocessing import PolynomialFeatures
from sklearn.metrics import r2_score
import calendar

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

def analise_sazonalidade_tendencias(df):
    """Análise avançada de sazonalidade e tendências"""
    print("\n=== ANÁLISE DE SAZONALIDADE E TENDÊNCIAS ===")
    
    # Preparar dados temporais
    df['Order Date'] = pd.to_datetime(df['Order Date'])
    df['Order Month'] = df['Order Date'].dt.to_period('M')
    
    # Agregar vendas por mês
    vendas_mensais = df.groupby('Order Month')['Sales'].sum().reset_index()
    vendas_mensais['Order Month'] = vendas_mensais['Order Month'].astype(str)
    vendas_mensais['Date'] = pd.to_datetime(vendas_mensais['Order Month'])
    vendas_mensais = vendas_mensais.sort_values('Date')
    
    # Converter para série temporal
    ts_data = vendas_mensais.set_index('Date')['Sales']
    
    # 1. ANÁLISE DE TENDÊNCIA LINEAR
    print("\n📈 ANÁLISE DE TENDÊNCIA:")
    
    # Preparar dados para regressão
    X = np.arange(len(ts_data)).reshape(-1, 1)
    y = ts_data.values
    
    # Regressão linear
    model_linear = LinearRegression()
    model_linear.fit(X, y)
    y_pred_linear = model_linear.predict(X)
    r2_linear = r2_score(y, y_pred_linear)
    
    # Regressão polinomial (grau 2)
    poly_features = PolynomialFeatures(degree=2)
    X_poly = poly_features.fit_transform(X)
    model_poly = LinearRegression()
    model_poly.fit(X_poly, y)
    y_pred_poly = model_poly.predict(X_poly)
    r2_poly = r2_score(y, y_pred_poly)
    
    print(f"• Tendência Linear - R²: {r2_linear:.3f}")
    print(f"• Tendência Polinomial - R²: {r2_poly:.3f}")
    
    # Determinar direção da tendência
    slope = model_linear.coef_[0]
    if slope > 0:
        trend_direction = "CRESCENTE"
        trend_emoji = "📈"
    else:
        trend_direction = "DECRESCENTE"
        trend_emoji = "📉"
    
    print(f"• Direção da Tendência: {trend_emoji} {trend_direction}")
    print(f"• Taxa de Crescimento: {slope:.2f} por período")
    
    # 2. ANÁLISE DE SAZONALIDADE
    print("\n🔄 ANÁLISE DE SAZONALIDADE:")
    
    # Decomposição sazonal
    try:
        decomposition = seasonal_decompose(ts_data, period=12, extrapolate_trend='freq')
        
        # Plot da decomposição
        fig, axes = plt.subplots(4, 1, figsize=(15, 12))
        
        # Dados originais
        axes[0].plot(ts_data.index, ts_data.values, color='blue')
        axes[0].set_title('Dados Originais', fontweight='bold')
        axes[0].grid(True, alpha=0.3)
        
        # Tendência
        axes[1].plot(decomposition.trend.index, decomposition.trend.values, color='red')
        axes[1].set_title('Tendência', fontweight='bold')
        axes[1].grid(True, alpha=0.3)
        
        # Sazonalidade
        axes[2].plot(decomposition.seasonal.index, decomposition.seasonal.values, color='green')
        axes[2].set_title('Sazonalidade', fontweight='bold')
        axes[2].grid(True, alpha=0.3)
        
        # Resíduos
        axes[3].plot(decomposition.resid.index, decomposition.resid.values, color='orange')
        axes[3].set_title('Resíduos', fontweight='bold')
        axes[3].grid(True, alpha=0.3)
        
        plt.tight_layout()
        plt.savefig('decomposicao_sazonal.png', dpi=300, bbox_inches='tight')
        plt.show()
        
        # Calcular força da sazonalidade
        seasonal_strength = np.std(decomposition.seasonal) / np.std(decomposition.resid + decomposition.seasonal)
        print(f"• Força da Sazonalidade: {seasonal_strength:.3f}")
        
        if seasonal_strength > 0.6:
            sazonalidade = "FORTE"
            saz_emoji = "🔴"
        elif seasonal_strength > 0.3:
            sazonalidade = "MÉDIA"
            saz_emoji = "🟡"
        else:
            sazonalidade = "FRACA"
            saz_emoji = "🟢"
        
        print(f"• Nível de Sazonalidade: {saz_emoji} {sazonalidade}")
        
    except Exception as e:
        print(f"Erro na decomposição sazonal: {e}")
    
    # 3. ANÁLISE POR MÊS DO ANO
    print("\n📅 ANÁLISE SAZONAL POR MÊS:")
    
    df['Month'] = df['Order Date'].dt.month
    vendas_por_mes = df.groupby('Month')['Sales'].sum()
    
    # Mapear nomes dos meses
    meses_nomes = {i: calendar.month_name[i] for i in range(1, 13)}
    vendas_por_mes_nome = vendas_por_mes.rename(index=meses_nomes)
    
    # Plot sazonal por mês
    plt.figure(figsize=(12, 6))
    colors = plt.cm.Set3(np.linspace(0, 1, len(vendas_por_mes_nome)))
    bars = plt.bar(vendas_por_mes_nome.index, vendas_por_mes_nome.values, color=colors)
    
    # Adicionar valores nas barras
    for bar, value in zip(bars, vendas_por_mes_nome.values):
        plt.text(bar.get_x() + bar.get_width()/2, bar.get_height() + 1000, 
                f'${value:,.0f}', ha='center', va='bottom', fontweight='bold')
    
    plt.title('Vendas por Mês do Ano - Análise Sazonal', fontsize=16, fontweight='bold')
    plt.xlabel('Mês')
    plt.ylabel('Vendas ($)')
    plt.xticks(rotation=45)
    plt.grid(True, alpha=0.3)
    plt.tight_layout()
    plt.savefig('sazonalidade_mensal.png', dpi=300, bbox_inches='tight')
    plt.show()
    
    # Identificar meses de pico e baixa
    mes_pico = vendas_por_mes_nome.idxmax()
    mes_baixa = vendas_por_mes_nome.idxmin()
    valor_pico = vendas_por_mes_nome.max()
    valor_baixa = vendas_por_mes_nome.min()
    
    print(f"• Mês de Pico: {mes_pico} (${valor_pico:,.2f})")
    print(f"• Mês de Baixa: {mes_baixa} (${valor_baixa:,.2f})")
    print(f"• Variação Sazonal: {((valor_pico - valor_baixa) / valor_baixa * 100):.1f}%")
    
    # 4. ANÁLISE DE ESTACIONARIEDADE
    print("\n📊 TESTE DE ESTACIONARIEDADE:")
    
    try:
        # Teste de Dickey-Fuller
        adf_result = adfuller(ts_data.dropna())
        adf_statistic = adf_result[0]
        p_value = adf_result[1]
        
        print(f"• Estatística ADF: {adf_statistic:.4f}")
        print(f"• P-valor: {p_value:.4f}")
        
        if p_value < 0.05:
            estacionaria = "ESTACIONÁRIA"
            est_emoji = "✅"
        else:
            estacionaria = "NÃO ESTACIONÁRIA"
            est_emoji = "❌"
        
        print(f"• Série Temporal: {est_emoji} {estacionaria}")
        
    except Exception as e:
        print(f"Erro no teste de estacionariedade: {e}")
    
    # 5. ANÁLISE DE CORRELAÇÃO TEMPORAL
    print("\n🔗 ANÁLISE DE CORRELAÇÃO TEMPORAL:")
    
    # Correlação entre vendas e lucro
    lucro_mensal = df.groupby('Order Month')['Profit'].sum()
    correlacao_vendas_lucro = np.corrcoef(ts_data.values, lucro_mensal.values)[0, 1]
    print(f"• Correlação Vendas vs Lucro: {correlacao_vendas_lucro:.3f}")
    
    # Correlação entre vendas e número de pedidos
    pedidos_mensal = df.groupby('Order Month')['Order ID'].nunique()
    correlacao_vendas_pedidos = np.corrcoef(ts_data.values, pedidos_mensal.values)[0, 1]
    print(f"• Correlação Vendas vs Pedidos: {correlacao_vendas_pedidos:.3f}")
    
    # 6. VISUALIZAÇÃO COMPARATIVA DE TENDÊNCIAS
    plt.figure(figsize=(15, 8))
    
    # Dados originais
    plt.plot(ts_data.index, ts_data.values, 'o-', label='Dados Reais', linewidth=2, markersize=6)
    
    # Tendência linear
    plt.plot(ts_data.index, y_pred_linear, 'r--', label=f'Tendência Linear (R²={r2_linear:.3f})', linewidth=2)
    
    # Tendência polinomial
    plt.plot(ts_data.index, y_pred_poly, 'g--', label=f'Tendência Polinomial (R²={r2_poly:.3f})', linewidth=2)
    
    plt.title('Análise de Tendências - Vendas Mensais', fontsize=16, fontweight='bold')
    plt.xlabel('Data')
    plt.ylabel('Vendas ($)')
    plt.legend()
    plt.grid(True, alpha=0.3)
    plt.xticks(rotation=45)
    plt.tight_layout()
    plt.savefig('analise_tendencias.png', dpi=300, bbox_inches='tight')
    plt.show()
    
    # 7. INSIGHTS E RECOMENDAÇÕES
    print("\n💡 INSIGHTS E RECOMENDAÇÕES:")
    print("-" * 50)
    
    # Insights baseados na análise
    insights = []
    
    if slope > 0:
        insights.append("✅ Tendência de crescimento identificada")
    else:
        insights.append("⚠️ Tendência de declínio identificada")
    
    if seasonal_strength > 0.6:
        insights.append("✅ Padrão sazonal forte detectado")
    elif seasonal_strength > 0.3:
        insights.append("🟡 Padrão sazonal moderado detectado")
    else:
        insights.append("🟢 Padrão sazonal fraco ou inexistente")
    
    if correlacao_vendas_lucro > 0.7:
        insights.append("✅ Alta correlação entre vendas e lucro")
    elif correlacao_vendas_lucro > 0.5:
        insights.append("🟡 Correlação moderada entre vendas e lucro")
    else:
        insights.append("⚠️ Baixa correlação entre vendas e lucro")
    
    # Recomendações
    recomendacoes = []
    
    if slope > 0:
        recomendacoes.append("🚀 Manter estratégias de crescimento")
    else:
        recomendacoes.append("🔍 Investigar causas do declínio")
    
    if seasonal_strength > 0.6:
        recomendacoes.append(f"📅 Planejar campanhas para {mes_pico}")
        recomendacoes.append(f"💡 Reduzir estoque para {mes_baixa}")
    
    if correlacao_vendas_lucro < 0.5:
        recomendacoes.append("💰 Otimizar mix de produtos para melhorar margem")
    
    # Exibir insights e recomendações
    for insight in insights:
        print(f"• {insight}")
    
    print("\n🎯 RECOMENDAÇÕES:")
    for rec in recomendacoes:
        print(f"• {rec}")
    
    return {
        'trend_direction': trend_direction,
        'trend_slope': slope,
        'seasonal_strength': seasonal_strength,
        'peak_month': mes_pico,
        'low_month': mes_baixa,
        'correlation_sales_profit': correlacao_vendas_lucro
    }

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
    analise_sazonalidade_tendencias(df)
    analise_categorias_produtos(df)
    analise_regioes(df)
    analise_lucratividade(df)
    analise_clientes(df)
    gerar_metricas_principais(df)
    criar_arquivo_metricas(df)
    
    print("\n=== ANÁLISE CONCLUÍDA ===")
    print("✅ Visualizações salvas como imagens PNG")
    print("✅ Análise de sazonalidade e tendências concluída")
    print("✅ Arquivos de métricas criados para Power BI")
    print("📊 Dados prontos para criação de dashboards!")

if __name__ == "__main__":
    main() 