a=10.10
b=True
c='198'
d='0b1010'
e='0xA'

x=int(a)
print(x,type(x))

s1=int(b)
s2=int(c)

# Add base in type conversion

s3=int(d,2)
s4=int(e,16)

# shows Error

a=int('imran')
b=int(3+4j)

a=198
b=True
c='199'

x=float(a)
print(x,type(x))

y=float(b)
z=float(c)

a=10
x=bool(a)
print(x,type(x))

b=-10
y=bool(b)
print(y,type(y))

c=False
print(c)

# Empty Parameter shows False

bool()

# Any other Parameter excep False shows the True

a=10
b=10.10
c=True
d=''3+4j'

x=complex(a)
y=complex(b)
z=complex(c)
k=complex(d)
print(x,y,z,k)
print(type(x),type(y),type(z),type(k))


