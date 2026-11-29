def find_treasure(start_x: float) -> float:
    """
    Find the x-coordinate where f(x) = x^4 - 3x^3 + 2 is minimized.

  Returns:
        float: The x-coordinate of the minimum point.
    """
    # Your code here
    slope=4*(start_x)**3-9*(start_x)**2
    if slope>0:
        while 4*(start_x)**3-9*(start_x)**2 >0:
            start_x=start_x-0.01
    if slope<0:
        while 4*(start_x)**3-9*(start_x)**2<0:
            start_x=start_x+0.01
    return start_x
