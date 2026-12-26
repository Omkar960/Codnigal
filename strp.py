prob_St = 0.2

prob_st_pos = 0.2*0.85
prob_notst_pos = 0.8*0.02

prob_pos = prob_notst_pos+prob_st_pos

prob_pos_given_st = 0.85

prob_result= (prob_St*prob_pos_given_st)/prob_pos

print('Prob of pos: ',round(prob_result,1))