def has_all_vowels(word):
    vowels = {'a', 'e', 'i', 'o', 'u'}
    return vowels.issubset(set(word.lower()))

count = 0

with open("sowpods.txt", "r") as file:
    for line in file:
        word = line.strip()

        if has_all_vowels(word):
            print(word)
            count += 1

print(f"Total words with all vowels: {count}")