import random
letters = ['a','b','c','d','e','f','g','h','i','j','k','l','m','n','o','p','q','r','s','t','u','v','w','x','y','z']
numbers = ['0','1','2','3','4','5','6','7','8','9']
symbols = ['!', '#', '$', '&', '*', '-']
letters_amount=int(input("Enter the amount of letters : "))
numbers_amount =int(input("Enter the amount of numbers : "))
symbols_amount =int(input("Enter the amount of symbols : "))
 
 
 
letters_lst = []
numbers_lst = []
symbols_lst = []


for i in range(0,letters_amount):
    letter = letters[random.randint(0,len(letters))]
    letters_lst.append(letter)


for i in range(0,numbers_amount):
    number = numbers[random.randint(0,len(numbers))]
    numbers_lst.append(number)
    

for i in range(0,symbols_amount):
    symbol = symbols[random.randint(0,len(symbols))]
    symbols_lst.append(symbol)
password = letters_lst + numbers_lst + symbols_lst
random.shuffle(password)
password_str = "".join(password)
print(password_str)
