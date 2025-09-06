#!/usr/bin/env python3

print("Iniciando teste...")

try:
    import pandas as pd
    print("✓ Pandas importado com sucesso")
except ImportError as e:
    print("✗ Erro ao importar pandas:", e)
    exit(1)

try:
    import matplotlib.pyplot as plt
    print("✓ Matplotlib importado com sucesso")
except ImportError as e:
    print("✗ Erro ao importar matplotlib:", e)
    exit(1)

try:
    import seaborn as sns
    print("✓ Seaborn importado com sucesso")
except ImportError as e:
    print("✗ Erro ao importar seaborn:", e)
    exit(1)

try:
    # Teste de leitura do CSV
    df = pd.read_csv('fcc-forum-pageviews.csv', parse_dates=['date'], index_col='date')
    print(f"✓ CSV lido com sucesso. Shape: {df.shape}")
    print(f"✓ Primeiras 3 linhas:")
    print(df.head(3))
    
    # Teste de limpeza dos dados
    original_count = len(df)
    df_clean = df[(df['value'] >= df['value'].quantile(0.025)) & 
                  (df['value'] <= df['value'].quantile(0.975))]
    clean_count = len(df_clean)
    print(f"✓ Dados limpos: {original_count} -> {clean_count} registros")
    
    # Teste de criação de gráfico simples
    fig, ax = plt.subplots(figsize=(10, 4))
    ax.plot(df_clean.index, df_clean['value'], color='red', linewidth=1)
    ax.set_title('Teste - Daily freeCodeCamp Forum Page Views')
    ax.set_xlabel('Date')
    ax.set_ylabel('Page Views')
    
    # Salvar o gráfico
    fig.savefig('test_line_plot.png', dpi=100, bbox_inches='tight')
    plt.close(fig)
    print("✓ Gráfico de linha criado e salvo como 'test_line_plot.png'")
    
    print("\n🎉 Todos os testes passaram com sucesso!")
    
except Exception as e:
    print(f"✗ Erro durante o teste: {e}")
    import traceback
    traceback.print_exc()
