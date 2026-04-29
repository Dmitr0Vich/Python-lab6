import urllib.parse
import pyperclip

encoded_url = input("Посилання:")
decoded_url = urllib.parse.unquote(encoded_url)
print("Розкодоване поилання")
print(decoded_url)
pyperclip.copy(decoded_url)
