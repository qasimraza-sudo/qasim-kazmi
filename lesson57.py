code = "PRD2025-BT77-CAT-XS-S-M-L-XL"

parts = code.split("-")

batch_year = code[3:7]
batch_type = parts[1]
category = parts[2]
sizes = parts[3:]

print(batch_year, batch_type, category, sizes)

data = "BP:120/80 HR:75% Temp:38.9C Sugar-155mg chol = 190mg hdl = 45mg ldl = 110mg"

bp = data[data.index("BP:") + 3 : data.index(" HR:")].strip()
systolic, diastolic = [int(x) for x in bp.replace("HR","").split("/")]
hr_str = data[data.index("HR:") + 3 : data.index("%")]
hr = int(hr_str)
temp_str = data[data.index("Temp:") + 5 : data.index("C")]
temp = float(temp_str)
sugar = int(data[data.index("Sugar-") + 6 : data.index("mg")])
chol = int(data[data.index("chol =") + 6 : data.index("mg", data.index("chol ="))])
hdl = int(data[data.index("hdl =") + 6 : data.index("mg", data.index("hdl ="))])
ldl = int(data[data.index("ldl =") + 6 : data.index("mg", data.index("ldl ="))])

print("Systolic:", systolic)
print("Diastolic:", diastolic)
print("Heart Rate:", hr)
print("Temperature:", temp)
print("Sugar Level:", sugar)
print("Cholesterol:", chol)
print("HDL:", hdl)
print("LDL:", ldl)