# class node:
#     def __init__(self,data):
#         self.data=data
#         self.next=None
# # n1=node(20)
# # n2=node(21)
# # n3=node(22)
# # n4=node(23)
# # n5=node(24)
# # print(n1.data)
# # print(n2.data)
# # print(n3.data)
# # print(n4.data)
# # print(n5.data)
# taking input from user
# l=[]
# n=int(input())
# for i in range(0,n):
#     l.append(node(int(input())))
# for i in l:
#     print(i.data,end=" ")
class node:
    def __init__(self,data):
        self.data=data
        self.next=None
        self.prev=None
# n1=node(20)
# n2=node(21)
# n3=node(22)
# n4=node(23)
# n5=node(24)
# print(n1.data)
# print(n2.data)
# print(n3.data)
# print(n4.data)
# print(n5.data)
l=[]
n=int(input())
for i in range(0,n):
    l.append(node(int(input())))
for i in l:
    print(i.data,end=" ")
    
for i in range(n-1,-1,-1):
    print(l[i].data,end=" ")
for i in range(0,n-2):
    for j in range(1,n-1):
        if l[i].data==l[j].data:
            l.pop(j)
    print(l[i].data,end=" ")
mid=0+n//2
i=mid
print(l[i].data)

# new=node('sr university')
# res=new.insert(n1,new,3)
# print(res)