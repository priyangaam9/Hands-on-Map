#Write a program to return the addition of numbers of two different lists.
#  Then, display a list that is square of numbers of another list. 
# Use the map() function here to get the desired result.

list1 = [1, 2, 3, 4, 5, 6]
list2 = [11, 12, 13, 14, 15]

def add(n,m):
    return m+n
newlist = map (add, list1, list2)

print (list(newlist))
def square(x):
    return x**2
newlist2 = map (square, list1)

print(list(newlist2))