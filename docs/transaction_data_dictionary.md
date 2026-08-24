# Transaction Data Dictionary

The development fixture follows the source columns used by the Fraud Detection
Handbook transaction dataset. `merchant_id` is FinSight's analytical name for
the source `TERMINAL_ID`; the source does not provide a conventional merchant
profile.

| Column | Type | Description |
| --- | --- | --- |
| `TX_DATETIME` | datetime | Transaction timestamp from the source dataset. |
| `CUSTOMER_ID` | integer | Source customer identifier. |
| `TERMINAL_ID` | integer | Source terminal identifier. |
| `TX_AMOUNT` | decimal | Transaction amount; must be greater than zero. |
| `TX_FRAUD` | integer | Fraud label: `0` legitimate, `1` fraudulent. |

The downloaded source is stored locally as daily `.pkl` files under
`simulated-data-raw/data/`. It also contains `TRANSACTION_ID` and additional
source timing/scenario fields. FinSight generates its own `transaction_id`
because source IDs restart across daily files.

The ingestion output adds `transaction_id`, timestamp-derived fields, and
standardized names for downstream analytics. The included CSV is a small,
deterministic development fixture; the full source dataset remains ignored by
Git.
