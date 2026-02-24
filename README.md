# 🎮 Dashboard de Vendas Xbox: ETL & Analytics com Python

## 📝 Descrição do Projeto

Este projeto foi desenvolvido como parte de um desafio da DIO, com o objetivo de transformar dados brutos de vendas em um dashboard visual para tomada de decisão. Diferente da abordagem convencional em Excel, optei por construir um pipeline de dados automatizado utilizando Python e a biblioteca Pandas, garantindo maior escalabilidade e reprodutibilidade do processo.

## 🛠️ Tecnologias Utilizadas

* **Python 3.14:** Linguagem base para o processamento.

* **Pandas:** Biblioteca para manipulação e limpeza de dados (ETL).

* **Matplotlib & Seaborn:** Bibliotecas para geração do dashboard visual com identidade visual Xbox.

* **Openpyxl:** Engine para leitura e escrita de arquivos Excel.

## ⚙️ Processo de ETL (Extract, Transform, Load)

Para chegar ao resultado final, o script dashboard.py executou as seguintes etapas:

* **Extração:** Leitura dinâmica da aba específica de dados (B̳ases), ignorando metadados de design e linhas vazias.

* **Transformação:** Tratamento de cabeçalhos deslocados e limpeza de espaços em branco.

* **Conversão de tipos de dados:** (Datas e Valores Numéricos) para garantir a integridade da análise.

* **Criação de novas variáveis:** (Feature Engineering), como o agrupamento mensal das vendas.

* **Carga:** Exportação de um arquivo base_limpa.xlsx otimizado para uso em outras ferramentas de BI.

## 📊 Visualização dos Resultados

O dashboard final apresenta a evolução mensal do faturamento e a distribuição dos tipos de assinatura (Mensal, Trimestral e Anual), permitindo identificar padrões de consumo e estabilidade de receita ao longo do ano de 2024.

## 🚀 Como Executar

Clone o repositório.

Ative o ambiente virtual:

```Bash
python3 -m venv venv
source venv/bin/activate
```

Instale as dependências:

```Bash
pip install pandas openpyxl matplotlib seaborn
```

Execute o script:

```Bash
python dashboard.py
```
