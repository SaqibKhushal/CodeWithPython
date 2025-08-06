# Task: Reverse the Middle Part of a String
# Problem Statement:
# Given a string, reverse everything except the first and last character.

# > For example:
# Input: "HelloWorld"
# Output: "HdlroWolle"


# Approach Using String Slicing:
# 1. Extract the first character using slicing: s[0]
# 2. Extract the last character using slicing: s[-1]
# 3. Extract the middle part: s[1:-1]
# 4. Reverse the middle part using slicing: s[1:-1][::-1]
# 5. Combine them.




def reverse_middle(s):
    if len(s) <= 2:
        return s  # Nothing to reverse if the string is too short
    first = s[0]
    middle = s[1:-1][::-1]  # Reverse the middle part
    last = s[-1]
    return first + middle + last

# Test the function
input_str = "HelloWorld"
output_str = reverse_middle(input_str)
print("Original:", input_str)
print("Modified:", output_str)



# Output:
# Original: HelloWorld
# Modified: HdlroWolle
