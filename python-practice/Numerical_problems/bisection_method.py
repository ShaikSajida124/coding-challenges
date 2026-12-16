def square_root_bisection(square_target, tolerance=0.0001, maximum_iterations=100):
  if square_target < 0:
    raise ValueError("Square root of negative number is not defined in real numbers")
  if square_target == 0 or square_target == 1:
    print(f"The square root of {square_target} is {square_target}")
    return square_target

  low = 1 if square_target > 1 else square_target
  high = square_target if square_target > 1 else 1
  iterations = 0

  while high - low > tolerance and iterations < maximum_iterations:
    mid = (high+low)/2
    squared_mid = mid**2
    """if squared_mid == square_target:
      print(f"The square root of {square_target} is approximately {mid}")
      return mid"""
    if squared_mid > square_target:
      high = mid
    else:
      low = mid
    iterations += 1

  if high-low <= tolerance:
    mid=(high+low)/2
    print(f"The square root of {square_target} is approximately {mid}")
    return mid
      
  print(f"Failed to converge within {maximum_iterations} iterations")
  return None     
result = square_root_bisection(225, 1e-7, 10)
                                                                                                      
