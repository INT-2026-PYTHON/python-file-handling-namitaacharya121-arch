seen = set()
doubled = set()

with open("sowpods.txt", "r") as file:
    for word in file:
        word = word.strip().lower()
        for ch in word:
            if ch.isalpha():
                seen.add(ch)
        for i in range(len(word) - 1):
            if word[i] == word[i + 1]:
                doubled.add(word[i])

result = sorted(seen - doubled)

print("Letters that never appear back-to-back:")
print(result)