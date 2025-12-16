my_dict = {}
print("Empty dictionary:")
print(my_dict)

my_dict[1] = "python"
my_dict[2] = "language"
my_dict[3] = 1

print("\nDictionary after adding 3 elements:")
print(my_dict)

my_dict["value_set"] = (2, 3, 4)
print("\nDictionary after adding a tuple as a value:")
print(my_dict)

my_dict[2] = "welcome"
print("\nUpdated value for key 2:")
print(my_dict)

my_dict[5] = {"nested": {"1": "life", "2": "system"}}
print("\nAdded a nested dictionary under key 5:")
print(my_dict)

dict0 = {"dict1": {1:"python"}, "dict2": {"name":"qasim","id_number":"12345"},"dict3": {"subject_name":"mathamatics"}}
print(dict0["dict1"])
print(dict0["dict1"][1])
print(dict0["dict2"]["name"])
print(dict0["dict2"]["id_number"])
print(dict0["dict3"]["subject_name"])

main_dict = {"a" : 1, "b" : 2, "c" : 3}
dict_deep = dict(main_dict)     
dict_shallow = main_dict        
dict_shallow["a"] = 10          

print("\nMain Dictionary:", main_dict)
print("Shallow Copy:", main_dict)
print("Deep Copy:", main_dict)

text_dict = {
    "name": "ali",
    "id": "12345",
    "subject": "mathamatics"
}
text_dict.clear()
print("\nDictionary after clearing all elements:")
print(text_dict)
dict1 = {10:"a",20:[1,2,3],30:"c"}
print("given dictionary:",dict1)
dict2 = dict1.copy()
print("new copy:",dict2)
dict2[10] = 10
dict2[20][0] = "45"
print("after updating new copy:",dict2)