-- Q0: verifica ANTx — chi detiene la supply da 15M e se Dune la marca come non circolante
-- Fonte: rwa_multichain.balances_enriched + rwa_multichain.supply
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
  e.day, e.address, e.balance, e.balance_usd,
  e.address_label, e.address_category, e.address_label_source, e.is_circulating
FROM rwa_multichain.balances_enriched e
WHERE e.blockchain = 'solana'
  AND e.token_address = (SELECT mint FROM mints WHERE symbol = 'ANTx')
  AND e.day = (SELECT MAX(day) FROM rwa_multichain.balances_enriched WHERE blockchain = 'solana')
  AND e.balance > 0
ORDER BY e.balance DESC
LIMIT 20
