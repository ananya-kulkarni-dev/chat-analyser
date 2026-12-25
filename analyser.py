from collections import Counter

print("Chat Analyser: who talks the most?")
names = []
for line in open("chat.txt"):
    if ": " in line:
        head, text = line.split(": ", 1)
        names.append(head.split(" - ")[1])
print(len(names), "messages")
for name, number in Counter(names).most_common(1):
    print(f"{name} talks the most: {number}")
for name, number in Counter(names).most_common():
    stars = "*" * number
    print(name, stars)
