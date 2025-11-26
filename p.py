import pandas as pd

data = [45,42,38,50,47,35,60,55,48,52]
series = pd.Series(data,index=['a','b','c','d','e','f','g','h','i','j'])
print(series["a"])
print(series)

grade = {"chemistry" : 85, "math" : 90}
series2 = pd.Series(grade)
print(series2)



