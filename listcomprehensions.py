#First 5 factorial numbers
def factorial(num):
    fact=1
    for i in range(1,num+1):
        fact*=i
    return fact
op=[factorial(x) for x in range(1,6)]
print(op)
#Check previous and next numbers of given num is armstrong or not?
n=153
n1=n
n2=n1
count=0
sum=0
while n>0:
    count+=1
    n=n//10
print(count)
while n1>0:
    sum+=(n1%10)**count
    n1=n1//10
print(sum)
if(sum==n2-1):
    print(f"{n2-1} is armstrong")
else:
    print(f"{n2-1} is not armstrong")
if(sum==n2):
    print(f"{n2} is armstrong")
else:
    print(f"{n2} is not armstrong")
if(sum==n2+1):
    print(f"{n2+1} is armstrong")
else:
    print(f"{n2+1} is not armstrong")
