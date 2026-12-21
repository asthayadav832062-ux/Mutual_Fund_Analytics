SELECT
    f.scheme_name,
    f.fund_house,
    a.aum_crore
FROM dim_fund f
JOIN fact_aum a
    ON f.amfi_code = a.amfi_code
ORDER BY a.aum_crore DESC
LIMIT 5;

SELECT
    f.scheme_name,
    AVG(n.nav) AS average_nav
FROM dim_fund f
JOIN fact_nav n
    ON f.amfi_code = n.amfi_code
GROUP BY f.scheme_name
ORDER BY average_nav DESC;

SELECT
    f.scheme_name,
    f.fund_house,
    p.return_1yr_pct
FROM dim_fund f
JOIN fact_performance p
    ON f.amfi_code = p.amfi_code
ORDER BY p.return_1yr_pct DESC
LIMIT 5;

SELECT
    risk_grade,
    COUNT(*) AS total_funds
FROM fact_performance
GROUP BY risk_grade
ORDER BY total_funds DESC;

SELECT
    f.fund_house,
    AVG(p.return_3yr_pct) AS avg_3yr_return
FROM dim_fund f
JOIN fact_performance p
    ON f.amfi_code = p.amfi_code
GROUP BY f.fund_house
ORDER BY avg_3yr_return DESC;


SELECT
    f.scheme_name,
    p.sharpe_ratio
FROM dim_fund f
JOIN fact_performance p
    ON f.amfi_code = p.amfi_code
ORDER BY p.sharpe_ratio DESC
LIMIT 5;

SELECT
    f.fund_house,
    AVG(p.expense_ratio_pct) AS avg_expense_ratio
FROM dim_fund f
JOIN fact_performance p
    ON f.amfi_code = p.amfi_code
GROUP BY f.fund_house
ORDER BY avg_expense_ratio ASC;


SELECT
    f.scheme_name,
    f.fund_house,
    p.return_5yr_pct
FROM dim_fund f
JOIN fact_performance p
    ON f.amfi_code = p.amfi_code
ORDER BY p.return_5yr_pct DESC
LIMIT 5;

SELECT
    d.year,
    d.month,
    AVG(n.nav) AS average_monthly_nav
FROM fact_nav n
JOIN dim_date d
    ON n.date_id = d.date_id
GROUP BY d.year, d.month
ORDER BY d.year, d.month;


SELECT
    transaction_type,
    SUM(amount_inr) AS total_amount
FROM fact_transactions
GROUP BY transaction_type
ORDER BY total_amount DESC;