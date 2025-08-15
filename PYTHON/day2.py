n=int(input())
tax=0
if(n>50000):
    tax=10/100*n
    print(tax)
elif(25000<n<50000):
    tax=5/100*n
    print(tax)
else:
    print("no tax")