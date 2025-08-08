import pandas as pd
from sklearn.linear_model import LinearRegression
import numpy as np

def predict_future_usage(history_data):
    df = pd.DataFrame(history_data, columns=["day", "usage"])
    X = np.array(df.index).reshape(-1, 1)
    y = df["usage"].values
    model = LinearRegression()
    model.fit(X, y)

    future_days = np.array(range(len(df), len(df) + 30)).reshape(-1, 1)  # Next month
    predictions = model.predict(future_days)
    return predictions
