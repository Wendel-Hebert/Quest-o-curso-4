#!/usr/bin/env python3

import time_series_visualizer
import os

print("Testando funções individuais...")

try:
    # Teste do gráfico de linha
    print("1. Testando draw_line_plot...")
    fig1 = time_series_visualizer.draw_line_plot()
    print("✓ Gráfico de linha criado")
    
    # Teste do gráfico de barras
    print("2. Testando draw_bar_plot...")
    fig2 = time_series_visualizer.draw_bar_plot()
    print("✓ Gráfico de barras criado")
    
    # Teste do gráfico de caixa
    print("3. Testando draw_box_plot...")
    fig3 = time_series_visualizer.draw_box_plot()
    print("✓ Gráfico de caixa criado")
    
    # Verificar arquivos criados
    files = os.listdir('.')
    png_files = [f for f in files if f.endswith('.png')]
    print(f"4. Arquivos PNG criados: {png_files}")
    
    # Verificar dados
    print(f"5. Dados carregados: {len(time_series_visualizer.df)} registros")
    print(f"6. Período dos dados: {time_series_visualizer.df.index.min()} a {time_series_visualizer.df.index.max()}")
    
    print("\n🎉 Todos os gráficos foram criados com sucesso!")
    
except Exception as e:
    print(f"✗ Erro: {e}")
    import traceback
    traceback.print_exc()
