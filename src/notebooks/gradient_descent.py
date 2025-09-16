import numpy as np
import pandas as pd

def gradient_descent(x, y, lr=0.01, epochs=3000):
    m, b = 0.0, 0.0

    # Scaling x and y
    x_min, x_max = x.min(), x.max()
    y_min, y_max = y.min(), y.max()

    x_scaled = (x - x_min) / (x_max - x_min)
    y_scaled = (y - y_min) / (y_max - y_min)

    for epoch in range(epochs):
        y_pred = m * x_scaled + b
        error = y_scaled - y_pred
        cost = np.mean(error ** 2)

        dm = -2 * float(np.mean(error * x_scaled))
        db = -2 * float(np.mean(error))

        m -= dm * lr
        b -= db * lr

        if epoch % 100 == 0:
            print(f"Epoch: {epoch}, Cost: {cost:.6f}, m: {m:.4f}, b: {b:.4f}")

    # Convert back to an original scale
    m_original = m * (y_max - y_min) / (x_max - x_min)
    b_original = b * (y_max - y_min) + y_min

    print(f"\nFinal model: price = {m_original:.4f} * area + {b_original:.4f}")
    return m_original, b_original

df = pd.read_csv(r'../data/housing_data.csv')
area = df["area_sqr_ft"].to_numpy()
price = df["price_lakhs"].to_numpy()

gradient_descent(area, price)