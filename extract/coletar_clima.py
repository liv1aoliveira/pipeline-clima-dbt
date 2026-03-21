import requests
import pandas as pd
import duckdb
import os
from dotenv import load_dotenv
from datetime import datetime

load_dotenv()

API_KEY = os.getenv("OPENWEATHER_API_KEY")

# Cidades brasileiras para monitorar
CIDADES = [
    "São Paulo,BR", "Rio de Janeiro,BR", "Brasília,BR",
    "Salvador,BR", "Fortaleza,BR", "Belo Horizonte,BR",
    "Manaus,BR", "Curitiba,BR", "Recife,BR", "Porto Alegre,BR"
]

def coletar_clima():
    registros = []
    
    for cidade in CIDADES:
        url = (
            f"https://api.openweathermap.org/data/2.5/weather"
            f"?q={cidade}&appid={API_KEY}&units=metric&lang=pt_br"
        )
        response = requests.get(url)
        
        if response.status_code != 200:
            print(f"❌ Erro ao coletar {cidade}: {response.status_code}")
            continue
        
        dados = response.json()
        
        registros.append({
            "coletado_em":       datetime.now().strftime("%Y-%m-%d %H:%M:%S"),
            "cidade":            dados["name"],
            "pais":              dados["sys"]["country"],
            "latitude":          dados["coord"]["lat"],
            "longitude":         dados["coord"]["lon"],
            "temperatura":       dados["main"]["temp"],
            "sensacao_termica":  dados["main"]["feels_like"],
            "temp_minima":       dados["main"]["temp_min"],
            "temp_maxima":       dados["main"]["temp_max"],
            "umidade":           dados["main"]["humidity"],
            "pressao":           dados["main"]["pressure"],
            "velocidade_vento":  dados["wind"]["speed"],
            "descricao_tempo":   dados["weather"][0]["description"],
            "categoria_tempo":   dados["weather"][0]["main"],
            "visibilidade":      dados.get("visibility", None),
            "nebulosidade":      dados["clouds"]["all"],
        })
        print(f"✅ Coletado: {dados['name']} | {dados['main']['temp']}°C | {dados['weather'][0]['description']}")
    
    df = pd.DataFrame(registros)
    
    # Salva no DuckDB
    con = duckdb.connect("clima.duckdb")
    con.execute("""
        CREATE TABLE IF NOT EXISTS bronze_clima (
            coletado_em      VARCHAR,
            cidade           VARCHAR,
            pais             VARCHAR,
            latitude         DOUBLE,
            longitude        DOUBLE,
            temperatura      DOUBLE,
            sensacao_termica DOUBLE,
            temp_minima      DOUBLE,
            temp_maxima      DOUBLE,
            umidade          INTEGER,
            pressao          INTEGER,
            velocidade_vento DOUBLE,
            descricao_tempo  VARCHAR,
            categoria_tempo  VARCHAR,
            visibilidade     INTEGER,
            nebulosidade     INTEGER
        )
    """)
    con.execute("INSERT INTO bronze_clima SELECT * FROM df")
    total = con.execute("SELECT COUNT(*) FROM bronze_clima").fetchone()[0]
    con.close()
    
    print(f"\n✅ {len(df)} registros coletados e salvos no DuckDB")
    print(f"📦 Total acumulado na bronze: {total} registros")
    return df

if __name__ == "__main__":
    coletar_clima()