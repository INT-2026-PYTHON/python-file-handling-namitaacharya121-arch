longest_length = 0
longest_palindromes = []

with open("sowpods.txt", "r") as file:
    for word in file:
        word = word.strip().lower()
        if word == word[::-1]:

            if len(word) > longest_length:
                longest_length = len(word)
                longest_palindromes = [word]

            elif len(word) == longest_length:
                longest_palindromes.append(word)

print("Longest palindrome length:", longest_length)

for word in longest_palindromes:
    print(word)