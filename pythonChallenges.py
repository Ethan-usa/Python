#Name: Ethan Li

#------------ Defining Functions ️ -----------
radius = float(input("input the radius of your cylinder"))
height = float(input("enter the height of your cylinder"))
def cylinderVolume(radius, height):
    return math.pi * (radius**2) * height
def cylinderSurfaceArea(radius, height):
    return (2 * math.pi * (radius**2)) + (2 * math.pi * radius * height)
Volume = cylinderVolume(radius, height)
SurfaceArea = cylinderSurfaceArea(radius, height)
print("Volume: ", str(Volume), "Surface area: ", str(SurfaceArea))


#----------Conditionals----------
tiles = int(input("How many tiles do you need?"))
costPerTile = float(input("What is the cost per tile?"))
org = input("Are you a non-profit org? [yes/no]")

if org == "yes":
    print("Your cost is " + str((tiles * costPerTile) / 2))
elif org == "no":
    print("Your cost is " + (str(tiles * costPerTile)))
else:
    print("please make a valid choice")
    
#----------While Loops----------

favorite_movie = "Home Alone 2"
stored_password = 4778
correct_password = False

while True:
    attempts_password = 5
    while attempts_password > 0:
        PASSWORD = int(input("Welcome user, please type in your password to continue"))
    
        if PASSWORD == stored_password:
            print("Thats it!")
            correct_password = True
            break
        else:
            attempts_password = attempts_password - 1
            print("Sorry, try again!")
    
    if correct_password == True:
        print("Welcome user!")
        break

    if attempts_password == 0:
        print("You ran out of attempts, please answer the security question to reset your password")
        x = input("What's your favorite movie?")
    
        if x.lower() == favorite_movie.lower():
            new = int(input("Please input a New 4-digit passcode"))
            print("Password succesfully reset!")
            stored_password = new
        else:
            print("you've run out of attempts")
            break


# ----------For Loops----------
Sum_of_numbers = 0
a = int(input("How many #'s do you want to average"))

for i in range(a):
    b = int(input("What is another number you want to average"))
    Sum_of_numbers = Sum_of_numbers + b
Average = Sum_of_numbers / a
print("The mean of your set of numbers is: ", Average)