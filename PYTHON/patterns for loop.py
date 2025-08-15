n=int(input())
for i in range(0,n):
    for j in range(0,n):
        print(i+j  ,end="")
    print("\n")
    
for i in range(0,n):
    for j in range(0,n-i):
        print(i+j  ,end="")
    print("\n")
for i in range(n,0,-1):
    for j in range(0,i):
        print(i+j  ,end="")
    print("\n")
    
for i in range(n,0,-1):
    for j in range(0,i):
        print(i+j  ,end="")
    print("\n")
    
for i in range(0,n-i):
    for j in range(0,i):
        print(i+j  ,end="")
    print("\n")
    
for i in range(0,n):
    for j in range(0,i):
        print(i+j  ,end="")
    print("\n")
    
for i in range(0,n):
    for j in range(i,0,-1):
        print(i+j  ,end="")
    print("\n")

for i in range(0,n):
    for j in range(0,i):
        print(i+j  ,end="")
    print("\n")
    
for i in range(0,n):
    print(n*"*")
    
for i in range(0,n):
    print(i*"*")
    
    
    
for i in range(0,n+1):
    for j in range(0,i):
        print("*",end="")
    print("\n")
print("\n")
    
    
for i in range(0,n):#(n,0,-1)
    for j in range(0,n-i):
        print("*",end="")
    print("\n")