def a_and_b(a,b):
    if a == 1:
        prob_student = 0.3
        if b == 1:
            prob_dining = 0.75
        else:
            prob_dining = 0.25
        print('Prob of a given B: ',prob_dining)

    if a == 2:
        prob_student = 0.7
        if b == 1:
            prob_dining = 0.6
        else:
            prob_dining = 0.4

        print('Prob of a given B: ',prob_dining)

    prob_a_and_b = prob_student*prob_dining

    return round(prob_a_and_b,1)

print('Check the porability of any event ouccring. first enter your choices')

a = int(input('Freshman (1 = Yes, 2 = No): '))

b = int(input('Dining in eating hall (1 = Yes, 2 = No): '))

print('Proability of both events occruing: ', a_and_b(a,b))