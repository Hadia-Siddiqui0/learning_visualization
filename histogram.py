import matplotlib.pyplot as plt
import seaborn as sns
import numpy as np
import pandas as pd

# # Generate random data for the histogram
# data = np.random.randn(1000)

# # wthout seaborn
# # plt.hist(data,bins =5,  color="purple" ,edgecolor="black" )

# # plt.show()

# # Creating a customized histogram with a density plot
# # sns.histplot(data, bins=30, kde=False, color='lightgreen', edgecolor='red')

# # # Adding labels and title
# # plt.xlabel('Values')
# # plt.ylabel('Density')
# # plt.title('Customized Histogram with Density Plot')

# # # Display the plot
# # plt.show()

# marks = [50,60,70,80,90,90,75,65,55]

# plt.hist(marks,bins=3,color="pink",edgecolor="purple")
# plt.show()

df=pd.read_csv("sales.csv")
print(df.columns)

product=df["Item Type"]
revenue=df["Total Revenue"]
sns.pairplot(revenue,hue=product)
plt.xlabel("revenue")
plt.title("revenue histogram")
plt.grid(visible=True, linestyle="-")
sns.set_style("whitegrid")
plt.show()