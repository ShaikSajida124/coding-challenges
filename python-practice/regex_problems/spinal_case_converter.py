def spinalCase(string):
  result = re.sub(r"([a-z])([A-Z])", r"\1-\2", string)
  final_result = re.sub(r"[\s_]+", "-", result).lower()
  return final_result

spinalCaseConversion = spinalCase("This IsSpinalCase")
print(spinalCaseConversion)
