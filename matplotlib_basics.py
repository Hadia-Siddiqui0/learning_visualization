import matplotlib.pyplot as plt
import numpy as np

# x=[1,2,3,4,5,66,7]
# y=[3,4,5,6,7,9,4]

# plt.plot(x,y,marker="o",)
# plt.title("line chart")
# plt.show()

months = ["Jan","Feb","Mar","Apr"]
revenue = [2000,3000,2500,4000]

x = np.array([12, 45, 7, 32, 89, 54, 23, 67, 14, 91])
y = np.array([99, 31, 72, 56, 19, 88, 43, 61, 35, 77])

plt.scatter(x,y)
plt.title("sales graph")
plt.xlabel("months")
plt.ylabel("revenue")
plt.grid(visible=True)
plt.figure(figsize=(10, 6))
plt.show()
