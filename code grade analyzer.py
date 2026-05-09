#name: Mia Brown
#code grade analyer
#I liked figuring out how to make all this stuff work
#I struggled with making it work even though i had fun making it
#I figured out how to drop the lowest grade by rereading the textbook and
#since I cant use min checking if everything is lower is tedious but it gets the job done
#I learned more about if and else
#I learned how to calcuate grades
#I learned about what numbrs make a grade

nameMB = input("Name of person that we are calculating the grades for: ")
#asking for name of person to print later in code
testMB1 = int(input("Test1: "))
testMB2 = int(input("Test2: "))
testMB3 = int(input("Test3: "))
testMB4 = int(input("Test4: "))
#getting the scores from
if testMB1 <= 0:
    print ("Test scores must be greater than 0.")
    exit()
if testMB2 <= 0:
    print ("Test scores must be greater than 0.")
    exit()
if testMB3 <= 0:
    print ("Test scores must be greater than 0.")
    exit()
if testMB4 <= 0:
    print ("Test scores must be greater than 0.")
    exit()
              #if its less than 0 thats NOT okay
dropLowestMB = input("do you wish to Drop the Lowest Grade Y or N? ")

lowest = testMB2
#just put 2 as lowest I dont think it matters which one you put as long as you make it check the variables you didnt put to be lower
if testMB1 < lowest:
    lowest = testMB1
if testMB3 < lowest:
    lowest = testMB3
if testMB4 < lowest:
    lowest = testMB4
#this works because its going through everyone and saying "hey is this lower" since cant use min and whatever is lower gets the lowest varible
if dropLowestMB.upper() == "Y":
     average = (testMB1 + testMB2 + testMB3 + testMB4 - lowest)/3
elif dropLowestMB.upper() == "N":
     average = (testMB1 + testMB2 + testMB3 + testMB4)/4
else:
    print("Enter Y or N to drop the lowest Grade.")
  #average has to come before so you can do this
    #v
if average >= 97:
    grade = "A+"
elif average >= 96.9:
    grade = "A"
elif average >= 93.9:
    grade = "A-"
elif average >= 89.9:
    grade = "B+"
elif average >= 86.9:
    grade = "B"
elif average >= 83.9:
    grade = "B-"
elif average >= 79.9:
    grade = "C+"
elif average >= 76.9:
    grade = "C"
elif average >= 73.9:
    grade = "C-"
elif average >= 69.9:
    grade = "D+"
elif average >= 66.9:
    grade = "D"
elif average >= 63.9:
    grade = "D-"
else:
    grade = "F"
#bascially saying if this less than or equal to average its that letter

print (f"{nameMB}'s test average is: {average: .1f}")
print (f"letter grade for the test is: {grade}")

