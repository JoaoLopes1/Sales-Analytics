import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns
from datetime import datetime
import warnings
warnings.filterwarnings('ignore')

def gerar_relatorio_executivo():
    """Gera relatório executivo com principais insights"""
    print("=== GERANDO RELATÓRIO EXECUTIVO ===")
    
    # Carregar dados limpos
    df = pd.read_csv('superstore_limpo.csv')
    
    # Converter datas
    df['Order Date'] = pd.to_datetime(df['Order Date'])
    
    # Calcular métricas principais
    total_vendas = df['Sales'].sum()
    total_lucro = df['Profit'].sum()
    margem_lucro = (total_lucro / total_vendas) * 100
    total_pedidos = df['Order ID'].nunique()
    total_clientes = df['Customer ID'].nunique()
    
    # Análises por categoria
    vendas_categoria = df.groupby('Category')['Sales'].sum().sort_values(ascending=False)
    lucro_categoria = df.groupby('Category')['Profit'].sum().sort_values(ascending=False)
    
    # Análises por região
    vendas_regiao = df.groupby('Region')['Sales'].sum().sort_values(ascending=False)
    
    # Análises por segmento
    vendas_segmento = df.groupby('Segment')['Sales'].sum().sort_values(ascending=False)
    
    # Top produtos
    top_produtos = df.groupby('Product Name')['Sales'].sum().sort_values(ascending=False).head(10)
    
    # Top clientes
    top_clientes = df.groupby('Customer Name')['Sales'].sum().sort_values(ascending=False).head(10)
    
    # Análise temporal
    df['Order Month'] = df['Order Date'].dt.to_period('M')
    vendas_mensais = df.groupby('Order Month')['Sales'].sum()
    
    print("\n" + "="*60)
    print("RELATÓRIO EXECUTIVO - SUPERSTORE")
    print("="*60)
    print(f"Data de geração: {datetime.now().strftime('%d/%m/%Y %H:%M')}")
    print("="*60)
    
    print("\n📊 MÉTRICAS GERAIS")
    print("-" * 40)
    print(f"💰 Total de Vendas: ${total_vendas:,.2f}")
    print(f"💵 Total de Lucro: ${total_lucro:,.2f}")
    print(f"📈 Margem de Lucro: {margem_lucro:.2f}%")
    print(f"📦 Total de Pedidos: {total_pedidos:,}")
    print(f"👥 Total de Clientes: {total_clientes:,}")
    print(f"📊 Venda Média por Pedido: ${total_vendas/total_pedidos:,.2f}")
    
    print("\n🏆 TOP PERFORMERS")
    print("-" * 40)
    
    print("\n📦 CATEGORIAS:")
    for i, (categoria, vendas) in enumerate(vendas_categoria.items(), 1):
        lucro = lucro_categoria[categoria]
        margem = (lucro / vendas) * 100
        print(f"{i}. {categoria}: ${vendas:,.2f} | Lucro: ${lucro:,.2f} | Margem: {margem:.1f}%")
    
    print("\n🌍 REGIÕES:")
    for i, (regiao, vendas) in enumerate(vendas_regiao.items(), 1):
        lucro = df[df['Region'] == regiao]['Profit'].sum()
        margem = (lucro / vendas) * 100
        print(f"{i}. {regiao}: ${vendas:,.2f} | Lucro: ${lucro:,.2f} | Margem: {margem:.1f}%")
    
    print("\n👥 SEGMENTOS:")
    for i, (segmento, vendas) in enumerate(vendas_segmento.items(), 1):
        lucro = df[df['Segment'] == segmento]['Profit'].sum()
        margem = (lucro / vendas) * 100
        print(f"{i}. {segmento}: ${vendas:,.2f} | Lucro: ${lucro:,.2f} | Margem: {margem:.1f}%")
    
    print("\n🏆 TOP 5 PRODUTOS:")
    for i, (produto, vendas) in enumerate(top_produtos.head().items(), 1):
        print(f"{i}. {produto}: ${vendas:,.2f}")
    
    print("\n👑 TOP 5 CLIENTES:")
    for i, (cliente, vendas) in enumerate(top_clientes.head().items(), 1):
        print(f"{i}. {cliente}: ${vendas:,.2f}")
    
    print("\n📈 INSIGHTS ESTRATÉGICOS")
    print("-" * 40)
    
    # Identificar melhor categoria
    melhor_categoria = vendas_categoria.index[0]
    melhor_regiao = vendas_regiao.index[0]
    melhor_segmento = vendas_segmento.index[0]
    
    print(f"🎯 Categoria com maior volume: {melhor_categoria}")
    print(f"🌍 Região com melhor performance: {melhor_regiao}")
    print(f"👥 Segmento mais lucrativo: {melhor_segmento}")
    
    # Análise de sazonalidade
    vendas_por_mes = df.groupby(df['Order Date'].dt.month)['Sales'].sum()
    mes_maior_venda = vendas_por_mes.idxmax()
    mes_menor_venda = vendas_por_mes.idxmin()
    
    meses = {
        1: 'Janeiro', 2: 'Fevereiro', 3: 'Março', 4: 'Abril',
        5: 'Maio', 6: 'Junho', 7: 'Julho', 8: 'Agosto',
        9: 'Setembro', 10: 'Outubro', 11: 'Novembro', 12: 'Dezembro'
    }
    
    print(f"📅 Mês com maior vendas: {meses[mes_maior_venda]}")
    print(f"📅 Mês com menor vendas: {meses[mes_menor_venda]}")
    
    # Análise de lucratividade
    categoria_mais_lucrativa = lucro_categoria.index[0]
    categoria_menos_lucrativa = lucro_categoria.index[-1]
    
    print(f"💎 Categoria mais lucrativa: {categoria_mais_lucrativa}")
    print(f"⚠️  Categoria menos lucrativa: {categoria_menos_lucrativa}")
    
    print("\n🎯 RECOMENDAÇÕES")
    print("-" * 40)
    print("1. 🚀 Focar em produtos da categoria mais vendida")
    print("2. 🌍 Expandir operações na região de melhor performance")
    print("3. 👥 Desenvolver estratégias específicas para o segmento líder")
    print("4. 📅 Planejar campanhas sazonais baseadas nos meses de pico")
    print("5. 💎 Investigar oportunidades na categoria menos lucrativa")
    print("6. 👑 Desenvolver programas de fidelização para top clientes")
    print("7. 📊 Monitorar continuamente a margem de lucro")
    print("8. 🔄 Implementar análise preditiva para otimizar estoque")
    
    print("\n" + "="*60)
    print("RELATÓRIO CONCLUÍDO")
    print("="*60)
    
    # Salvar relatório em arquivo de texto
    with open('relatorio_executivo.txt', 'w', encoding='utf-8') as f:
        f.write("RELATÓRIO EXECUTIVO - SUPERSTORE\n")
        f.write("="*60 + "\n")
        f.write(f"Data de geração: {datetime.now().strftime('%d/%m/%Y %H:%M')}\n")
        f.write("="*60 + "\n\n")
        
        f.write("MÉTRICAS GERAIS\n")
        f.write("-" * 40 + "\n")
        f.write(f"Total de Vendas: ${total_vendas:,.2f}\n")
        f.write(f"Total de Lucro: ${total_lucro:,.2f}\n")
        f.write(f"Margem de Lucro: {margem_lucro:.2f}%\n")
        f.write(f"Total de Pedidos: {total_pedidos:,}\n")
        f.write(f"Total de Clientes: {total_clientes:,}\n")
        f.write(f"Venda Média por Pedido: ${total_vendas/total_pedidos:,.2f}\n")
        
        f.write("\nTOP PERFORMERS\n")
        f.write("-" * 40 + "\n")
        
        f.write("\nCATEGORIAS:\n")
        for i, (categoria, vendas) in enumerate(vendas_categoria.items(), 1):
            lucro = lucro_categoria[categoria]
            margem = (lucro / vendas) * 100
            f.write(f"{i}. {categoria}: ${vendas:,.2f} | Lucro: ${lucro:,.2f} | Margem: {margem:.1f}%\n")
        
        f.write("\nREGIÕES:\n")
        for i, (regiao, vendas) in enumerate(vendas_regiao.items(), 1):
            lucro = df[df['Region'] == regiao]['Profit'].sum()
            margem = (lucro / vendas) * 100
            f.write(f"{i}. {regiao}: ${vendas:,.2f} | Lucro: ${lucro:,.2f} | Margem: {margem:.1f}%\n")
        
        f.write("\nSEGMENTOS:\n")
        for i, (segmento, vendas) in enumerate(vendas_segmento.items(), 1):
            lucro = df[df['Segment'] == segmento]['Profit'].sum()
            margem = (lucro / vendas) * 100
            f.write(f"{i}. {segmento}: ${vendas:,.2f} | Lucro: ${lucro:,.2f} | Margem: {margem:.1f}%\n")
        
        f.write("\nTOP 5 PRODUTOS:\n")
        for i, (produto, vendas) in enumerate(top_produtos.head().items(), 1):
            f.write(f"{i}. {produto}: ${vendas:,.2f}\n")
        
        f.write("\nTOP 5 CLIENTES:\n")
        for i, (cliente, vendas) in enumerate(top_clientes.head().items(), 1):
            f.write(f"{i}. {cliente}: ${vendas:,.2f}\n")
        
        f.write("\nINSIGHTS ESTRATÉGICOS\n")
        f.write("-" * 40 + "\n")
        f.write(f"Categoria com maior volume: {melhor_categoria}\n")
        f.write(f"Região com melhor performance: {melhor_regiao}\n")
        f.write(f"Segmento mais lucrativo: {melhor_segmento}\n")
        f.write(f"Mês com maior vendas: {meses[mes_maior_venda]}\n")
        f.write(f"Mês com menor vendas: {meses[mes_menor_venda]}\n")
        f.write(f"Categoria mais lucrativa: {categoria_mais_lucrativa}\n")
        f.write(f"Categoria menos lucrativa: {categoria_menos_lucrativa}\n")
        
        f.write("\nRECOMENDAÇÕES\n")
        f.write("-" * 40 + "\n")
        f.write("1. Focar em produtos da categoria mais vendida\n")
        f.write("2. Expandir operações na região de melhor performance\n")
        f.write("3. Desenvolver estratégias específicas para o segmento líder\n")
        f.write("4. Planejar campanhas sazonais baseadas nos meses de pico\n")
        f.write("5. Investigar oportunidades na categoria menos lucrativa\n")
        f.write("6. Desenvolver programas de fidelização para top clientes\n")
        f.write("7. Monitorar continuamente a margem de lucro\n")
        f.write("8. Implementar análise preditiva para otimizar estoque\n")
        
        f.write("\n" + "="*60 + "\n")
        f.write("RELATÓRIO CONCLUÍDO\n")
        f.write("="*60 + "\n")

if __name__ == "__main__":
    gerar_relatorio_executivo() 