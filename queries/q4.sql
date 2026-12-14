-- Q4: top owner per quota della supply aggregata, pesata in USD, con etichette
-- Fonte: rwa_multichain.balances_enriched (ultimo giorno, blockchain = 'solana'; colonne verificate:
--        address, token_address, balance, balance_usd, address_label, address_category,
--        address_subcategory, address_label_source, is_circulating)
-- ANTx escluso dai totali (supply anomala da 15M, vedi NOTES.md). Gli owner etichettati da Dune
-- vanno comunque ricontrollati a mano su Solscan.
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
, snap AS (
  SELECT *
  FROM rwa_multichain.balances_enriched
  WHERE blockchain = 'solana'
    AND token_address IN (SELECT mint FROM mints WHERE symbol <> 'ANTx')
    AND day = (SELECT MAX(day) FROM rwa_multichain.balances_enriched WHERE blockchain = 'solana')
    AND balance > 0
),
tot AS (SELECT SUM(balance_usd) AS total_usd FROM snap),
by_owner AS (
  SELECT
    address,
    MAX(address_label)        AS dune_label,
    MAX(address_category)     AS dune_category,
    MAX(address_subcategory)  AS dune_subcategory,
    MAX(address_label_source) AS dune_label_source,
    BOOL_AND(is_circulating)  AS is_circulating,
    COUNT(DISTINCT token_address) AS n_tokens_held,
    SUM(balance_usd)          AS usd_held
  FROM snap
  GROUP BY 1
)
SELECT
  b.*,
  b.usd_held / t.total_usd AS share_of_supply_usd,
  t.total_usd              AS total_supply_usd_ex_antx,
  (SELECT MAX(day) FROM snap) AS snapshot_day
FROM by_owner b CROSS JOIN tot t
ORDER BY b.usd_held DESC
LIMIT 25
