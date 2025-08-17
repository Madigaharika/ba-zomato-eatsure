import pandas as pd

df = pd.read_csv("data/survey.csv")

def compute_nps(data, brand):
    ratings = data[data['brand'] == brand]['rating']
    promoters = (ratings >= 9).mean()
    detractors = (ratings <= 6).mean()
    return round((promoters - detractors) * 100, 1)

for brand in df['brand'].unique():
    print(f"{brand} NPS: {compute_nps(df, brand)}")
