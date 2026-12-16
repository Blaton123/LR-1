text = input("Введите строку: ")
cleaned = text.lower().replace(" ", "")
left = 0
right = len(cleaned) - 1
is_palindrome = True
while left < right:
    if cleaned[left] != cleaned[right]:
        is_palindrome = False
        break
    left += 1
    right -= 1
if is_palindrome:
    print("Да, это палиндром")
else:
    print("Нет, это не палиндром")
