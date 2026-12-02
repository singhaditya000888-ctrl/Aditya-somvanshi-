print("========NUMBER REPORT=======")
n = int(input("enter your number : "))
i=1
j= n
is_prime = 0
factorial = 1
evensum = 0
oddsum = 0
total= 0
print("counting:")
while i <= n :
    print(i) 
    if((n%i)!=0):
        is_prime = is_prime+1
    i=i+1
print("Reverse counting:")
while j >= 1:
    print(j)
    j=j-1

print("Number type:")
if((n%2)==0):
    print(n, "is even")
else:
    print(n , "is odd")
print("prime:")
if(is_prime == n-2):
    print("prime")
else:
    print("not prime")
print("Factorial:")
i=1

while i <= n:
        factorial = factorial*i
        total = total + i
        i=i+1
print(factorial)
print("Total sum :")
print(total) 
j = 0 
while j <= n :
    evensum = evensum+j
    j=j+2
    i=i+2
print("Even sum:")
print(evensum) 

j=1
while j<= n :
    oddsum = oddsum+j
    j=j+2    
print("Odd sum:")
print(oddsum)

print("Difference (even-odd):")
print(evensum-oddsum)

if((n%2)==0):
    print("Largest even number <=n:") 
    print(n)
    print("Largest odd number <=n:")
    print(n-1)
else:
    print("Largest even number <=n:")
    print(n-1)
    print("Largest odd number <=n:")
    print(n)
    
print("Squares:")

i=1
while i <= (n):
    print(i*i)
    i=i+1
    
    
print("=========REPORT END=========")
