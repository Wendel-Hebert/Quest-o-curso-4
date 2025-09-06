# 📊 Visualizador de Séries Temporais - Instruções de Uso

## 🎯 Objetivo
Este projeto cria visualizações de dados de séries temporais do fórum freeCodeCamp.org, mostrando padrões de visualizações de página de maio/2016 a dezembro/2019.

## 🚀 Como Executar

### 1. Instalação das Dependências
```bash
pip install -r requirements.txt
```

### 2. Execução Rápida
```bash
# Executar todas as funções e testes
python main.py

# Demonstração completa
python demo.py

# Teste individual das funções
python test_individual.py

# Teste final completo
python final_test.py
```

### 3. Testes Unitários
```bash
# Executar todos os testes
python -m unittest test_module.py

# Executar testes com detalhes
python -m unittest test_module.py -v
```

## 📈 Funções Disponíveis

### `draw_line_plot()`
- **Descrição**: Cria um gráfico de linha mostrando visualizações diárias
- **Título**: "Daily freeCodeCamp Forum Page Views 5/2016-12/2019"
- **Arquivo**: `line_plot.png`

### `draw_bar_plot()`
- **Descrição**: Cria um gráfico de barras com médias mensais por ano
- **Legenda**: Meses (Jan-Dec)
- **Arquivo**: `bar_plot.png`

### `draw_box_plot()`
- **Descrição**: Cria dois gráficos de caixa adjacentes
- **Gráfico 1**: "Year-wise Box Plot (Trend)" - distribuição por ano
- **Gráfico 2**: "Month-wise Box Plot (Seasonality)" - distribuição por mês
- **Arquivo**: `box_plot.png`

## 📁 Estrutura do Projeto

```
curso4/
├── time_series_visualizer.py  # Código principal
├── main.py                    # Arquivo de teste
├── test_module.py            # Testes unitários
├── fcc-forum-pageviews.csv   # Dados
├── requirements.txt          # Dependências
├── README.md                 # Documentação
├── INSTRUCOES.md            # Este arquivo
├── demo.py                  # Demonstração
└── *.png                    # Gráficos gerados
```

## 🔧 Uso Programático

```python
import time_series_visualizer

# Criar gráfico de linha
fig1 = time_series_visualizer.draw_line_plot()

# Criar gráfico de barras
fig2 = time_series_visualizer.draw_bar_plot()

# Criar gráficos de caixa
fig3 = time_series_visualizer.draw_box_plot()

# Acessar os dados limpos
data = time_series_visualizer.df
print(f"Registros: {len(data)}")
```

## 📊 Sobre os Dados

- **Fonte**: freeCodeCamp.org forum page views
- **Período**: 09/05/2016 a 03/12/2019
- **Limpeza**: Remove 2,5% superiores e inferiores (outliers)
- **Registros após limpeza**: ~1238 pontos de dados

## ✅ Validação

O projeto inclui testes unitários que verificam:
- ✓ Limpeza correta dos dados
- ✓ Títulos e rótulos dos gráficos
- ✓ Número correto de elementos visuais
- ✓ Formatação das legendas e eixos

## 🎨 Visualizações Geradas

1. **line_plot.png**: Tendência temporal das visualizações
2. **bar_plot.png**: Comparação mensal entre anos
3. **box_plot.png**: Distribuição e variabilidade dos dados

## 🔍 Insights Esperados

- **Crescimento**: Tendência geral de aumento nas visualizações
- **Sazonalidade**: Padrões mensais recorrentes
- **Variabilidade**: Distribuição dos dados ao longo do tempo

## 🛠️ Tecnologias Utilizadas

- **Pandas**: Manipulação e análise de dados
- **Matplotlib**: Criação de gráficos
- **Seaborn**: Visualizações estatísticas avançadas
- **Python**: Linguagem de programação

## 📞 Suporte

Para dúvidas ou problemas:
1. Verifique se todas as dependências estão instaladas
2. Execute os testes unitários para validar o funcionamento
3. Consulte os arquivos de exemplo (demo.py, test_*.py)
