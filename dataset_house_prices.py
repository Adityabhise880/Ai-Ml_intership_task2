import pandas as pd
import numpy as np

df = pd.read_csv('house_prices.csv')



# see the first few rows of the datadset
print(df.head())

print(df.isnull().sum())


# drop the collumns name with name alley

df.drop(['Alley'], axis=1,inplace=True)
median_value = df['LotFrontage'].median()
df['LotFrontage'] = df['LotFrontage'].fillna(median_value)


# CHEACKING IF THE MISSING VALUES ARE REALLY GONE

print("\n--final check list--")

print(df.isnull().sum())

# Save your hard work to a new file
df.to_csv('cleaned_house_prices.csv', index=False)
print("File saved successfully!")