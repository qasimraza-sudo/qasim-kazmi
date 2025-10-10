list1 = [1,2,3,4,5]
print(tuple(list1))

a = (1,"hello",3.14)
x,y,z = a
print(x)
print(y)
print(z)


tuple1 = (1,2,3)
tuple2 = (4,5,6)
tuple3 = tuple1 + tuple2
tuple4 = (7,8,9)
print(tuple3)

del tuple4
print(tuple4)
