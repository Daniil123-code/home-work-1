boys = ['Peter', 'Alex', 'John', 'Arthur', 'Richard', 'Michael']
girls = ['Kate', 'Liza', 'Kira', 'Emma', 'Trisha']
#boys = ['Peter', 'Alex', 'John', 'Arthur', 'Richard']
#girls = ['Kate', 'Liza', 'Kira', 'Emma', 'Trisha']
if len(boys + girls) % 2 == 0 :
    sorted(boys)
    sorted(girls)
    pairs = zip(boys , girls)
    for x , y in pairs:
        print(f"{x} и {y}")

else:
    print("Кто то останется бес пары!")