while True:
    print('Hello I am an AI bot! Whats your name? : ')

    name = input()

    print(f'Hi nice to meet you {name}')

    print('How are you feeling today?(good/bad) or Exit to stop : ')
    mood = input().lower()

    if mood == 'good':
            print('I am glad to hear that ! ')
    elif mood == 'bad':
            print('I am soory to hear that . Hope things get better soon ')
    elif mood == 'Exit':
            print('Goodbye')
            break
    else:
            print('I see. Sometimes is hard to put feelings into words')
