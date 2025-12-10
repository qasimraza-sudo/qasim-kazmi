lst = [1, 2, 3]
print("original :", lst)
lst.append(4)
lst.insert(1 , 6)
lst.remove(2)
lst.reverse()
print("modified :", lst)
print("length :",len(lst) )
print(lst[::-1])


data = (101, "ali",3.9)
roll,name,gpa = data
print("roll :", roll)
print("name : ", name)
print("gpa : ", gpa)

data = [101, ("ali",3.9)]
roll,name_gpa = data
name, gpa = name_gpa
print("roll :", roll)
print("name : ", name)
print("gpa : ", gpa)

data = (101, ("ali", 3.9))
first, second, *rest = input("Enter values separated by comma: ").split(",")
print(data)
print("first:", first)
print("second:", second)
print("Extra values:", rest)
print(type(data))

tuple1 = (1, 2, 3)
tuple2 = ("a", "b", "c")
tupl3 = tuple1 + tuple2
print("Concatenated tuple:", tupl3)
repeated = tupl3 * 3
print("Repeated tuple:", repeated)
print(type(tupl3))
my_list = [1, 2, 3]
my_tuple = (4, 5, 6)
result = my_list + my_tuple 
print(result)



