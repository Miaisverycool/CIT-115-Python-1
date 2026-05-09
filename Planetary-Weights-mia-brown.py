#name: Mia Brown
#Assignment Planetary Weights
#Reflection I liked getting back into coding since its been a long time since ive coded anything
#my struggle was getting the printing correct it took alot of trial and error
#1 I learned about the 2f function to round up the answers
#2 I learned more about varibles and how python functions
#3 I learned about multitpying in python and layouts
snameMB = input("what is your name?: ")
fearthWeightMB = float(input ("what is your weight?: "))

fmercuryMB = fearthWeightMB * 0.38
fvenusMB = fearthWeightMB * 0.91
fmoonMB = fearthWeightMB * 0.165
fmarsMB = fearthWeightMB * 0.38
fjupiterMB = fearthWeightMB * 2.34
fsanturnMB = fearthWeightMB * 0.93
furanusMB = fearthWeightMB * 0.92
fneptuneMB = fearthWeightMB * 1.12
fplutoMB = fearthWeightMB * 0.066
#first is name for thing

print(snameMB, "Here are your weights on our Solar System's planets")
print (f'Weight on Mercury:         {fmercuryMB:.2f}')
print (f"Weight on Venus:           {fvenusMB:.2f}")
print (f"Weight on our Moon:        {fmoonMB:.2f}")
print (f"Weight on Mars:            {fmarsMB:.2f}")
print (f"Weight on Jupiter:        {fjupiterMB:.2f}")
print (f"Weight on Santurn:         {fsanturnMB:.2f}")
print (f"Weight on uranus:          {furanusMB:.2f}")
print (f'Weight on Neptune:         {fneptuneMB:.2f}')
print (f"Weight on Pluto:            {fplutoMB:.2f}" )
