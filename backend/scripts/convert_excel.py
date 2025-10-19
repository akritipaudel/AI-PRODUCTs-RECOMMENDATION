import pandas as pd
df = pd.read_excel('../data/intern_data_ikarus.xlsx')
df.to_csv('../data/products.csv', index=False)
print(" Converted Excel to data/products.csv with", len(df), "rows")
