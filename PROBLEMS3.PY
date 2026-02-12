# #write a program to find sum of all even numbers up to 50.
# sum = 0
# for i in range(1,51):
#     if i % 2 == 0:
#         sum += i


#         print("the sum of all the even number upto 50 is",sum)
        
        
# #write a program to write first 20 numbers annd their squared numbers

# for i in range (1,51):
#     print(i,i**2)

#write a program to find sum of first 100 odd numbers using while loop
 

# sum = 0
# count = 0
# n = 1

# while count < 10:   # stop after 10 odd numbers
#     sum += n
#     n += 2          # move to next odd number
#     count += 1

# print("The sum of first 10 odd numbers is", sum)


# #wap to check if a number is divided by 8 and 12 , upto 100 numbers

# for i in range (1,101):
#     if i % 8 == 0 and i %12 == 0:
#         print(i)

 
#wap to create a billing system at super marcket.
   
   

     
     
while True:
    name = input("Enter customer's name: ")
    total = 0
    
    while True:
        print("Enter the amount and quantity")
        amount = float(input("Enter amount: "))
        quantity = float(input("Enter quantity: "))
        total += amount * quantity
        
        repeat = input("Do you want to add more items? (yes/no): ")
        if repeat.lower() == "no":
            break
    
    print("-" * 40)
    print("Name: ", name)
    print("Amount to be paid: ", total)
    print("-" * 40)
    print("*********** Happy Shopping **********")
    
    repeat1 = input("Do you want to go to next customer? (yes/no): ")
    if repeat1.lower() == "no":
        break     
     
#        
        
   