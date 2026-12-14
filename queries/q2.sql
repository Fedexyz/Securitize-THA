-- Q2: trasferimenti mensili dal 2025-06-30 (solo action = 'transfer': esclusi mint e burn)
-- Fonte: tokens_solana.transfers (partizione: block_date; colonne verificate: action, amount_display,
--        amount_usd, from_owner, to_owner, token_mint_address, tx_id)
-- NB: amount_usd può essere NULL se Dune non ha un prezzo per il mint -> usd_moved sottostimato; vedi priced_share.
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
SELECT
  date_trunc('month', t.block_date)            AS month,
  m.symbol,
  COUNT(*)                                     AS n_transfers,
  COUNT(DISTINCT t.from_owner)                 AS active_senders,
  COUNT(DISTINCT t.to_owner)                   AS active_receivers,
  SUM(t.amount_display)                        AS tokens_moved,
  SUM(t.amount_usd)                            AS usd_moved,
  CAST(COUNT(t.amount_usd) AS double) / COUNT(*) AS priced_share
FROM tokens_solana.transfers t
JOIN mints m ON m.mint = t.token_mint_address
WHERE t.block_date >= DATE '2025-06-30'
  AND t.action = 'transfer'
GROUP BY 1, 2
ORDER BY 1, 2
