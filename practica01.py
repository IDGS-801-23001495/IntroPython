a=3
b=4
x=0
suma = 0
tem=""

while x < b:
     x+=1
     suma = suma + a
     if x==b:
        tem+=str(a)+(" =")
     else:
        tem+=str(a)+("+")
        
print(tem,suma)