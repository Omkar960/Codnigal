def find(a,b):

    if a ==1:
        prob_a = 0.2
        if b == 1:
            prob_bga = 0.85
        elif b == 2:
            prob_bga = 0.15
        else:
            print('Invalid Choice')

        prob_a_and_b = prob_a * prob_bga
        print('Prob of b given a: ',prob_bga)
        print('Prob of both events: ',prob_a_and_b)
    elif a == 2:
        prob_a = 0.8
        if b == 1:
            prob_bga = 0.02
        elif b == 2:
            prob_bga = 0.98
        else:
            print('Invalid')
        prob_a_and_b = prob_a * prob_bga
        print('Prob of b given a: ',prob_bga)
        print('Prob of both: ',prob_a_and_b)
    else:
        print('Invalid')

print('Calaculate Probability...\n')

print('Person has strep throat: Y (1) N (2): ')
a = int(input(': '))

print('Person has tested positive: Y (1) N (2)')

b = int(input(": "))

find(a,b)
