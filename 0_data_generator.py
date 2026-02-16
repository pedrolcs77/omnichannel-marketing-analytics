import pandas as pd
import numpy as np
import random
from datetime import datetime, timedelta

# O que esse script faz:
# Cria dados simulados de marketing para Google, Facebook, Instagram e TikTok
# garantindo que tenhamos métricas para calcular ROI, CPC e CTR depois.

def generate_marketing_data(num_rows=500):
    platforms = ['Google Ads', 'Facebook Ads', 'TikTok Ads', 'Instagram Ads']
    
    data = []
    start_date = datetime(2023, 10, 1) # Inicio do Q4 (4º Trimestre)
    
    print("Gerando dados simulados... (Generating simulated data...)")

    for _ in range(num_rows):
        date = start_date + timedelta(days=random.randint(0, 90))
        platform = random.choice(platforms)
        
        # Lógica para criar dados realistas baseados na plataforma
        if platform == 'Google Ads':
            ad_spend = round(random.uniform(500, 2000), 2)
            impressions = int(ad_spend * random.uniform(20, 40))
            clicks = int(impressions * random.uniform(0.02, 0.05)) # CTR 2-5%
            conversions = int(clicks * random.uniform(0.05, 0.15)) # Conv 5-15%
            revenue = round(conversions * random.uniform(50, 150), 2) # Ticket Médio
        
        elif platform == 'TikTok Ads':
            ad_spend = round(random.uniform(200, 1000), 2)
            impressions = int(ad_spend * random.uniform(100, 200)) # Muito alcance
            clicks = int(impressions * random.uniform(0.005, 0.015)) # CTR baixo
            conversions = int(clicks * random.uniform(0.02, 0.08)) 
            revenue = round(conversions * random.uniform(20, 60), 2) # Ticket Baixo
            
        else: # Meta (Facebook/Instagram)
            ad_spend = round(random.uniform(300, 1500), 2)
            impressions = int(ad_spend * random.uniform(30, 60))
            clicks = int(impressions * random.uniform(0.01, 0.03))
            conversions = int(clicks * random.uniform(0.03, 0.10))
            revenue = round(conversions * random.uniform(40, 100), 2)

        # Adiciona ruído/erro proposital para limparmos depois (Data Cleaning)
        # Vamos deixar 5% dos nomes das campanhas "sujos"
        campaign_name = f"Q4_Promo_{platform.split()[0]}_{random.randint(1,5)}"
        if random.random() < 0.05:
            campaign_name = campaign_name.lower() # Erro de padronização

        data.append([date, campaign_name, platform, ad_spend, impressions, clicks, conversions, revenue])

    columns = ['Date', 'Campaign_Name', 'Platform', 'Ad_Spend', 'Impressions', 'Clicks', 'Conversions', 'Revenue']
    df = pd.DataFrame(data, columns=columns)
    
    # Salvar o arquivo "bruto" (Raw Data)
    df.to_csv('marketing_data_raw.csv', index=False)
    print("Sucesso! Arquivo 'marketing_data_raw.csv' criado na pasta.")

if __name__ == "__main__":
    generate_marketing_data()