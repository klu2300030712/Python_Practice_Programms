#nested if statements
weather = "sunny"
time_of_day = "night"
if weather == "sunny":
    if time_of_day == "day":
        print("play the cricket game:")
    else:
        print("Its night time, time to sleep")
elif weather == "rainny":
    print("play the indoor games:")
elif weather == "snowy" :
    if time_of_day == "night":
        print("play with teddy bear:")
    else:
        print("play with snowman:")
else:
    print("stay at home and read a storybook:")     