import pandas as pd
# country name , capital city , population 

data = {"country":["Pakistan","India","Bangladesh","Srilanka"],
        "capital":["Islamabad","New Delhi","Dhaka","Colombo"],
        "population":[22000000,1300000000,170000000,21000000]}
series = pd.DataFrame(data)
print(series)

series.to_csv("data.csv",index=False)

data2 = {"name":["ali","qasim","hassan","hamza"],
         "age":[25,30,22,35],
        "city":["karachi","lahore","islamabad","peshawar"]}
series2 = pd.DataFrame(data2)
print(series2)

series2.to_csv("data.csv",index=False)
print(series2)

series2.set_index("name",inplace=True)
print(series2)

series2.rename(index={0:"a",1:"b",2:"c",3:"d"},inplace=True)
print(series2)

series2 = pd.DataFrame(data2,index=pd.RangeIndex(5,9,name="index"))
print(series2)  

series2 =pd.DataFrame(data2)
print(series2.iloc[1])
print(series2.index)

address = ["karachi","lahore","islamabad","peshawar"]
series2["address"] = address
series2.loc[len(series2.index)]=["zain",28,"multan","multan"]
print(series2)

