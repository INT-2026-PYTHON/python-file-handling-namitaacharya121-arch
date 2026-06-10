def is_palindrome(word):
    return word == word[::-1]


count = 0

with open("sowpods.txt", "r") as file:
    for word in file:
        word = word.strip().lower()

        if is_palindrome(word):
            print(word)
            count += 1

print("Total palindromes:", count)