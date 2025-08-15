# # nums=list(map(int,input().split()))
# # # k=int(input())
# # # for i in range(k):
# # #     nums.append(nums[0])
# # #     nums.pop(0)
# # # print(nums)
# # # max1=max(nums)
# # # print(max1)
# # # nums.remove(max1)
# # # max2=max(nums)
# # # print(max2)
# # # count=0
# # # m=[]
# # # for i in range(0,len(nums)):
# # #     for j in range(1,len(nums)):
# # #         if nums[i]==nums[j]:#1==1
# # #             count+=1 #1234
# # #             print(nums[i],nums[j],count)
# # # if count>len(nums)//2 and i not in m:
# # #     m.append(nums[i])
# # # max1=max(m)
# # # print(max1)
# # class netfix:
# #     name='netlix'
# #     language='english'
# #     watchlist={}
# #     def _init__ (self,title,genre,year):
# #         
# #         self.title=title
# #         self.genre=genre
# #         self.year=year
# # n=netflix('pushpa 2','adventur',2024)
# # print(n.title)
# class sru:
#     a=10
#     @classmethod
#     def display(cls):
#         print(cls.a,"before modifying")
#     @classmethod
#     def modify(cls,num):
#         cls.a=num
#         print(cls.a,"after modifying")
# s=sru()
# s.display()
# s.modify(100)
#///single level inheritence///
class whatsapp:
    def text(self):
        print("text")
    def audiocall(self):
        print("audiocall")
class whatsapp4(whatsapp):
    def save(self):
        print("save")
class whatsapp2(whatsapp4):
    def upload(self):
        print("uploading")
class whatsapp3(whatsapp4):
    def document(self):
        print("document")#hybrid inheritence(combination of 2 or more inheritence)
# class whatsapp1(whatsapp,whatsapp4):
#     def sending(self):
#         print("sending")#multiple inheritence
# class whatsapp2(whatsapp1):
#     def upload(self):
#         print("uploading")#multi level
# class whatsapp3(whatsapp):
#     def document(self):
#         print("document")#herarical inheritence

w4=whatsapp4()
w3=whatsapp3()
w3.text()
w3.save()

        