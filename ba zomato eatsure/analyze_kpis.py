import pandas as pd
import matplotlib.pyplot as plt

df = pd.read_csv('data/kpi.csv')

for brand in df['brand'].unique():
    subset = df[df['brand'] == brand]
    plt.plot(subset['month'], subset['orders'], label=brand)

plt.xlabel("Month")
plt.ylabel("Orders")
plt.title("Order Trends: Zomato vs EatSure")
plt.legend()
plt.savefig("visuals/orders.png")
