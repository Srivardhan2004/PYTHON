a=list(map(int,input().split()))
sum=0
n=int(input())
b=[]
factors = {}
divisor = 2
while n > 1:
    while n % divisor == 0:
        if divisor in factors:
            factors[divisor] += 1
        else:
            factors[divisor] = 1
        n //= divisor
    divisor += 1
print(factors)
for p,e in factors.items():
    sum+=(e*a[p])
if a in b:
    print(-1)
else:
    print(sum)