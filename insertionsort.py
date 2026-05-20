# arr = [5, 3, 4, 1, 2]

# for i in range(1, len(arr)):

#     current = arr[i]
#     j = i - 1

#     while j >= 0 and arr[j] > current:
#         arr[j + 1] = arr[j]
#         j = j - 1

#     arr[j + 1] = current

# # print(arr)

# # # bubble sort 
# # arr = [5, 1, 4, 2, 8]

# # n = len(arr)

# # for i in range(n):

# #     for j in range(0, n - i - 1):

# #         if arr[j] > arr[j + 1]:

# #             temp = arr[j]
# #             arr[j] = arr[j + 1]
# #             arr[j + 1] = temp

# # print(arr)
# # instance variable
# class New :
#     def __init__(self):
#         self.a = 10

# obj =New()
# obj1 =New()
# obj.a = 20
# obj2 =New()
# print(obj.a)
# print(obj1.a)# reason jevdhe obj tevdhe  jaga reseve krte  and igf you change using one variable its just dor that  alag memory har eka sathi 

# print(obj2.a)


# static variable    it will change according for everyone unlike insrance variable using class name we can modify dlt but cannot by obj single memory unless chaged 

class tim :
    a=10
    def __init__(self):
        self.name = "prashant"
obj1 = tim()
obj2 = tim()
obj3 = tim()
obj2.a = 50
print(obj2.a)
print(obj1.a)
print(obj3.a)