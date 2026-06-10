with open("sowpods.txt", "r") as file:
    sowpods_words = {word.strip().lower() for word in file}

with open("sonnet_words.txt", "r") as file:
    sonnet_words = {word.strip().lower() for word in file}

unique_words = sorted(sonnet_words - sowpods_words)

print("Words in sonnet but not in sowpods:")
print(unique_words)
print("Total:", len(unique_words))