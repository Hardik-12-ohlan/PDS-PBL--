single_quote_str = 'Hello'
double_quote_str = "Python"
multiline_str = """This is a multiline string."""

print("Single quote string:", single_quote_str)
print("Double quote string:", double_quote_str)
print("Multiline string:", multiline_str)

concatenated_str = single_quote_str + " " + double_quote_str
print("Concatenated string:", concatenated_str)

repeated_str = double_quote_str * 3
print("Repeated string:", repeated_str)

text = "PythonProgramming"
print("String for slicing:", text)
print("First character (index 0):", text[0])
print("Last character (index -1):", text[-1])
print("Sliced string (0:6):", text[0:6])

sample = "  Welcome to Python!  "
print("Original:", sample)
print("Lower Case:", sample.lower())
print("Upper Case:", sample.upper())
print("Stripped:", sample.strip())
print("Replace:", sample.replace("Python", "Java"))
print("Index of 'Python':", sample.find("Python"))