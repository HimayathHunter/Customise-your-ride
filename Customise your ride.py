print("Select your ride!:")
print("1. Bike")
print("2. Car")
mainvehicle= int(input("Enter your desired vehicle number as given above either 1 or 2:"))

if (mainvehicle==1):
    print("You have chosen Bike!")
    print("What type of bike?")
    print("1. Scooty\n")
    print("2.. Motorcycle\n")
    print("3. Sports Bike\n") 
    typeofbike= int(input("Choose the desired type of bike"))

    if (typeofbike==1):
     print("You have chosen Scooty!")
    elif (typeofbike==2):
     print("You have chosen Motorcyle")
    else:
     print("You haev chosen Sports Bike!")

elif (mainvehicle==2):
    print("You have chosen Car!")
    print("What type of bike?")
    print("1. SUV\n")
    print("2.. Sedan\n")
    print("3. Hatchback\n")

    typeofcar= int(input("Choose the desired type of car"))
    if (typeofcar==1):
     print("You have chosen SUV!")
    elif (typeofcar==2):
     print("You have chosen Sedan")
    else:
     print("You haev chosen Hatchback!")
else:
  print("Wrong choice")