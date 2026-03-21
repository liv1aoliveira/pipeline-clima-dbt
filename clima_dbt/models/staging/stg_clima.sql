-- Staging: limpeza e padronização dos dados brutos
SELECT
    CAST(coletado_em AS TIMESTAMP)          AS coletado_em,
    UPPER(cidade)                           AS cidade,
    pais,
    latitude,
    longitude,
    ROUND(temperatura, 1)                   AS temperatura_c,
    ROUND(sensacao_termica, 1)              AS sensacao_termica_c,
    ROUND(temp_minima, 1)                   AS temp_minima_c,
    ROUND(temp_maxima, 1)                   AS temp_maxima_c,
    umidade                                 AS umidade_pct,
    pressao                                 AS pressao_hpa,
    ROUND(velocidade_vento * 3.6, 1)        AS vento_kmh,
    LOWER(descricao_tempo)                  AS descricao_tempo,
    categoria_tempo,
    ROUND(visibilidade / 1000.0, 1)         AS visibilidade_km,
    nebulosidade                            AS nebulosidade_pct,
    DATE_TRUNC('hour', CAST(coletado_em AS TIMESTAMP)) AS hora_coleta,
    CAST(coletado_em AS DATE)               AS data_coleta
FROM main.bronze_clima
WHERE temperatura IS NOT NULL
  AND cidade      IS NOT NULL