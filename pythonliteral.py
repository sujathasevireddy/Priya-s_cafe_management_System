# python literals

b=230
t=2345.878
s='Sujatha'
s1="Sunitha"
s2='''Prameela'''
b=True
b1=False
n=None
c=[23,'f',12,45,21,True,False,'c',(23,'d',56.4),{2,3,'f'},{'Name':'sujatha','Age':'20'}]
print(b,t) #Numeric literals
print(s,s1,s2) #String literals
print(b,b1) #Boolean literals
print(n) #Null literals
print(c) #Collection literals

#type conversion

g=1233
print(type(g))
print(type(str(g)))

age="24"
print(type(age))
print(type(int(age)))
print(type(age))

pincode="560037"
pincode=int(pincode)
print(type(pincode))
pincode=float(pincode)
print(type(pincode))

T=234
T=bool(T)
print(type(T))
print(T)