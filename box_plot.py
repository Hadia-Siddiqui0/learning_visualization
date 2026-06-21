import pandas as pd
import numpy as np
import matplotlib.pyplot as plt
import seaborn as sns

df=pd.read_csv("sales.csv")
revenue=df["Total Revenue"]
prod=df["Item Type"]
country=df["Country"]
print(df.columns)

# boplot
# sns.boxplot(data=df,x=prod,y=revenue, hue=country)
# plt.show()

# heatmap
# data=df.corr()
# sns.heatmap(data,annot=True, cmap="coolwarm")
# plt.show()
# print(data)

# pairplot
# data=df[["Total Revenue","Units Sold","Total Profit","Item Type"]]
# sns.pairplot(data,hue="Item Type")
# plt.show()

data=df.corr()
sns.heatmap(data)
plt.show()