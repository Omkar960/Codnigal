import scipy.stats as stats


print('4 heads')
print(stats.binom.pmf(4,10,0.5),"\n")
print('2 heads')
print(stats.binom.pmf(2,10,0.5),"\n")

print("Difference")

print(stats.binom.pmf(4,10,0.5) -stats.binom.pmf(2,10,0.5) )