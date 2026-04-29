def ukrainian(word):
    return any(ch.lower() in "абвгґдеєжзиіїйклмнопрстуфхцчшщьюя" for ch in word)

def sort(words):
    return sorted(words, key=lambda word: (
        0 if ukrainian(word) else 1, word.lower()
    ))

with open("file.txt", "r", encoding="utf-8") as f:
    text = f.read()
print("Текст:")
print(text)

for ch in ",.":
    text = text.replace(ch, "")

words = text.split()
sorted_words = sort(words)
print("Відсортований текст:")
print(sorted_words)
