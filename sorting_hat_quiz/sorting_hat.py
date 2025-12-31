gryffindor = 0
ravenclaw = 0
hufflepuff = 0
slytherin = 0


print("Q1) Do you like Dawn or Dusk?")
print("1) Dawn")
print("2) Dusk")


answer = int(input("Your choice: "))


if answer == 1:
   gryffindor += 1
   ravenclaw += 1
elif answer == 2:
   hufflepuff += 1
   slytherin += 1
else:
   print("Wrong input.")


print("02)  When I’m dead, I want people to remember me as: ")
print("1) The Good")
print("2 The Great")
print("3) The Wise")
print("4) The Bold")


answer = int(input("Your choice: "))


if answer == 1:
 hufflepuff += 2
elif answer == 2:
 slytherin += 2
elif answer == 3:
 ravenclaw += 2
elif answer == 4:
 gryffindor += 2
else:
 print('wrong input')


print("3) Which kind of instrument most pleases your ear?")
print("1) The Violin")
print("2) The Trumpet")
print("3) The Piano")
print("4) The Drum")


answer = int(input("Your choice: "))


if answer == 1:
 slytherin += 4
elif answer == 2:
 hufflepuff += 4
elif answer == 3:
 ravenclaw += 4
elif answer == 4:
 gryffindor += 4


else:
 print("wrong input")


print("\n🏆 Final Scores:")
print("Gryffindor:", gryffindor)
print("Ravenclaw:", ravenclaw)
print("Hufflepuff:", hufflepuff)
print("Slytherin:", slytherin)



