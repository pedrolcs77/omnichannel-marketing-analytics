import pandas as pd

# 1. Lê o arquivo original (que está com ponto)
df = pd.read_csv('marketing_data_clean.csv')

# 2. Salva um NOVO arquivo já no formato Brasil (separador ponto-e-vírgula, decimal vírgula)
# Isso obriga o Excel e o Power BI do Brasil a lerem certo sem configuração extra.
df.to_csv('marketing_data_final_br.csv', sep=';', decimal=',', index=False, encoding='utf-8-sig')

print("✅ Arquivo 'marketing_data_final_br.csv' criado com sucesso!")
print("Agora o Power BI vai ler direto, sem precisar configurar localidade.")