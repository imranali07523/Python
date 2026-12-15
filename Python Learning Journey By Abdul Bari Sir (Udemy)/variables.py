length=15
print(length)

_length=15
print(length)

_=15
print(_)

name,price,qty='soap',80,5
print(name,price,qty)

name=['imran','najil','yashraj','hitesh']
print(name)

#checking if all the varible is referencing to the same object or not 
a=b=c=10 
print(a,b,c)
print(id(a))
print(id(b))
print(id(c))

a,b,c=10,10,10
print(id(a),id(b),id(c))
