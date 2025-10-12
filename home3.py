word=input("Введите слово: ")
midlez = len (word) // 2
midlex = len (word) // 2
if len(word) % 2 == 0:
    z=+1
    x =+2
    print(word[midlez] + word[midlex])
else:
    print(word[midlez])