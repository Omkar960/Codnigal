RB = 1
BB = 6
WB = 3

total = RB + BB + WB
wb_prob = WB/total

win_prob = wb_prob * wb_prob

print('Chance of winning: ',round(win_prob,1))

print("Chance of losing ",1-round(win_prob,1))