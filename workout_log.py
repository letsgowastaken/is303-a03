'''
Jake
IS 303 - A03

Workout Log
write down workouts and it spits out some stats

Inputs:
- how many workouts (int)
- for each: type, minutes, calories

Processes:
- toss the workouts into a list of dictionaries
- Transform: lowercase the type so it doesnt mess up search/filter
- Accumulator: total up calories and minutes
- Min/Max: find the longest workout
- Search: look up if a workout type is in there
- Filter: grab the workouts that burned more than the limit

Outputs:
- prints each workout
- prints totals, the longest one, search result, and the high cal ones
'''

numWorkouts = int(input("How many workouts do you want to log? "))

workoutList = []

for i in range(numWorkouts):
    workoutNum = i + 1
    workoutType = input(f"Workout {workoutNum} type (run, lift, bike, etc): ")
    minutes = int(input(f"Workout {workoutNum} minutes: "))
    calories = int(input(f"Workout {workoutNum} calories burned: "))
    workout = {"type": workoutType, "minutes": minutes, "calories": calories}
    workoutList.append(workout)


# make it all lowercase so Run and run dont end up being different things
for w in workoutList:
    w["type"] = w["type"].lower().strip()


calorieLimit = int(input("What calorie amount counts as a high-calorie workout? "))
searchType = input("Search for a workout type (run, lift, bike, etc): ").lower().strip()


# total calories
totalCalories = 0
for w in workoutList:
    totalCalories = totalCalories + w["calories"]


# total minutes
totalMinutes = 0
for w in workoutList:
    totalMinutes = totalMinutes + w["minutes"]


# count how many. doing it w a loop instead of len bc practice
workoutCount = 0
for w in workoutList:
    workoutCount = workoutCount + 1


avgMinutes = totalMinutes / workoutCount


# longest workout. start w the first one then check the rest
longestWorkout = workoutList[0]
for w in workoutList:
    if w["minutes"] > longestWorkout["minutes"]:
        longestWorkout = w


# find the first one that matches what they searched
foundWorkout = None
for w in workoutList:
    if w["type"] == searchType:
        if foundWorkout == None:
            foundWorkout = w


# grab the workouts that burned more than the limit
highCalorie = []
for w in workoutList:
    if w["calories"] > calorieLimit:
        highCalorie.append(w["type"])


print("-----")
print("Workout Log")
print("-----")

for w in workoutList:
    print(f"{w['type']}: {w['minutes']} min, {w['calories']} calories")

print("")
print("-----")
print(f"Total workouts: {workoutCount}")
print(f"Total calories burned: {totalCalories}")
print(f"Total minutes: {totalMinutes}")
print(f"Average minutes per workout: {avgMinutes}")
print(f"Longest workout: {longestWorkout['type']} ({longestWorkout['minutes']} min)")


if foundWorkout != None:
    print(f"Found a {searchType} workout: {foundWorkout['minutes']} min, {foundWorkout['calories']} calories")
else:
    print(f"No {searchType} workout was logged")


if len(highCalorie) > 0:
    # mash em together w commas
    highList = ""
    for h in highCalorie:
        highList = highList + h + ", "
    highList = highList[0:len(highList)-2]
    print(f"High-calorie workouts (over {calorieLimit}): {highList}")
else:
    print(f"No workouts over {calorieLimit} calories")
