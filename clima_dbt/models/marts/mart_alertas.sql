-- Mart: registros com condições extremas
SELECT
    coletado_em,
    cidade,
    temperatura_c,
    sensacao_termica_c,
    umidade_pct,
    vento_kmh,
    descricao_tempo,
    CASE
        WHEN temperatura_c >= 35               THEN 'CALOR EXTREMO'
        WHEN temperatura_c <= 10               THEN 'FRIO INTENSO'
        WHEN vento_kmh >= 50                   THEN 'VENTO FORTE'
        WHEN umidade_pct <= 20                 THEN 'UMIDADE CRÍTICA'
        ELSE                                        'NORMAL'
    END AS alerta
FROM {{ ref('stg_clima') }}
WHERE temperatura_c >= 35
   OR temperatura_c <= 10
   OR vento_kmh     >= 50
   OR umidade_pct   <= 20
ORDER BY coletado_em DESC