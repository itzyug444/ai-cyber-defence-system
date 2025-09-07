# model.py
# Train a simple IsolationForest on synthetic traffic features and save it.
import os
import pickle
import numpy as np
from sklearn.ensemble import IsolationForest

MODEL_DIR = 'models'
MODEL_PATH = os.path.join(MODEL_DIR, 'isolation_forest.pkl')

def make_synthetic_data(n_normal=2000, n_anom=50):
    # Features: [pkt_len, src_port, dst_port, proto_num, ttl]
    rng = np.random.RandomState(42)
    normal = np.column_stack([
        rng.normal(loc=300, scale=100, size=n_normal).clip(40,1500),   # pkt_len
        rng.randint(1024, 65535, size=n_normal),                      # src_port
        rng.choice([80,443,53,22,25,110,123], size=n_normal),         # dst_port common services
        rng.choice([6,17], size=n_normal),                            # proto (TCP=6,UDP=17)
        rng.normal(loc=64, scale=5, size=n_normal).clip(1,255)        # ttl
    ]).astype(float)

    # anomalies: very large packets, unusual ports/proto combos
    anom = np.column_stack([
        rng.normal(loc=1200, scale=100, size=n_anom).clip(40,9000),
        rng.randint(1, 1024, size=n_anom),                            # low src ports
        rng.randint(20000, 60000, size=n_anom),                       # odd dst ports
        rng.choice([1, 2, 89, 132], size=n_anom),                     # uncommon proto numbers
        rng.normal(loc=4, scale=2, size=n_anom).clip(1,255)
    ]).astype(float)

    X = np.vstack([normal, anom])
    return X

def train_and_save():
    os.makedirs(MODEL_DIR, exist_ok=True)
    X = make_synthetic_data()
    clf = IsolationForest(n_estimators=100, contamination=0.02, random_state=42)
    clf.fit(X)
    with open(MODEL_PATH, 'wb') as f:
        pickle.dump(clf, f)
    print('Saved IsolationForest model to', MODEL_PATH)

if __name__ == '__main__':
    train_and_save()
