temperature = int(input("enter todays temperature in celsius : "))

if temperature < 20:
 outfit = "jacket"
 print("it is cold today")
 print("wear a ",outfit)

else:
    outfit = "t-shirt"
    print("it is warm today")
    print("wear a ",outfit)

is_raining = input("is it raining today? (yes/no) : ")

if is_raining == "yes":
    print("bring an umbrella")

    wind_speed = int(input("enter the wind speed in km/h : "))
if wind_speed > 30:
   needs_windbreaker = "yes"
   print("it is windy today.")
   print("wear a windbreaker over your ",outfit)
else:
   needs_windbreaker = "no"
   print("it is not too windy today.")
   print("you can wear your ",outfit,"without a windbreaker.")

   has_puddles = input("are there puddles on the ground? (yes/no) : ")
if has_puddles == "yes":
    shoes = "boots"
    print("be careful of puddles while walking.")
    print("wear boots to keep your feet dry.")
else:
    shoes = "sneakers"
    print("there are no puddles on the ground.")
    print("you can wear your sneakers today.")

    print("")
    print("Weather check complete!")


    print("=====WEATHER OUTFIT PICKER=====")
    print("temperature: ",temperature,"°C")
    print("outfit: ",outfit)
    print("raining: ",is_raining)
    print("wind speed: ",wind_speed,"km/h")
    print("needs windbreaker: ",needs_windbreaker)
    print("shoes chosen: ",shoes)
    print("=============================================")