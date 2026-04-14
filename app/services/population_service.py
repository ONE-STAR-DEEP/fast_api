import pandas as pd
from sklearn.ensemble import RandomForestClassifier

model = None

def load_population_model():
    global model

    df = pd.read_csv("data/population.csv")
    
    # ✅ normalize
    df.columns = df.columns.str.strip().str.lower()

    def classify(val):
        return 1 if val >= 1.01 else 0

    # ✅ use lowercase column names
    df['growth_class'] = df['growth rate'].apply(classify)

    feature_cols = [
        '2020 population',
        '2010 population',
        '2000 population',
        '1990 population',
        '1980 population',
        '1970 population',
        'area (km²)',
        'density (per km²)'
    ]

    X = df[feature_cols]
    y = df['growth_class']

    model = RandomForestClassifier(n_estimators=50)
    model.fit(X, y)


def predict_growth(data):
    pred = model.predict([[
        data.pop2020,
        data.pop2010,
        data.pop2000,
        data.pop1990,
        data.pop1980,
        data.pop1970,
        data.area,
        data.density
    ]])[0]

    return "High Growth" if pred == 1 else "Low Growth"

def get_population_city(city: str):
    df = pd.read_csv("data/population.csv")

    df.columns = (
        df.columns
        .str.strip()
        .str.lower()
        .str.replace("Â", "")
    )

    result = df[df['capital'].str.lower() == city.lower()]

    return result.to_dict(orient="records")