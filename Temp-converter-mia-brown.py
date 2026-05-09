#Name: Mia Brown
#Assignment: Temp converter
#Reflection: i liked figuring out how to make it correctly figure out Celsius
#and farenheit though I did struggle with this also.
#1 learned if and else and how to use in python.
#2 learned more about how to make it print at different times and not all be printed at once
#3 also I learned the exact way celsius is calculated.
print("Mia Brown's Temp Converter")
ftempEnteredMB = float(input("Enter a tempeature: "))
temp_TypeMB = input("Is the temp F for Fahrenheit or C for Celsius? ")

if temp_TypeMB == "F" or temp_TypeMB == "f":
    if ftempEnteredMB > 212:
        print("Temp can not be > 212 ")
    else:
        celsius = (5.0/9)*(ftempEnteredMB) - 32
        print(f"The Celsius Eqvivanlent is: {celsius:.1f}")

elif temp_TypeMB == "C" or temp_TypeMB == "c":
    if ftempEnteredMB > 100:
          print("Temp can not be > 100")
    else:
            fatrenheit = (9.0/5.0)*(ftempEnteredMB) + 32
            print(f"The Fatrenheit Eqvivanlent is: {fatrenheit:.1f}")

else:
    print("Must enter C or F")

        
    

