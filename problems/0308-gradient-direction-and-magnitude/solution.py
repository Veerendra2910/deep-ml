import numpy as np
import math
def gradient_direction_magnitude(gradient: list) -> dict:
	"""
	Calculate the magnitude and direction of a gradient vector.
	
	Args:
		gradient: A list representing the gradient vector
	
	Returns:
		Dictionary containing:
		- magnitude: The L2 norm of the gradient
		- direction: Unit vector in direction of steepest ascent
		- descent_direction: Unit vector in direction of steepest descent
	"""
	# Your code here
	sum=0
	for i in range(len(gradient)):
		sum=sum+(gradient[i]**2)
	norm=math.sqrt(sum)
	if norm==0:
		return {
    	'magnitude': 0,
    	'direction':[0]*len(gradient),
    	'descent_direction': [0]*len(gradient)
		} 
	dire=[]
	for i in range(len(gradient)):
		dire.append(gradient[i]/norm)
	de_dire=[]
	for i in range(len(gradient)):
		de_dire.append(-1*gradient[i]/norm)
	return {
    'magnitude': norm,
    'direction': dire,
    'descent_direction': de_dire
	}