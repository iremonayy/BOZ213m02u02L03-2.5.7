text = input("Metin girin: ")

text = text.replace(" ", "").lower()

if text != "" and text == text[::-1]:
    print("It's a palindrome")
else:
    print("Not a palindrome")
