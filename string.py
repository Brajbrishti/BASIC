# lst = [10,-20,30,56,-11]
# p_num = list(filter(lambda x: x > 0,lst))
# print(p_num)

## select all even numbers ,
numbers = int(input("Enter number for list"))
numbr = []


for n in range(numbers):
    num=int(input("enter numbers:"))
    numbr.append(num)
    
def is_even(n):        
    return n % 2 ==0

evens = list(filter(is_even, numbr)) 

print(evens)        

