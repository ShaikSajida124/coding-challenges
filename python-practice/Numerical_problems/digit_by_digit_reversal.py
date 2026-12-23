def reverse_integer(num):
  ans = 0
  while num > 0:
    rem = num % 10
    num = num // 10
    ans = (ans * 10) + rem
  return ans

print(reverse_integer(654))
print(reverse_integer(1234))
print(reverse_integer(125))
