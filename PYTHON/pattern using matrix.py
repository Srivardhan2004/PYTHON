n=int(input())
l=[['*']*n for i in range(n)]
for i in range(n):
    for j in range(n):
        if i==j:
            l[i][j]=1
        elif i<j:
            l[i][j]=7
        else:
            l[i][j]="*"
for i in l:
    print(*i)
for i in range(1,n+1):
    print("*"*(i-1)+str("1")+"7"*(n-i))