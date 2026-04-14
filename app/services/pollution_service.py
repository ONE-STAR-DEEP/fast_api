import pandas as pd
from sklearn.ensemble import RandomForestRegressor

model = None

def load_model():
    global model

    df = pd.read_csv("data/pollution.csv")
    
    # ✅ normalize
    df.columns = df.columns.str.strip().str.lower()

    X = df[
        ['co aqi value', 'ozone aqi value', 'no2 aqi value', 'aqi value']
    ]
    y = df['pm2.5 aqi value']

    model = RandomForestRegressor()
    model.fit(X, y)


def predict_pollution(data):
    return model.predict([[
        data.co,
        data.ozone,
        data.no2,
        data.aqi
    ]])[0]


def get_city_data(city: str):
    df = pd.read_csv("data/pollution.csv")
    df.columns = df.columns.str.strip().str.lower()

    result = df[df['city'].str.lower() == city.lower()]

    return result.to_dict(orient="records")