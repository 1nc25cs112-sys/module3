'''squares=[]
for i in range(10):
    squares.append(i**2)
print(squares)'''

squares=[i**2 for i in range(10) if i%2==0]
print(squares)