def vector_sum(a: list[int|float], b: list[int|float]) -> list[int|float]:
	# Return the element-wise sum of vectors 'a' and 'b'.
	# If vectors have different lengths, return -1.
	sum=[]
	if len(a)==len(b):
		for _ in range(len(a)):
			sum.append(float(a[_]+b[_]))
	else:
		return -1
	return sum
