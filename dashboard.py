import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns

caminho = 'base.xlsx'

# 1. Carregamos especificamente a aba de dados
# Nota: Usei o nome exato que o seu diagnóstico retornou
df = pd.read_excel(caminho, sheet_name='B̳ases')

# 2. Como vimos antes, pode haver linhas vazias no topo. 
# Vamos limpar colunas 'Unnamed' e procurar o cabeçalho real
if 'Subscriber ID' not in df.columns:
    for i, row in df.iterrows():
        if 'Subscriber ID' in row.values:
            df.columns = row.str.strip() # Define a linha como cabeçalho e limpa espaços
            df = df.iloc[i+1:].reset_index(drop=True)
            break

# 3. Conversão de tipos
if 'Start Date' in df.columns:
    df['Start Date'] = pd.to_datetime(df['Start Date'])
    df['Mes'] = df['Start Date'].dt.strftime('%Y-%m')
    
    print("✅ SUCESSO! Dados da aba 'Bases' carregados.")
    print(f"Total de registros: {len(df)}")
    print("\nResumo do faturamento por mês:")
    # Converte Total Value para numérico caso venha como texto
    df['Total Value'] = pd.to_numeric(df['Total Value'], errors='coerce')
    print(df.groupby('Mes')['Total Value'].sum())
else:
    print("❌ Ainda há algo errado com o nome das colunas.")
    print("Colunas atuais:", df.columns.tolist())


# 5. Exportação para o Dashboard Final
caminho_saida = 'base_limpa.xlsx'

# Vamos salvar apenas as colunas importantes para o seu Dashboard
colunas_dashboard = ['Subscriber ID', 'Name', 'Plan', 'Start Date', 'Mes', 'Subscription Type', 'Total Value']

try:
    df[colunas_dashboard].to_excel(caminho_saida, index=False)
    print(f"\n🚀 Arquivo '{caminho_saida}' gerado com sucesso!")
    print("Agora você pode usá-lo para criar suas Tabelas Dinâmicas no Excel.")
except Exception as e:
    print(f"❌ Erro ao salvar o arquivo: {e}")


# Configurando o estilo visual (Escuro como o Xbox)
plt.style.use('dark_background')
plt.rcParams['figure.facecolor'] = '#101010'
plt.rcParams['axes.facecolor'] = '#101010'

# Criando a figura para o Dashboard (1 tela com 2 gráficos)
fig, (ax1, ax2) = plt.subplots(1, 2, figsize=(16, 6))
fig.suptitle('DASHBOARD DE VENDAS XBOX', fontsize=20, color='#22C55E', fontweight='bold')

# --- GRÁFICO 1: Faturamento Mensal ---
faturamento = df.groupby('Mes')['Total Value'].sum().reset_index()
sns.lineplot(data=faturamento, x='Mes', y='Total Value', marker='o', color='#22C55E', ax=ax1, linewidth=3)
ax1.set_title('Evolução do Faturamento', color='white', pad=20)
ax1.set_xlabel('Mês', color='gray')
ax1.set_ylabel('Total (R$)', color='gray')
ax1.grid(color='#333333', linestyle='--')

# --- GRÁFICO 2: Distribuição por Tipo de Assinatura ---
assinaturas = df['Subscription Type'].value_counts()
colors = ['#22C55E', '#16a34a', '#15803d'] # Tons de verde Xbox
ax2.pie(assinaturas, labels=assinaturas.index, autopct='%1.1f%%', colors=colors, startangle=140, explode=(0.05, 0, 0))
ax2.set_title('Tipos de Assinatura', color='white', pad=20)

# Finalização e Exibição
plt.tight_layout(rect=[0, 0.03, 1, 0.95])
print("\n🖥️ Abrindo Dashboard visual...")
plt.show()

# Opcional: Salvar o dashboard como imagem para o GitHub
fig.savefig('dashboard_xbox.png', dpi=300)