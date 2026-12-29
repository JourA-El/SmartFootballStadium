from simulation.utility import calculate_utility

option_a = calculate_utility(10, 500, 2)
option_b = calculate_utility(5, 800, 1)

print("Utility of option A:", option_a)
print("Utility of option B:", option_b)

if option_a > option_b:
    print("Best option: A")
else:
    print("Best option: B")