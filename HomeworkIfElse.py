print('Hello I am an AI bot! Whats your name? : ')

name = input()

print(f'Hi nice to meet you {name}')

print('How are you feeling today?(good/bad) : ')
mood = input().lower()

if mood == 'good':
    print('I am glad to hear that ! ')
elif mood == 'bad':
    print('I am soory to hear that . Hope things get better soon ')
else:
    print('I see. Sometimes is hard to put feelings into words')

print('What is your favourite food and dessert')
food = input().lower()
dessert = input().lower()
print(f'Great, your favourite food is {food} and your favourite dessert is {dessert} ')
