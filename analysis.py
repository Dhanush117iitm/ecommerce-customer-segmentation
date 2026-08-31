import pandas as pd
from sklearn.preprocessing import StandardScaler
from sklearn.cluster import KMeans
from sklearn.decomposition import PCA
from sklearn.model_selection import train_test_split
from sklearn.metrics import roc_auc_score
from sklearn.ensemble import GradientBoostingClassifier

tx = pd.read_csv("data/transactions.csv")
cust = pd.read_csv("data/customer_features.csv")

# 1) RFM-style segmentation
features = ["recency","frequency","monetary","avg_order_value","avg_discount","categories","app_share"]
X = StandardScaler().fit_transform(cust[features])

kmeans = KMeans(n_clusters=5, random_state=42, n_init=10)
cust["segment"] = kmeans.fit_predict(X) + 1

# 2) PCA for 2D visualization / interpretability
pca = PCA(n_components=2, random_state=42)
pcs = pca.fit_transform(X)
cust["PC1"], cust["PC2"] = pcs[:,0], pcs[:,1]

# 3) Purchase-propensity model
X_model = cust[features]
y = cust["purchase_next_30d"]
X_train, X_test, y_train, y_test = train_test_split(
    X_model, y, test_size=.20, random_state=42, stratify=y
)
model = GradientBoostingClassifier(random_state=42)
model.fit(X_train, y_train)
auc = roc_auc_score(y_test, model.predict_proba(X_test)[:,1])

# 4) Segment summary
summary = cust.groupby("segment").agg(
    customers=("customer_id","count"),
    revenue=("monetary","sum"),
    avg_order_value=("avg_order_value","mean"),
    purchase_propensity=("purchase_next_30d","mean")
).reset_index()

summary["revenue_share"] = summary["revenue"] / summary["revenue"].sum()
summary.to_csv("segment_summary.csv", index=False)

print(f"Transactions: {len(tx):,}")
print(f"Customers: {cust['customer_id'].nunique():,}")
print(f"Segments: {cust['segment'].nunique()}")
print(f"ROC-AUC: {auc:.3f}")
print(summary.sort_values("revenue_share", ascending=False).to_string(index=False))
