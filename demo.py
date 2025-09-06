#!/usr/bin/env python3
"""
Demonstração do Visualizador de Séries Temporais
Este script demonstra como usar as funções de visualização.
"""

import time_series_visualizer
import matplotlib.pyplot as plt

def main():
    print("🚀 Demonstração do Visualizador de Séries Temporais")
    print("=" * 50)
    
    # Informações sobre os dados
    print(f"📊 Dados carregados: {len(time_series_visualizer.df)} registros")
    print(f"📅 Período: {time_series_visualizer.df.index.min().strftime('%d/%m/%Y')} a {time_series_visualizer.df.index.max().strftime('%d/%m/%Y')}")
    print(f"📈 Visualizações: {time_series_visualizer.df['value'].min():,} a {time_series_visualizer.df['value'].max():,}")
    
    print("\n🎨 Criando visualizações...")
    
    # Gráfico de linha
    print("1. Gráfico de linha - Visualizações diárias ao longo do tempo")
    fig1 = time_series_visualizer.draw_line_plot()
    print("   ✅ line_plot.png criado")
    
    # Gráfico de barras
    print("2. Gráfico de barras - Média mensal por ano")
    fig2 = time_series_visualizer.draw_bar_plot()
    print("   ✅ bar_plot.png criado")
    
    # Gráfico de caixa
    print("3. Gráficos de caixa - Distribuição por ano e mês")
    fig3 = time_series_visualizer.draw_box_plot()
    print("   ✅ box_plot.png criado")
    
    print("\n✨ Todas as visualizações foram criadas com sucesso!")
    print("\n📁 Arquivos gerados:")
    print("   • line_plot.png - Gráfico de linha temporal")
    print("   • bar_plot.png - Gráfico de barras mensal")
    print("   • box_plot.png - Gráficos de caixa (tendência e sazonalidade)")
    
    print("\n🔍 Insights dos dados:")
    print("   • O gráfico de linha mostra a tendência geral de crescimento")
    print("   • O gráfico de barras revela padrões mensais e anuais")
    print("   • Os gráficos de caixa mostram a distribuição e variabilidade")
    
    print("\n🎯 Para usar em seus próprios projetos:")
    print("   from time_series_visualizer import draw_line_plot, draw_bar_plot, draw_box_plot")
    print("   fig1 = draw_line_plot()")
    print("   fig2 = draw_bar_plot()")
    print("   fig3 = draw_box_plot()")

if __name__ == "__main__":
    main()
