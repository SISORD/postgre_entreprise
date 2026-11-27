---1. Afficher les 10 clients ayant effectué le plus de transactions.
SELECT 
    c.customer_id,
    c.name,
    COUNT(t.transaction_id) AS total_transactions
FROM customers c
JOIN accounts a
    ON c.customer_id = a.customer_id
JOIN transactions t
    ON a.account_id = t.account_id
GROUP BY c.customer_id, c.name
ORDER BY total_transactions DESC
LIMIT 10;
---2. Calculer le nombre de transactions par ville.
SELECT
    c.city,
    COUNT(t.transaction_id) AS total_transactions
FROM customers c
JOIN accounts a
    ON c.customer_id = a.customer_id
JOIN transactions t
    ON a.account_id = t.account_id
GROUP BY c.city
ORDER BY total_transactions DESC;
---3. Calculer le montant moyen des transactions par ville.
SELECT
    c.city,
    ROUND(AVG(t.amount), 2) AS average_amount
FROM customers c
JOIN accounts a
    ON c.customer_id = a.customer_id
JOIN transactions t
    ON a.account_id = t.account_id
WHERE t.status = 'SUCCESS'
GROUP BY c.city;
---4. Calculer le chiffre d'affaires mensuel provenant des frais de transaction.
SELECT
    DATE_TRUNC('month', transaction_date) AS month,
    SUM(fee_amount) AS monthly_revenue
FROM transactions
WHERE status = 'SUCCESS'
GROUP BY month
ORDER BY month;
---5. Trouver les clients n'ayant effectué aucune transaction.
SELECT
    c.customer_id,
    c.name
FROM customers c
WHERE NOT EXISTS (
    SELECT 1
    FROM accounts a
    JOIN transactions t
        ON a.account_id = t.account_id
    WHERE a.customer_id = c.customer_id
);
---B. Jointures et agrégations — requêtes 6 à 10
---6. Afficher le montant total des transactions par type de compte.
SELECT
    a.account_type,
    SUM(t.amount) AS total_amount
FROM accounts a
JOIN transactions t
    ON a.account_id = t.account_id
WHERE t.status = 'SUCCESS'
GROUP BY a.account_type;
---7. Trouver les agences qui génèrent le plus de frais.
SELECT
    b.branch_name,
    b.city,
    SUM(t.fee_amount) AS total_fees
FROM branches b
JOIN accounts a
    ON b.branch_id = a.branch_id
JOIN transactions t
    ON a.account_id = t.account_id
WHERE t.status = 'SUCCESS'
GROUP BY b.branch_id, b.branch_name, b.city
ORDER BY total_fees DESC;
---8. Calculer le taux de transactions échouées.
SELECT
    ROUND(
        100.0 * COUNT(*) FILTER (
            WHERE status = 'FAILED'
        ) / COUNT(*),
        2
    ) AS failure_rate
FROM transactions;
---9. Trouver les comptes ayant plus de 100 transactions.
SELECT
    account_id,
    COUNT(*) AS total_transactions
FROM transactions
GROUP BY account_id
HAVING COUNT(*) > 100;
---10. Calculer le solde moyen par type de compte.
SELECT
    account_type,
    ROUND(AVG(balance), 2) AS average_balance
FROM accounts
GROUP BY account_type;
---C. Window Functions — requêtes 11 à 15
---11. Trouver la dernière transaction de chaque client.
WITH ranked_transactions AS (
    SELECT
        c.customer_id,
        c.name,
        t.transaction_id,
        t.transaction_date,
        t.amount,

        ROW_NUMBER() OVER (
            PARTITION BY c.customer_id
            ORDER BY t.transaction_date DESC,
                     t.transaction_id DESC
        ) AS rn

    FROM customers c
    JOIN accounts a
        ON c.customer_id = a.customer_id
    JOIN transactions t
        ON a.account_id = t.account_id
)
SELECT *
FROM ranked_transactions
WHERE rn = 1;
---12. Classer les clients selon leur volume de transactions.