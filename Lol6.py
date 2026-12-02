n = int(input("enter your number:  "))
k = len(str(n))
temp = n
total_sum = 0
while temp>0:
    digit = temp %10
    total_sum = total_sum + ((digit)**k)
    temp=temp//10
if( (total_sum == n) ):
    print("armstrong number")
else:
    print("not armstring nlumber")
    
    
