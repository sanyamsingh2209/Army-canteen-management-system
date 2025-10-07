# ml_module/stock_predictor.py

import pandas as pd
import numpy as np
from sklearn.linear_model import LinearRegression
import os

class StockPredictor:
    def __init__(self):
        self.model = LinearRegression()

    def train(self, sales_data):
        """
        Train model with sales history.
        sales_data: list or DataFrame of daily/weekly sales counts
        Example:
            sales_data = [20, 25, 30, 28, 35, 40]
        """
        if isinstance(sales_data, list):
            sales_data = pd.DataFrame({"sales": sales_data})

        X = np.array(range(len(sales_data))).reshape(-1, 1)
        y = sales_data["sales"].values
        self.model.fit(X, y)

    def predict_future(self, days=7):
        """
        Predict sales for the next 'days' days.
        Returns: list of predicted values
        """
        start = len(self.model.coef_)  # model trained up to N days
        X_future = np.array(range(start, start + days)).reshape(-1, 1)
        predictions = self.model.predict(X_future)
        return predictions.tolist()

if __name__ == "__main__":
    # Example usage
    sales_history = [20, 25, 30, 28, 35, 40, 45, 50]
    predictor = StockPredictor()
    predictor.train(sales_history)
    future_sales = predictor.predict_future(7)
    print("Predicted sales for next 7 days:", future_sales)
