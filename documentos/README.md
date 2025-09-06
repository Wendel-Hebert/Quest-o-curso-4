# Visualizador de Séries Temporais

Este projeto visualiza dados de séries temporais usando gráficos de linhas, barras e caixa. Utiliza Pandas, Matplotlib e Seaborn para visualizar um conjunto de dados contendo o número de visualizações de página por dia no fórum freeCodeCamp.org de 09/05/2016 a 03/12/2019.

## Funcionalidades

### 1. Importação e Limpeza de Dados
- Importa dados do arquivo "fcc-forum-pageviews.csv" usando Pandas
- Define o índice para a coluna 'date'
- Limpa os dados filtrando os dias em que as visualizações de página estavam nos 2,5% superiores ou inferiores do conjunto de dados

### 2. Gráfico de Linhas (`draw_line_plot`)
- Cria um gráfico de linhas usando Matplotlib
- Título: "Daily freeCodeCamp Forum Page Views 5/2016-12/2019"
- Eixo X: "Date"
- Eixo Y: "Page Views"

### 3. Gráfico de Barras (`draw_bar_plot`)
- Mostra visualizações médias diárias de páginas para cada mês agrupadas por ano
- Legenda com rótulos dos meses (Jan-Dec)
- Eixo X: "Years"
- Eixo Y: "Average Page Views"

### 4. Gráficos de Caixa (`draw_box_plot`)
- Cria dois gráficos de caixa adjacentes usando Seaborn
- Primeiro gráfico: "Year-wise Box Plot (Trend)" - mostra distribuição por ano
- Segundo gráfico: "Month-wise Box Plot (Seasonality)" - mostra distribuição por mês
- Rótulos dos meses começam em "Jan"

## Arquivos

- `time_series_visualizer.py`: Código principal com as funções de visualização
- `main.py`: Arquivo para testar o código durante o desenvolvimento
- `test_module.py`: Testes unitários para validar as funcionalidades
- `fcc-forum-pageviews.csv`: Conjunto de dados com visualizações de página
- `README.md`: Este arquivo de documentação

## Como Usar

1. Execute `python main.py` para testar todas as funções e executar os testes
2. As imagens dos gráficos serão salvas como:
   - `line_plot.png`
   - `bar_plot.png`
   - `box_plot.png`

## Dependências

- pandas
- matplotlib
- seaborn

## Instalação das Dependências

```bash
pip install pandas matplotlib seaborn
```

## Testes

Os testes unitários verificam:
- Limpeza correta dos dados (1238 pontos de dados após filtragem)
- Títulos e rótulos corretos dos gráficos
- Número correto de elementos visuais em cada gráfico
- Formatação adequada das legendas e eixos
