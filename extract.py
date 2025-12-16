text2 = " solve : [100 / 4] and return the result "
start = text2.index("[") + 1
end = text2.index("]")

expr = text2[start : end].replace(" ","")
num1, num2 = expr.split("/")
result = int(num1) / int(num2)
print("result : ",result)
pwd = input("ENTER THE PASSWORD : ")

rules = [
    len(pwd) >= 10,
    any(c.isupper() for c in pwd),
    any(c.islower() for c in pwd),
    any(c.isdigit() for c in pwd),
    any(not c.isalnum() for c in pwd),
    pwd[:5].isalpha(),
    pwd[-1] in "!@#$%",
    pwd[4].isdigit()
]

if all(rules):
    print("valid password")
else:
    print("invalid password")

resp = "name == steams ;; age == 27 ;; score == 88 ;; country == pak"

pairs = resp.split(";;")
clean_data = {}

for p in pairs:
    key, val = p.split("==")
    key = key.strip()
    val = val.strip()
  
    if val.isdigit():
        val = int(val)
    
    clean_data[key] = val

print(clean_data)
print(clean_data["age"])
print(clean_data["score"])
