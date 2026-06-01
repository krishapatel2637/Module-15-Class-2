import pandas as pd
mydataset = {
    "cars": ["bmw", "audi", "volvo"],
    "passengers" : [2, 3, 4]
}
data = pd.DataFrame(mydataset)
print(data)