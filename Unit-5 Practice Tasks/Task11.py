"""
Task 11. String toolkit
Use s = "  Python for AI  ". Print: the stripped string, upper case, lower case, the string with "AI" replaced by "Machine Learning", the list of words, the first 6 characters of the stripped string, the reversed string, and how many times "o" appears. Try s[0] = "p" and read the error.
Then count the vowels in the stripped string with a loop, and write a function is_palindrome(text) that ignores spaces and capital letters. Test it with "Nurses Run", "Python" and "A man a plan a canal Panama".
"""

s = "\u00a0 Python for AI\u00a0 "

stripped = s.strip()

print("----- STRING TOOLKIT -----")

print("Stripped String:", stripped)

print("Uppercase:", stripped.upper())

print("Lowercase:", stripped.lower())

print("Replaced String:", stripped.replace("AI", "Machine Learning"))

print("List of Words:", stripped.split())

print("First 6 Characters:", stripped[:6])

print("Reversed String:", stripped[::-1])

print("Occurrences of 'o':", stripped.count("o"))



print("\n----- STRING IMMUTABILITY -----")

try:
    s[0] = "p"
except TypeError as e:
    print("Error:", e)

vowels = "aeiou"
vowel_count = 0

for char in stripped.lower():
    if char in vowels:
        vowel_count += 1

print("\n----- VOWEL COUNT -----")
print("String:", stripped)
print("Total Vowels:", vowel_count)



def is_palindrome(text):

    cleaned = "".join(text.lower().split())
    return cleaned == cleaned[::-1]


print("\n----- PALINDROME CHECKER -----")

test_strings = [
    "Nurses Run",
    "Python",
    "A man a plan a canal Panama"
]

for text in test_strings:
    print(f"{text}:", is_palindrome(text))