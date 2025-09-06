#!/usr/bin/env python3

import time_series_visualizer
import os
import unittest

print("=== TESTE FINAL DO PROJETO ===\n")

# Teste 1: Verificar dados
print("1. Verificando dados...")
print(f"   - Registros carregados: {len(time_series_visualizer.df)}")
print(f"   - Período: {time_series_visualizer.df.index.min()} a {time_series_visualizer.df.index.max()}")
print(f"   - Valores min/max: {time_series_visualizer.df['value'].min()} / {time_series_visualizer.df['value'].max()}")

# Teste 2: Criar gráficos
print("\n2. Criando gráficos...")

try:
    fig1 = time_series_visualizer.draw_line_plot()
    print("   ✓ Gráfico de linha criado")
except Exception as e:
    print(f"   ✗ Erro no gráfico de linha: {e}")

try:
    fig2 = time_series_visualizer.draw_bar_plot()
    print("   ✓ Gráfico de barras criado")
except Exception as e:
    print(f"   ✗ Erro no gráfico de barras: {e}")

try:
    fig3 = time_series_visualizer.draw_box_plot()
    print("   ✓ Gráfico de caixa criado")
except Exception as e:
    print(f"   ✗ Erro no gráfico de caixa: {e}")

# Teste 3: Verificar arquivos
print("\n3. Verificando arquivos criados...")
expected_files = ['line_plot.png', 'bar_plot.png', 'box_plot.png']
for filename in expected_files:
    if os.path.exists(filename):
        size = os.path.getsize(filename)
        print(f"   ✓ {filename} ({size} bytes)")
    else:
        print(f"   ✗ {filename} não encontrado")

# Teste 4: Executar testes unitários
print("\n4. Executando testes unitários...")
try:
    # Importar e executar testes
    import test_module
    
    # Executar cada classe de teste
    test_classes = [
        test_module.DataCleaningTestCase,
        test_module.LinePlotTestCase,
        test_module.BarPlotTestCase,
        test_module.BoxPlotTestCase
    ]
    
    total_tests = 0
    passed_tests = 0
    
    for test_class in test_classes:
        suite = unittest.TestLoader().loadTestsFromTestCase(test_class)
        runner = unittest.TextTestRunner(verbosity=0, stream=open(os.devnull, 'w'))
        result = runner.run(suite)
        
        total_tests += result.testsRun
        passed_tests += result.testsRun - len(result.failures) - len(result.errors)
        
        class_name = test_class.__name__
        if result.failures or result.errors:
            print(f"   ✗ {class_name}: {len(result.failures + result.errors)} falhas")
        else:
            print(f"   ✓ {class_name}: todos os testes passaram")
    
    print(f"\n   Resumo: {passed_tests}/{total_tests} testes passaram")
    
except Exception as e:
    print(f"   ✗ Erro ao executar testes: {e}")

print("\n=== FIM DO TESTE ===")
print("\n🎉 Projeto de visualização de séries temporais concluído!")
print("\nArquivos principais:")
print("- time_series_visualizer.py: Código principal")
print("- main.py: Arquivo de teste")
print("- test_module.py: Testes unitários")
print("- fcc-forum-pageviews.csv: Dados")
print("- README.md: Documentação")
print("\nPara usar:")
print("1. Execute 'python main.py' para testar todas as funções")
print("2. Execute 'python -m unittest test_module.py' para testes unitários")
print("3. Importe as funções: from time_series_visualizer import draw_line_plot, draw_bar_plot, draw_box_plot")
