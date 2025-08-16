import random

def guess(x):
    random_number=random.randint(1,x)
    guess=0
    score=10
    while guess!=random_number:
        guess=int(input(f'Guess a number between 1 and {x}: '))
        if guess<random_number:
            print('sorry ,guess again.too low.')
            score-=1
        elif guess>random_number:
            print('sorry ,guess again.too high.')
            score-=1
    print(f'yay,congarts.you have guessed the number:{random_number} correctly!!')
    print(f'your score is :{score}')
    
guess(100)