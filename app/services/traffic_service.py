import pandas as pd
from sklearn.ensemble import RandomForestClassifier

model = None

def load_traffic_model():
    global model

    df = pd.read_csv("data/traffic.csv")

    # ✅ normalize
    df.columns = df.columns.str.strip().str.lower()

    def classify(val):
        if val < 15: return 0
        elif val < 30: return 1
        else: return 2

    # ✅ use lowercase
    df['traffic_class'] = df['averagetci'].apply(classify)

    X = df[['rank', 'maxtci']]
    y = df['traffic_class']

    model = RandomForestClassifier(n_estimators=50)
    model.fit(X, y)


def predict_traffic(rank: float, max_tci: float):
    pred = model.predict([[rank, max_tci]])[0]

    mapping = {
        0: "Low",
        1: "Medium",
        2: "High"
    }

    return mapping[pred]

def get_traffic_city(city: str):
    df = pd.read_csv("data/traffic.csv")
    
    df.columns = df.columns.str.strip().str.lower()

    result = df[df['city'].str.lower() == city.lower()]

    return result.to_dict(orient="records")