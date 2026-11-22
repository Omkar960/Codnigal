set1 = {'2'}

set2 = {'2','4','6'}

inter = set1.intersection(set2)

union = set1.union(set2)


print('Total (union): ',len(union))

print('Total (intersection): ',len(inter))

def prob_a_b(a,b,all_possible_outcomes):
    prob_a = len(a)/len(all_possible_outcomes)
    prob_b = len(b)/len(all_possible_outcomes)
    prob_inter = len(inter)/len(all_possible_outcomes)

    return(prob_b+prob_a)


set1 = {'2'}

set2 = {'2','4','6'}

set3 = {'2','4','6'}

print(round(prob_a_b(set1,set2,set3),2))