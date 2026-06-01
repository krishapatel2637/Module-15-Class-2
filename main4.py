import pandas as pd
data = {
    "calories" : [400, 600, 200, 1000],
    "duration" : [30, 80, 50, 20]
}
v = pd.DataFrame(data)
print(v)
print(v.loc[1])
data2 = pd.DataFrame(data, index = ['Day1', 'Day2', 'Day3', 'Day4'])
print(data2)