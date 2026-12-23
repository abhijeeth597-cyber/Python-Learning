#1. Reverse a string without using [::-1]
def reverse_string():
    string = input("Enter a string:")
    reversed_str = ""
    for char in string:
        reversed_str = char + reversed_str
    print("Reversed string:", reversed_str)
reverse_string()

#2. Count vowels in a string
def vowel_count(s):
    vowels = "aeiouAEIOU"
    count = 0
    for char in s:
        if char in vowels:
            count += 1
    return count
s = "hello world"

print("Number of vowels in the string:", vowel_count(s))

#3. Check if a string is palindrome, ignoring capital letters and spaces ("Never odd or even" → True, "hello" → False)
def is_string_palindrome(text):
    cleaned = text.replace(" ", "").lower()
    reversed_text = ""
    for char in cleaned:
        reversed_text = char + reversed_text
    return cleaned == reversed_text
print("Is 'Never odd or even' a palindrome:", is_string_palindrome("Never odd or even"))  # Output: True
print("Is 'hello' a palindrome:", is_string_palindrome("hello"))  # Output: False

#4. Count the words in a sentence without using split() (example input: "I am  learning Python" → output: 4)
def count_words(sentence):
    count = 0
    previous = " "
    for char in sentence:
        #a new word starts when a letter comes right after a space
        if char != " " and previous == " ":
            count += 1
        previous = char
    return count
print("Number of words:", count_words("I am  learning Python"))  # Output: 4

#5. Remove duplicate characters without changing their order (example input: "programming" → output: "progamin")
def remove_duplicates(text):
    seen = set()
    result = ""
    for char in text:
        if char not in seen:
            seen.add(char)
            result += char
    return result
print("After removing duplicates:", remove_duplicates("programming"))  # Output: progamin

#6. Find the first non repeated character (example input: "swiss" → output: "w")
def first_non_repeated_char(text):
    counts = {}
    for char in text:
        if char in counts:
            counts[char] += 1
        else:
            counts[char] = 1
    for char in text:
        if counts[char] == 1:
            return char
    return None
print("First non-repeated character:", first_non_repeated_char("swiss"))  # Output: w
print("First non-repeated character:", first_non_repeated_char("aabb"))  # Output: None

#7. Check if two words are anagrams, same letters in a different order ("listen", "silent" → True)
def is_anagram(word1, word2):
    if len(word1) != len(word2):
        return False
    counts = {}
    for char in word1.lower():
        if char in counts:
            counts[char] += 1
        else:
            counts[char] = 1
    for char in word2.lower():
        if char not in counts or counts[char] == 0:
            return False
        counts[char] -= 1
    return True
print("Are 'listen' and 'silent' anagrams:", is_anagram("listen", "silent"))  # Output: True
print("Are 'hello' and 'world' anagrams:", is_anagram("hello", "world"))  # Output: False
