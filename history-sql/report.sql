WITH entries AS (
  SELECT CASE WHEN type IN ('BUY', 'SELL') THEN 'trades'
              ELSE 'other' END AS category,
         profit_cents + commission_cents + swap_cents + fee_cents AS net_cents
  FROM deals
)
SELECT category, COUNT(*) AS entries, SUM(net_cents) AS total_cents
FROM entries
GROUP BY category
ORDER BY category DESC;
