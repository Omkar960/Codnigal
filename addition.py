def prob_a_b(a,b,all_possible_outcomes):
    prob_a = len(a)/len(all_possible_outcomes)

    prob_b = len(b)/len(all_possible_outcomes)

    intersection = a.intersection(b)

    porb_inter = len(intersection)/len(all_possible_outcomes)

    return (prob_a+prob_b+porb_inter)


evens = {2,4,6}
greater_than_two = {3,4,5,6}

all_possible_rolls = {1,2,3,4,5,6}


print('Probalilty of getting an even number greater than 2')


print(round(prob_a_b(evens,greater_than_two,all_possible_rolls),2))