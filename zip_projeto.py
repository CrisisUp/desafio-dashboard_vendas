import zipfile
import os

# Arquivos que vamos incluir
arquivos = [
    'dashboard.py',
    'base.xlsx',
    'base_limpa.xlsx',
    'dashboard_xbox.png'
]

nome_zip = 'Desafio_Dashboard_Xbox_Cristiano.zip'

with zipfile.ZipFile(nome_zip, 'w') as zipf:
    for arquivo in arquivos:
        if os.path.exists(arquivo):
            zipf.write(arquivo)
            print(f"✅ Adicionado: {arquivo}")
        else:
            print(f"⚠️ Aviso: {arquivo} não encontrado e será ignorado.")

print(f"\n🚀 Tudo pronto! Seu arquivo {nome_zip} foi gerado.")