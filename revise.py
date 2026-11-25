# # # names = ['brij', 'Brishti', 'Rohan', 'Ankit', 'Bina','Rohit']
# # # # result = {name for name in names if name.startswith('B')}
# # # # print(result)

# # # grouped = {}

# # # for name in names:
# # #     if name :
# # #         first_letter = name[0].lower()
# # #         if first_letter not in grouped:
# # #             grouped[first_letter] = []
# # #         grouped[first_letter].append(name)
            
# # # print(grouped)        

# # # # sorted_names = sorted(names,key=str.lower)
# # # # print(sorted_names)            

# # # ages = [10,-52,30,50,-36,-45]

# # # def nega(element):
# # #     return element > 0

# # # neg_val = filter(nega,ages)
# # # print(list(neg_val))

# # class Fib:

# #     def __init__(self):
# #         self.f1 = 0
# #         self.f2 = 1

# #     def __iter__(self):
# #         return self

# #     def __next__(self):
# #         self.f1, self.f2 = self.f2, self.f1 + self.f2
# #         return self.f1


# # obj = Fib()

# # print(next(obj))
# # print(next(obj))
# # print(next(obj))

# # import itertools
# # names = ['brij', 'Brishti', 'Rohan', 'Ankit', 'Bina','Rohit']
# # result = zip(itertools.count(1,1),names)
# # print(list(result))

# # import itertools

# # names = ['brij', 'Brishti', 'Rohan', 'Ankit', 'Bina', 'Rohit']
# # # result = itertools.repeat(names, 2)
# # # print(list(result)) 
# # print(list(names)*2)

# t1 = ('brij', 'Brishti')
# l1 = ['Rohan', 'Ankit']

# # result = itertools.chain(t1, l1)
# result_2= (*t1,*l1)
# # print(list(result))
# print(result_2)
# result_3 = list(t1) + l1
# print(result_3)

t1 = ['brij', 'Brishti', 'Rohan']

print(*t1)