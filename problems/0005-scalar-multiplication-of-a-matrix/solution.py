def scalar_multiply(matrix: list[list[int|float]], scalar: int|float) -> list[list[int|float]]:
	# Your code here
	ans=[]
	for i in range(len(matrix)):
		l=[]
		for j in range(len(matrix[i])):
			l.append(matrix[i][j]*scalar)
		ans.append(l)
	return ans