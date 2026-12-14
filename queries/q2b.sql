-- Q2b: turnover a 30 giorni = token mossi negli ultimi 30 giorni / supply attuale
-- Fonti: tokens_solana.transfers (action = 'transfer') + solana_utils.latest_balances (supply = somma saldi > 0)
WITH mints (symbol, mint) AS (
  VALUES
    ('ADSx', 'XsbDDj6DhcEGQNT8gVbMcXRJ6NiHUrNjpuzMMt67GbF'),
    ('NVDAx', 'Xsc9qvGR1efVDFGLrVsmkzv3qi45LTBjeUKSPmx9qEh'),
    ('SPYx', 'XsoCS1TfEyfFhfvj8EtZ528L3CaKBDBRqRapnBbDF2W'),
    ('SPCXx', 'Xs3oZwbHvqis4NYcf4YKWmEia2eC84wSiVrcYcTqpH8'),
    ('TSLAx', 'XsDoVfqeBukxuZHWhdvWHBhgEHjGNst4MLodqsJHzoB'),
    ('CRCLx', 'XsueG8BtpquVJX9LVLLEGuViXUungE6WmK5YZ3p3bd1'),
    ('QQQx', 'Xs8S1uUs1zvS2p7iwtsG3b6fkhpvmwz4GYU3gWAmWHZ'),
    ('GLDx', 'Xsv9hRk1z5ystj9MhnA7Lq4vjSsLwzL2nxrwmwtD3re'),
    ('GOOGLx', 'XsCPL9dNWBMvFtTmwcCA5v3xWPSMEBCszbQdiLLq6aN'),
    ('METAx', 'Xsa62P5mvPszXL1krVUnU5ar38bBSVcWAB6fmPCo5Zu'),
    ('MSTRx', 'XsP7xzNPvEHS1m6qfanPUGjNmdnmsLKEoNAnHjdxxyZ'),
    ('MCDx', 'XsqE9cRRpzxcGKDXj1BJ7Xmg4GRhZoyY1KpmGSxAWT2'),
    ('MSFTx', 'XspzcW1PRtgf6Wj92HCiZdjzKCyFekVD8P5Ueh3dRMX'),
    ('AMZNx', 'Xs3eBt7uRfJX8QUs4suhyU8p2M6DoUDrJyWBa8LLZsg'),
    ('AAPLx', 'XsbEhLAtcf6HdfpFZ5xEMdqW8nfAvcsP5bdudRLJzJp'),
    ('GMEx', 'Xsf9mBktVB9BSU5kf4nHxPq5hCBJ2j2ui3ecFGxPRGc'),
    ('HOODx', 'XsvNBAYkrDRNhA7wPHQfX3ZUXZyZLdnCQDfHZ56bzpg'),
    ('COINx', 'Xs7ZdzSHLU9ftNJsii5fCeJhoRWSC32SQGzGQtePxNu'),
    ('ANTx', 'XsYzw7XHj8K2WHeoeNQVyevMmzjzXfcJ8tQ4FmdN1DL'),
    ('AVGOx', 'XsgSaSvNSqLTtFuyWPBhK9196Xb9Bbdyjj4fH3cPJGo')
)
, moved AS (
  SELECT t.token_mint_address AS mint, SUM(t.amount_display) AS tokens_moved_30d, COUNT(*) AS n_transfers_30d
  FROM tokens_solana.transfers t
  WHERE t.block_date >= current_date - INTERVAL '30' DAY
    AND t.action = 'transfer'
    AND t.token_mint_address IN (SELECT mint FROM mints)
  GROUP BY 1
),
sup AS (
  SELECT token_mint_address AS mint, SUM(token_balance) AS supply
  FROM solana_utils.latest_balances
  WHERE token_mint_address IN (SELECT mint FROM mints) AND token_balance > 0
  GROUP BY 1
)
SELECT
  m.symbol,
  COALESCE(moved.n_transfers_30d, 0)   AS n_transfers_30d,
  COALESCE(moved.tokens_moved_30d, 0)  AS tokens_moved_30d,
  CAST(sup.supply AS double)           AS supply,
  COALESCE(moved.tokens_moved_30d, 0) / NULLIF(CAST(sup.supply AS double), 0) AS turnover_30d
FROM mints m
LEFT JOIN moved ON moved.mint = m.mint
LEFT JOIN sup   ON sup.mint   = m.mint
ORDER BY turnover_30d DESC NULLS LAST
