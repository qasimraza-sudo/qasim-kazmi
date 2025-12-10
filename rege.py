# encrypted_id = "USR-2025-11-PAK-98342-XY"

# year = int(encrypted_id[4:8])      
# month = encrypted_id[9:11]         
# region = encrypted_id[12:15]       
# serial = encrypted_id[-8:-3]       
# random_suffix = encrypted_id[-2:]  

# allowed_years = [2020, 2021, 2022, 2023, 2024, 2025]

# if year in allowed_years:
#     print(f"Valid ID: Year {year} is allowed")
# else:
#     print(f"Invalid ID: Year {year} is not in the allowed range")

# print("Year:", year)
# print("Month:", month)
# print("Region:", region)
# print("Serial Number:", serial)
# print("Random Suffix:", random_suffix)
# ===========================================================================================================================

# log = 'IP:192.168.1.22 [STATUS=404] ENDPOINT="/api/v1/users" TIME=0.452s'
# ip = log[log.index("IP:")+1 : log.index(" ")]
# status = log[log.index("=")+1 : log.index("]", log.index("="))]
# endpoint = log.split('ENDPOINT="')[1].split('"')[0]
# time = log.split("TIME=")[1].strip()
# print("IP Address:", ip)
# print("Status Code:", status)
# print("Endpoint:", endpoint)
# print("Time:", time)   

# if int(status) >= 400:
#     print("Alert: Error status code detected!")
# else:
#     print("Status code is OK.")


raw = "  Age : 21 yrs , Height: 5.8 ft , Weight: 65 kg , temprature: 38 c , humidity: 85%"
clean = raw.replace(" ", "").lower()
age = float(clean[clean.index("age:")+4 : clean.index("yrs,")])
height = float(clean[clean.index("height:")+7 : clean.index("ft,")])
weight = float(clean[clean.index("weight:")+7 : clean.index("kg")])
temprature = float(clean[clean.index("temprature:")+12 : clean.index("c")])
humidity = float(clean[clean.index("humidity:")+9 : clean.index("%")])
print("Age:", age)
print("Height:", height)
print("Weight:", weight)
print("Temperature:", temprature)
print("Humidity:", humidity)


# age = float(input("Enter your age in years: "))
# height = float(input("Enter your height in feet: "))
# weight = float(input("Enter your weight in kg: "))
# temperature = float(input("Enter your temperature in Celsius: "))
# humidity = float(input("Enter humidity in %: "))

# print("Age:", age)
# print("Height:", height)
# print("Weight:", weight)
# print("Temperature:", temperature)
# print("Humidity:", humidity)
