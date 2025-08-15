string=list(input().split())
s=[]
if not string:
        print("")
prefix = ""
for i in range(len(string[0])):
        char = string[0][i] 
        for j in string[1:]:
            if i <= len(j) and j[i]==char:
                prefix += char
for x in prefix:
    if x not in s:
        s.append(x)
print(''.join(s))