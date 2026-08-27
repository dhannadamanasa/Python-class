# Airthmetic operators
 # +, -,*,/,//,%,**
 
 
print(5+2)
print(5-2)
print(5*2)
print(5/2)
print(5//2)
print(5%2)
print(5**2)

# comparison operators
# <> <= >= == !=

print(5>2)
print(3<2)
print("a">"b")
print("a"+"b")

print(7>2)
print("a">"b")
print("Manasa">"manasa")
print("Mamatha">"Mammu")

# logical operators
# and or not

x = 6
y = 5
print(x<7 and y>6)
print(y>8 or x<5)
print(y>9 and z>4)
print(x>3 or y<6)
print(x<7 and y>6)
print(not x>4)
print(not x)
z = 9
print(not z)


# assingment operators
# = += -= /= //= **= %=
x = 5
x+=3 # x= x+3
print(x)
x*=2
x/=4  # x*= x/4
print(x)
n=36
n%4 # n=n%4
print(n)

s = "aa"
s*=2 #s=s*2
print(s)


s+= "h"
s+= "e"
s+= "l"
s+= "l"
s+= "o"
print(s)

# walrus operators
x = 5
print(x>3)
print(x:=5>3)
print(x:=5>10)
