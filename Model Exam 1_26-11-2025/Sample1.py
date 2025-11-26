x = 5
y = 2
print(x // y + x % y)


text = "hello"
print(text[1:4])



numbers = [1, 2, 3, 4, 5]
print(numbers[-2])



def multiply(a, b=2):
 return a * b
print(multiply(3))



x = 10
if x > 5:
 print("A")
elif x > 8:
 print("B")
else:
    print("c")

def modify_list(lst):
 lst.append(4)
 return lst
my_list = [1, 2, 3]
new_list = modify_list(my_list)
print(my_list)

squares = [x**2 for x in range(5)]


a = [1, 2, 3]
b = a
b[0] = 10
print(a)







from collections import Counter
words = ['apple', 'banana', 'apple', 'orange', 'banana', 'apple']
count = Counter(words)
print(count.most_common(1))


lambda x: x % 2 == 0
