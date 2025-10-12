word=input("Введите слово: ")
midlez = len (word) // 2
midlex = len (word) // 2
if len(word) % 2 == 0:
    midlez=+1
    midlex =+2
    print(word[midlez] + word[midlex])
else:
    print(word[midlez])