def prob_a_and_b(a,b,total):

    prob_a = orange/total
    prob_b = blue/(total-1)

    prob_A_and_B = prob_a*prob_b

    return round(prob_A_and_B,1)

orange = int(input('Orange: '))


blue = int(input('Blue: '))

total = orange + blue

print(prob_a_and_b(orange,blue,total))