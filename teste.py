import pandas as pd

caminho = '/Users/cristiano/Desktop/DESAFIOS-DIO-2026/desafio-dashboard_vendas/base.xlsx'

try:
    # 1. Verificar quais abas existem no arquivo
    xl = pd.ExcelFile(caminho)
    print(f"✅ Abas encontradas no arquivo: {xl.sheet_names}")
    
    # 2. Ler a primeira aba para ver o conteúdo bruto
    df_teste = pd.read_excel(caminho, sheet_name=0).head(10)
    print("\n🔍 Conteúdo das primeiras 10 linhas da primeira aba:")
    print(df_teste)
    
except Exception as e:
    print(f"❌ Erro ao tentar ler o arquivo: {e}")