def empirical_pmf(samples):
    """
    Given an iterable of integer samples, return a list of (value, probability)
    pairs sorted by value ascending.
    """
    # TODO: Implement the function
    s=set(samples)
    result=[]
    total=len(samples)
    for num in s :
        result.append((num,samples.count(num)/total))
    return result
