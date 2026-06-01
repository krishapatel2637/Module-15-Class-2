import pandas as pd
data = pd.read_excel("Book1.xlsx")
print(data.info())
print(data.head(8))
print(data.tail(6))