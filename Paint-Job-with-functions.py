#Mia Brown
#paint converter
#I liked writing the functions it was very fun once i got into it
#i struggled with the math it was very hard for me to figure out
#1 funtions should be used to save on space
#2 i didnt have too retype the same code all over again so saved time

import math
def getFloatInput(prompt):
    while True:
        uInput = input(f"{prompt}")
        try:
            fPaintPrice = float(uInput)
            if fPaintPrice == 0:
                continue
            else:
                return fPaintPrice
        except ValueError:
            print("invalid input enter a number")

def getSalestax():
    while True:
      inputMB = input("state job is in: ")
      if inputMB.isalpha():
        
        if inputMB == "CT":
            inputMB = .06
        elif inputMB == "MA":
            inputMB = .0625
        elif inputMB == "ME":
            inputMB = .085
        elif inputMB == "NH":
            inputMB = .0
        elif inputMB == "RI":
            inputMB = .07
        elif inputMB == "VT":
            inputMB = .06
        else:
            inputMB == 0
            return
#functions very fun

wallSize = getFloatInput("Enter wall space in sqaure feet: ")
price = getFloatInput("Enter Paint price per gallon: ")
feet = getFloatInput("Enter feet per gallon: ")
laborHours = getFloatInput("how many labor hours per gallon: ")
laborCharge = getFloatInput("Labor charge pre hour: ")
taxsale = getSalestax()
lastName = input("Custosmer Last name: ")

gallons = wallSize/feet
math.sqrt(gallons)
gallons = round(gallons, 1)
int(gallons)
print (f"gallons of paint: {gallons}")

hours = (wallSize/feet) * laborHours
print (f"Hours of laber: {hours}")

paintcost = gallons * price
print (f"paint charges: {paintcost}")

laborCostMB = laborHours * laborCharge
print (f"paint charges: {laborCostMB}")

tax = (paintcost * laborCharge) * taxsale
print (f"sales tax: {tax}")

totalMB = paintcost + laborCostMB
print (f"tolat cost: {totalMB}")




#calcuations I was very confused im sorry






