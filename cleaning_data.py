# 

import numpy as np
import pandas as pd
import matplotlib.pyplot as plt

# Load dataset
data = pd.read_csv("sales.csv")

# Select columns as Series
x = data["Total Profit"]
y = data["Unit Price"]

# -----------------------------
# IQR for x
# -----------------------------
q1x = x.quantile(0.25)
q3x = x.quantile(0.75)

iqrx = q3x - q1x

lower_fence_x = q1x - (1.5 * iqrx)
upper_fence_x = q3x + (1.5 * iqrx)

# -----------------------------
# IQR for y
# -----------------------------
q1y = y.quantile(0.25)
q3y = y.quantile(0.75)

iqry = q3y - q1y

lower_fence_y = q1y - (1.5 * iqry)
upper_fence_y = q3y + (1.5 * iqry)

# -----------------------------
# Keep only NON-outliers
# -----------------------------
clean_data = data[
    (x >= lower_fence_x) &
    (x <= upper_fence_x) &
    (y >= lower_fence_y) &
    (y <= upper_fence_y)
]

print(clean_data)

# -----------------------------
# Scatter plot after cleaning
# -----------------------------
plt.figure(figsize=(8,5))

plt.scatter(
    clean_data["Total Profit"],
    clean_data["Unit Price"]
)

plt.xlabel("Total Profit")
plt.ylabel("Unit Price")
plt.title("Scatter Plot After Removing Outliers")

plt.grid(True)

plt.show()