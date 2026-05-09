#compound interest
#miabrown

#first try to get the inputs

while True:
        value = input("what is the Original Deposit value (positive value): ")
        if value.isdigit():
            value = float(value)
            if value > 0:
                break
            else:
                 print("input must be a positve numeric vaule")
        else:
            print("input must be a positve numeric vaule")
            
#trying to see if its a number or not without using float(input)took while loops

while True:
        interestRate = input("what is the Original Interest Rate (positive value): ")
        if interestRate.isdigit():
            interestRate = float(interestRate)
            if interestRate > 0:
                break
            else:
                 print("input must be a positve numeric vaule")
        else:
            print("input must be a positve numeric vaule")
            
 #same thing as last time just copying what I did
            
while True:
        months = input("what is the Number of months (positive value): ")
        if months.isdigit():
            months = int(months)
            if months > 0:
                break
            else:
                 print("input must be a positve numeric vaule")
        else:
            print("input must be a positve numeric vaule")
            

#same thing as last time agin almost done with this untill we get into math

while True:
        goalAmount = input("what is goal amount (can enter 0 but not negative): ")
        if goalAmount.isdigit():
            goalAmount = float(goalAmount)
            if goalAmount > -1:
                break
            else:
                 print("input must be greater than 0")
        else:
            print("input must be greater than 0")

#next is putting all these vaules into the math
#for me to rememeber
        #value interestRate months goalAmount
for i in range(months):
    monthInterest = 0.20 / months
    value = value * (1 + 0.20 / interestRate)**monthInterest

    print(f"final amount: {value:.2f}")
    #I honestly im bad at formuals so i had trouble reading what to do 

while value < goalAmount:
    interestEarned = value * monthInterest
    value += interestEarned
    months += 1
print (f"it will take: {months:.1f} months to reach the goal of {goalAmount:.1f}")
#im trying to make this work im a bit confused i was just wrting stuff
#this part was the worst vaule x monthinterest would be the thing you earn
#i had trouble with this assigment next one will be better im sorry



