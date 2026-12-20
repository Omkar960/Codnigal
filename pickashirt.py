RS = int(input('Red: '))
BS = int(input('Blue: '))
WS = int(input('White: '))

total = BS+RS+WS

prob_a = BS/total
prob_b = RS/total

prob_bga = prob_b
prob_a_and_b = prob_a*prob_b


print('Probability')

print(round(prob_bga,1))

print(round(prob_a_and_b,1))