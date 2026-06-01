import pandas as pd
calories = {
    "Day1": 490,
    "Day2": 500,
    "Day3": 540,
    "Day4": 600,
    "Day5": 580,
    "Day6": 800,
    "Day7": 740
}
data = pd.Series(calories)
print(data)
