import numpy as np

dice_sides = int(input('No. of sides: '))
die = range(1,dice_sides)

num_rolls = int(input("No. of rolls: "))

results = np.random.choice(die,size = num_rolls,replace=True)

print(results)