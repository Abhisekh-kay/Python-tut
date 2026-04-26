#append
#insert
#extends
#concat

a= [1,2,3]
a.append(4)
a.append(5)
print(a)

item =[]
item.append("apple")
item.append("banana")
print(item)

#insert

a= ["apple","banana","orange", "grape"]
a.insert(0, "kiwi")
print(a)

a.insert(100, "melon")
print(a)

#extend
a= [1,2,3]
b= [4,5,6]  
a.extend(b)
print(a)

#concat
a= [1,2,3]
b= [4,5,6] 
c= a + b
print(c)


#del
#pop
#remove
#clear

#del
a= [1,2,3,4,5,6,7]
del a[0]
print(a)   
del a[1:3]
print(a)

#pop
a= [1,2,3,4,5]
a.pop(0)
print(a)
a.pop()
print(a)

#remove
a= [1,2,3,4,5]
a.remove(3)
print(a)
# a.remove(10) #ValueError: list.remove(x): x not found

#clear
a= [1,2,3,4,5]
a.clear()
print(a)