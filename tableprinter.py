s=[[1,2,3],
   [4,5,6],
   [7,8,9]]
t=[[row[i] for row in s] for i in range(len(s[0]))]
print(t)