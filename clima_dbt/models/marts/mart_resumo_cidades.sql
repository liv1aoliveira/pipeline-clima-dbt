-- Mart: resumo agregado por cidade
SELECT
    cidade,
    pais,
    COUNT(*)                        AS total_coletas,
    ROUND(AVG(temperatura_c), 1)    AS temp_media,
    ROUND(MIN(temp_minima_c), 1)    AS temp_minima,
    ROUND(MAX(temp_maxima_c), 1)    AS temp_maxima,
    ROUND(AVG(umidade_pct), 0)      AS umidade_media,
    ROUND(AVG(vento_kmh), 1)        AS vento_medio_kmh,
    MAX(data_coleta)                AS ultima_coleta
FROM {{ ref('stg_clima') }}
GROUP BY cidade, pais
ORDER BY temp_media DESC