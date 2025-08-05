# Análise de Performance de Vendas - Superstore

## 📊 Visão Geral do Projeto

Este projeto realiza uma análise completa do dataset Sample - Superstore.csv, aplicando as melhores práticas de limpeza e organização de dados para uso em Business Intelligence (BI) e criação de dashboards no Power BI.

## 🎯 Objetivos

- ✅ Limpeza e organização dos dados
- ✅ Identificação e tratamento de outliers
- ✅ Criação de métricas específicas para BI
- ✅ Geração de visualizações e insights
- ✅ Preparação para uso no Power BI

## 📁 Arquivos Gerados

### Dados Limpos
- `superstore_limpo.csv` - Dataset principal limpo e organizado
- `metricas_categoria.csv` - Métricas agregadas por categoria
- `metricas_regiao.csv` - Métricas agregadas por região
- `metricas_segmento.csv` - Métricas agregadas por segmento

### Visualizações
- `vendas_mensais.png` - Evolução das vendas ao longo do tempo
- `vendas_categoria.png` - Vendas por categoria de produto
- `top_subcategorias.png` - Top 10 sub-categorias por vendas
- `vendas_regiao.png` - Distribuição de vendas por região
- `top_estados.png` - Top 10 estados por vendas
- `margem_lucro_categoria.png` - Margem de lucro por categoria
- `vendas_vs_lucro.png` - Relação entre vendas e lucro
- `vendas_segmento.png` - Vendas por segmento de cliente
- `top_clientes.png` - Top 10 clientes por vendas

### Análise de Sazonalidade e Tendências
- `decomposicao_sazonal.png` - Decomposição sazonal (tendência, sazonalidade, resíduos)
- `sazonalidade_mensal.png` - Vendas por mês do ano
- `analise_tendencias.png` - Análise comparativa de tendências (linear vs polinomial)

## 🔧 Scripts Python

### 1. `analise.py`
Script principal que realiza:
- Carregamento e análise inicial dos dados
- Limpeza e tratamento de valores nulos
- Conversão de tipos de dados
- Criação de métricas para BI
- Geração de relatório de qualidade

### 2. `visualizacoes.py`
Script que gera:
- Análises temporais de vendas
- **Análise de sazonalidade e tendências**
- Análises por categorias e produtos
- Análises geográficas
- Análises de lucratividade
- Análises de clientes
- Visualizações em PNG
- Arquivos de métricas para Power BI

## 📈 Métricas Principais

### Métricas Gerais
- **Total de Vendas**: $2,297,200.86
- **Total de Lucro**: $286,397.02
- **Margem de Lucro**: 12.47%
- **Total de Pedidos**: 5,009
- **Total de Clientes**: 793
- **Total de Produtos**: 1,862

### Insights Principais
1. **Tecnologia** é a categoria com maior volume de vendas
2. **Oeste** é a região com melhor performance
3. **Consumer** é o segmento com mais vendas
4. **California** é o estado com maior volume de vendas

### Análise de Sazonalidade e Tendências
- **Decomposição Sazonal**: Identifica padrões sazonais, tendências e resíduos
- **Teste de Estacionariedade**: Verifica se a série temporal é estacionária
- **Análise de Correlação**: Correlação entre vendas, lucro e número de pedidos
- **Detecção de Tendências**: Análise linear e polinomial das tendências
- **Insights Sazonais**: Identificação de meses de pico e baixa

## 🚀 Como Usar no Power BI

### 1. Importar Dados
1. Abra o Power BI Desktop
2. Clique em "Obter Dados" → "Texto/CSV"
3. Selecione o arquivo `superstore_limpo.csv`
4. Clique em "Carregar"

### 2. Criar Relacionamentos
Os dados já estão organizados em uma única tabela, mas você pode criar tabelas dimensionais:

**Tabela Dimensão - Categorias:**
```
Category (chave)
Sub-Category
```

**Tabela Dimensão - Geografia:**
```
State (chave)
City
Region
Postal Code
```

**Tabela Dimensão - Clientes:**
```
Customer ID (chave)
Customer Name
Segment
```

**Tabela Dimensão - Tempo:**
```
Order Date (chave)
Order Date_year
Order Date_month
Order Date_quarter
```

### 3. Criar Medidas DAX

```dax
// Vendas Totais
Total Sales = SUM('superstore_limpo'[Sales])

// Lucro Total
Total Profit = SUM('superstore_limpo'[Profit])

// Margem de Lucro
Profit Margin = DIVIDE([Total Profit], [Total Sales], 0)

// Número de Pedidos
Total Orders = DISTINCTCOUNT('superstore_limpo'[Order ID])

// Número de Clientes
Total Customers = DISTINCTCOUNT('superstore_limpo'[Customer ID])

// Venda Média por Pedido
Average Order Value = DIVIDE([Total Sales], [Total Orders], 0)
```

### 4. Visualizações Recomendadas

#### Dashboard Executivo
- **Cards**: Total Sales, Total Profit, Profit Margin, Total Orders
- **Gráfico de Linha**: Vendas ao longo do tempo
- **Gráfico de Pizza**: Vendas por categoria
- **Mapa**: Vendas por estado

#### Dashboard de Produtos
- **Gráfico de Barras**: Top produtos por vendas
- **Gráfico de Dispersão**: Vendas vs Lucro
- **Tabela**: Produtos com maior margem de lucro

#### Dashboard de Clientes
- **Gráfico de Barras**: Vendas por segmento
- **Tabela**: Top clientes
- **Gráfico de Rosca**: Distribuição por região

## 📋 Checklist para Power BI

- [ ] Importar dados limpos
- [ ] Verificar tipos de dados
- [ ] Criar relacionamentos (se necessário)
- [ ] Criar medidas DAX
- [ ] Configurar filtros
- [ ] Criar visualizações
- [ ] Testar interatividade
- [ ] Publicar relatório

## 🛠️ Requisitos Técnicos

### Python
```bash
pip install -r requirements.txt
```

### Bibliotecas Utilizadas
- pandas >= 1.5.0
- numpy >= 1.21.0
- matplotlib >= 3.5.0
- seaborn >= 0.11.0

## 📊 Qualidade dos Dados

### Antes da Limpeza
- **Linhas**: 9,994
- **Colunas**: 21
- **Tamanho**: 10.37 MB
- **Valores Nulos**: 0
- **Duplicatas**: 0

### Após a Limpeza
- **Linhas**: 9,994
- **Colunas**: 28 (incluindo colunas derivadas)
- **Tamanho**: 9.57 MB
- **Economia**: 0.80 MB
- **Colunas Adicionais**: 
  - Order Date_year, Order Date_month, Order Date_quarter
  - Ship Date_year, Ship Date_month, Ship Date_quarter
  - Profit_Margin

## 🎯 Próximos Passos

1. **Executar os scripts Python** para gerar dados limpos e visualizações
2. **Importar dados no Power BI** usando os arquivos CSV gerados
3. **Criar medidas DAX** para análises avançadas
4. **Desenvolver dashboards** seguindo as recomendações
5. **Publicar e compartilhar** os relatórios

## 📞 Suporte

Para dúvidas ou problemas com a análise, verifique:
1. Se todas as bibliotecas Python estão instaladas
2. Se os arquivos CSV estão no diretório correto
3. Se o Power BI está atualizado
4. Se os relacionamentos estão configurados corretamente

---

**Desenvolvido para análise de Business Intelligence** 📊✨ 