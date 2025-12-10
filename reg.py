import re

text = "steam up : a computer science portal for steam up"
match = re.search(r"portal",text)

print(match)
print("matched text : ",match.group())
print("start index : ",match.start())
print("end index : ",match.end())

pattern = r"portal"
match = re.search(pattern , "steam up : a computer science portal for steam up")

print(match)
if match :
    print("matched text :",match.group())

s = "iqra.university"
m = re.search(r".",s)
print(m)

m = re.search(r"\.",s)  
print(m)


string = "the quick brown fox jumps over the lazy dog"
pattern = "[a-m]"
result = re.findall(pattern,string)

print(result)

regex = r"^the"
string = ["the quick brown fox", "the lazy dog","a quick brown fox"]
for string in string:
    if re.match(regex,string):
        print(f"matched : {string}")
    else:
        print(f"not matched : {string}")

string = "hello world!"
pattern = r"world!$"
match = re.search(pattern , string)

if match :
    print("match found")
else :
    print("match not found")