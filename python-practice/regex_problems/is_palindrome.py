import re
def is_palundrome(text):
  if text == "":
    return "Please input a value"
  regex = r'[\W_]'
  clean_text = re.sub(regex, "", text).lower()
  reversed_text = "".join(reversed(list(clean_text)))
  if clean_text == reversed_text:
    return f"{text} is a palindrome"
  return f"{text} is not a palindrome"

print(is_palundrome("mADAM_&-+)/"))
