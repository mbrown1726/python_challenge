print('Welcome to the bill split calculator!')

# bill total input
bill_total = float(input('What was the total bill? '))

# tip percentage as a whole number input
tip_percentage = float(input('What percentage tip would you like to give? '))

# amount of people to split between
split_count = float(input('How many people are splitting the bill? '))

# calculate bill + tip based on input
bill_including_tip = bill_total + (bill_total * (tip_percentage / 100))

# divide gross bill by number of people input by user
price_per_person = round((bill_including_tip / split_count), 2)

# print result
print(f'Each person should pay ${price_per_person:.2f}')