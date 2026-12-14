-- Q1: holder unici e supply per token (snapshot corrente)
-- Fonte: solana_utils.latest_balances (colonne verificate: address, token_balance decimal(38,18),
--        token_mint_address, token_balance_owner, block_time)
-- Verifica incrociata: rwa_multichain.supply (ultimo giorno, blockchain='solana') e data/supply.txt (nodo RPC)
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
, bal AS (
  SELECT
    m.symbol,
    m.mint,
    COUNT(DISTINCT b.token_balance_owner) AS holders_unique_owners,
    COUNT(*)                              AS token_accounts_gt0,
    SUM(b.token_balance)                  AS supply_sum_balances,
    MAX(b.block_time)                     AS last_balance_change
  FROM mints m
  LEFT JOIN solana_utils.latest_balances b
    ON b.token_mint_address = m.mint
   AND b.token_balance > 0
  GROUP BY 1, 2
),
rwa AS (
  SELECT token_address, day, supply, circulating_supply, supply_usd, circulating_supply_usd
  FROM rwa_multichain.supply
  WHERE blockchain = 'solana'
    AND token_address IN (SELECT mint FROM mints)
    AND day = (SELECT MAX(day) FROM rwa_multichain.supply WHERE blockchain = 'solana')
)
SELECT
  bal.*,
  rwa.day                     AS rwa_supply_day,
  rwa.supply                  AS rwa_total_supply,
  rwa.circulating_supply      AS rwa_circulating_supply,
  rwa.supply_usd              AS rwa_total_supply_usd,
  rwa.circulating_supply_usd  AS rwa_circulating_supply_usd
FROM bal
LEFT JOIN rwa ON rwa.token_address = bal.mint
ORDER BY rwa.supply_usd DESC NULLS LAST
