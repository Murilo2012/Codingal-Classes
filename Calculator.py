def greet_customer():
    print("Welcome to the Lemonade Stand!")
    print("Fresh Lemonade, made just for you!")

greet_customer()

price_per_cup = float(input("Enter the price per cup in dollars: "))    
cups_sold= int(input("Enter the number of cups sold: "))

def calculate_total(prices, cups):
    total = prices * cups
    return total

total_cost= calculate_total(price_per_cup, cups_sold)
rounded_total = round(total_cost, 2)
print("Total cost:", rounded_total)

amount_paid = float(input("Enter the amount paid by the customer in dollars: "))

def calculate_change(total, paid):
    change = paid - total
    return change
change_due = calculate_change(rounded_total, amount_paid)
rounded_change = round(change_due, 2)

def thank_you_message(cups):
    if cups >= 5:
      return "Wow, big order! Thanks so much for your support!"
    else:
      return "Thanks for stopping by the stand"

closing_message = thank_you_message(cups_sold)

print("")
print("==== LEMONADE STAND RECEIPT ====")
print("Price per cup:", price_per_cup)
print("Cups sold:", cups_sold)
print("Total cost:", rounded_total)
print("Amount paid:", amount_paid)
print("Change due:", rounded_change)
print(closing_message)
print("=================================")


#Def greet, name return the name

name = input("Enter your name: ")
def greet(name):
    return "Hello, " + name + " . Welcome to my lemonade stand!"
result = greet(name)
print(result)

# function, sum(add) . a,b then a+b

input_a = float(input("Enter the first number to add: "))
#input_a create the input for the "a" value
input_b = float(input("Enter the second number to add: "))
#input_b create the input for the "b" value
def add(a, b):
    return a + b
#it create the function that add 2 numbers and return the result
result = add(input_a, input_b)
# it call the function add with the input values
print("The sum is:", result)
#it print the result of the addittion

