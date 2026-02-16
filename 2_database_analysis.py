import pandas as pd
import sqlite3

# 1. CONEXÃO E CRIAÇÃO DO BANCO (CONNECT & CREATE)
# Isso vai criar um arquivo 'marketing_analytics.db' na sua pasta
conn = sqlite3.connect('marketing_analytics.db')
cursor = conn.cursor()

print("1. Banco de dados SQL criado/conectado com sucesso.")

# 2. CARGA DE DADOS (ETL: CSV -> SQL)
# Lendo o arquivo CSV que você acabou de limpar
df = pd.read_csv('marketing_data_clean.csv')

# Salvando dentro do banco como uma tabela chamada 'campaigns'
# if_exists='replace' garante que se você rodar de novo, ele atualiza a tabela
df.to_sql('campaigns', conn, if_exists='replace', index=False)

print("2. Dados do CSV carregados para a tabela 'campaigns'.")
print("-" * 40)

# 3. TESTE RÁPIDO DE CONSULTA (QUERY TEST)
# Vamos rodar um SQL simples só para garantir que funcionou
query_teste = """
SELECT Platform, COUNT(*) as Qtd_Campanhas, AVG(ROAS) as Media_ROAS
FROM campaigns
GROUP BY Platform
"""

print("3. Testando query SQL via Python:")
resultado = pd.read_sql(query_teste, conn)
print(resultado)

# Fechando a conexão para liberar o arquivo para o DBeaver
conn.close()
print("-" * 40)
print("SUCESSO! O arquivo 'marketing_analytics.db' está pronto para o DBeaver.")