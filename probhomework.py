# ================================
# CLUB DAY PROBABILITY CHECKER
# ================================

# ---------- SETUP (given to you) ----------
all_students = {1, 2, 3, 4, 5, 6, 7, 8, 9, 10}
chess = {1, 2, 3, 4}
robotics = {3, 4, 5, 6, 7}
drama = {8, 9, 10}


# ---------- PART 1: union and intersection ----------
print("PART 1: Union and intersection")

union = chess.union(robotics)
inter = chess.intersection(robotics)

print('All students: ',len(union))
print('All names: ',union)
print('Intersecting students: ',len(inter))
print('All names: ',inter)


# ---------- PART 2: the addition rule ----------
print("\nPART 2: Addition rule")

def prob_a_b(a,b,all_possibilities):
    prob_a = len(a)/len(all_possibilities)
    prob_b = len(b)/len(all_possibilities)
    prob_inter = len(a.intersection(b)) / len(all_possibilities)
    return(prob_a+prob_b-prob_inter)


print(round(prob_a_b(robotics,chess,all_students),2))
# ---------- PART 3: mutually exclusive events ----------
print("\nPART 3: Mutually exclusive events")

print(chess)
print(drama)

if len(chess.intersection(drama)) == 0:
    print('Mutually exclusive')

# ---------- PART 4: independent or dependent ----------
print("\nPART 4: Independent or dependent")
winning = 2
total = 5
print(winning / total, "independent")
print((winning - 1) / (total - 1), "dependent")
