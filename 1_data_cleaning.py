import pandas as pd
import numpy as np

# CARREGAMENTO (LOAD)
# Estamos lendo o arquivo csv que acabamos de gerar
df = pd.read_csv('marketing_data_raw.csv')

print("Dados carregados. Iniciando limpeza...")

# 1. LIMPEZA (CLEANING)
# Padronizar nomes das colunas: tudo minúsculo e sem espaços
# Ex: "Ad Spend" vira "ad_spend"
df.columns = df.columns.str.strip().str.lower().str.replace(' ', '_')

# Padronizar nomes das campanhas (havia erro proposital de maiúsculas/minúsculas)
df['campaign_name'] = df['campaign_name'].str.title()

# 2. ENGENHARIA DE ATRIBUTOS (FEATURE ENGINEERING)
# Aqui criamos as métricas de negócio que não vieram na base original.

# CTR (Click-Through Rate): Taxa de cliques (Interesse do público)
df['ctr_percentage'] = (df['clicks'] / df['impressions']) * 100

# CPC (Cost Per Click): Custo por Clique (Eficiência do gasto)
df['cpc'] = df['ad_spend'] / df['clicks']

# CAC (Customer Acquisition Cost): Custo de Aquisição de Cliente (Quanto custou vender)
# Se conversões for 0, o custo é o gasto total da campanha.
df['cac'] = np.where(df['conversions'] > 0, df['ad_spend'] / df['conversions'], df['ad_spend'])

# ROAS (Return on Ad Spend): Retorno sobre o Gasto (A métrica mais importante de ROI)
# ROAS = Receita / Gasto. Se ROAS for 5, voltou 5 reais para cada 1 gasto.
df['roas'] = df['revenue'] / df['ad_spend']

# Tratamento de erros matemáticos (divisão por zero)
df.fillna(0, inplace=True)
df.replace([np.inf, -np.inf], 0, inplace=True)

# 3. LÓGICA DE NEGÓCIO (BUSINESS LOGIC) - "O Diferencial Canadense"
# Criamos uma coluna de recomendação automática baseada no ROAS.

def classify_campaign(roas):
    if roas >= 4.0:
        return 'Scale (Aumentar Investimento)'  # Alta performance
    elif 2.0 <= roas < 4.0:
        return 'Optimize (Otimizar)'            # Performance média
    elif 1.0 <= roas < 2.0:
        return 'Monitor (Monitorar)'            # Lucro baixo
    else:
        return 'Stop (Parar Campanha)'          # Prejuízo

# Aplicamos a função linha a linha
df['action_recommendation'] = df['roas'].apply(classify_campaign)

# 4. EXPORTAÇÃO (EXPORT)
# Salvamos o arquivo limpo e enriquecido
df.to_csv('marketing_data_clean.csv', index=False)

print("-" * 30)
print("Sucesso! Arquivo 'marketing_data_clean.csv' gerado.")
print("Amostra das recomendações geradas:")
print(df[['platform', 'roas', 'action_recommendation']].head())