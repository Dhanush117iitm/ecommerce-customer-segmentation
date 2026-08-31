# E-Commerce Customer Segmentation

A reproducible portfolio project demonstrating **SQL + Python** analysis of a
synthetic e-commerce transaction dataset.

## Project scope

- 500K+ transaction records
- 50K customer IDs
- 15+ behavioural/transactional fields across the workflow
- RFM-style customer segmentation
- PCA for behavioural visualization
- K-Means clustering into 5 customer segments
- Purchase-propensity modelling with ROC-AUC evaluation

## Files

- `data/transactions.csv` - synthetic transaction-level dataset
- `data/customer_features.csv` - customer-level analytical features
- `customer_features.sql` - SQL feature-engineering query
- `analysis.py` - segmentation, PCA and propensity-model workflow
- `segment_summary.csv` - generated segment-level output after running the script

## Run

```bash
pip install pandas numpy scikit-learn
python analysis.py
```

## Important note

The dataset is **synthetically generated for portfolio demonstration** and is
not company/customer data. The project is intended to demonstrate a
reproducible analytical workflow rather than claim access to proprietary data.
