#selfstudy 2.3
words = ["kiwi", "fig", "banana", "plum", "apple"]
long_words = list(filter(lambda w: len(w) > 4, words))
print(long_words) 
by_length = sorted(words, key=lambda w: len(w))
print(by_length) 

#2.4
class Adder:
    def __init__(self, amount):
        self.amount = amount

    def __call__(self, value):
        return value + self.amount

add_ten = Adder(10)
print(add_ten(5)) # 15
print(callable(add_ten))

#3.1
def count_up_to(n):
    """Yield 1, 2, 3, ... up to n."""
    i = 1
    while i <= n:
        yield i
        i += 1

print(list(count_up_to(3)))  # [1, 2, 3]

gen = count_up_to(2)
print(next(gen))  # 1
print(next(gen))  # 2
i += 1

#3.2
# TODO: Change this list comprehension into a generator expression.
# (You only need to change two characters.)
squares = (x * x for x in range(5))

print(next(squares)) # 0
print(next(squares)) # 1
print(list(squares)) 

#4.1
def total(*numbers):
    """Return the sum of all the arguments."""
# TODO 1: Replace with your code (one line). Remember: numbers is a tuple.
    return sum(numbers)

print(total(1, 2, 3)) # 6
print(total()) # 0
prices = [5, 10, 15]
# TODO 2: Call total with the three prices by unpacking the list with *.
result = total(*prices)
print(result)

#4.2
def describe(name, age):
    """Return a description of a person."""
    return f"{name} is {age}"
person = {"name": "Ada", "age": 36}
# TODO: Call describe using the dictionary and the ** operator.
# Do not type "Ada" or 36 yourself.
result = describe(**person)
print(result) # Ada is 36
