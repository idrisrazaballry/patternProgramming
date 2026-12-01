'''
        A 
      A B A 
    A B C B A 
  A B C D C B A 
A B C D E D C B A 
  A B C D C B A 
    A B C B A 
      A B A 
        A 
'''

n = 5

# Upper half including middle row
for i in range(1, n + 1):
    print("  " * (n - i), end="")
    for j in range(i):
        print(chr(65 + j), end=" ")
    for j in range(i - 2, -1, -1):
        print(chr(65 + j), end=" ")
    print()

# Lower half
for i in range(n - 1, 0, -1):
    print("  " * (n - i), end="")
    for j in range(i):
        print(chr(65 + j), end=" ")
    for j in range(i - 2, -1, -1):
        print(chr(65 + j), end=" ")
    print()
