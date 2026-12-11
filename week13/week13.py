# ages = {"Ayşe":20,"Fatma":19,"Ali":25,"Can":39}
# print(ages.keys())
# for age in ages.keys():
#     print(age)
# print(ages["Ayşe"])
#
# ages["İsmail"] = 40
# print(ages["İsmail"])
#
# del ages["Fatma"]
# print(ages)
#
# print("Fatma" in ages)

# fruits = ["elma", "armut", "elma","cilek","kivi","muz","elma","muz"]
#
# counts = {}
# for fruit in fruits:
#     if fruit in counts:
#         counts[fruit] += 1
#     else:
#         counts[fruit] = 1
#     print(counts)

# def letterTable(text):
#     alphabet = "abcdefghjklmnoprstuvyz"
#     count = {}
#     for ch in text.lower():
#         if ch in alphabet:
#             if ch in count:
#                 count[ch] += 1
#             else:
#                 count[ch] = 1
#     for letter in sorted(count):
#         print(letter, count[letter])
# sentence = input("Enter a sentence: ")
# letterTable(sentence)

# def add_fruit(inventory, fruit, quantity = 0 ):
#     if fruit in inventory:
#         inventory[fruit] += quantity
#     else:
#         inventory[fruit] = quantity
#
# new_inventory = {}
# add_fruit(new_inventory, fruit = 'strawberries', quantity = 10)
# print(new_inventory)
#
# print("elma" in new_inventory)
# add_fruit(new_inventory, fruit = 'strawberries', quantity = 5)
# print(new_inventory)
# add_fruit(new_inventory, fruit = 'bananas')
# print(new_inventory)
#
# print(new_inventory["strawberries"])

# def translator(sentence):
#     pirate = {"sir":"matey","hotel":"flaebag inn","student":"swabbie","boy": "matey","madam": "proud beauty"
#               ,"professor":"foul blaggart","hello":"avast","students":"swabbies"}
#     result = []
#     for word in sentence.split():
#         if word in pirate:
#             result.append(pirate[word])
#         else:
#             result.append(word)
#     return "".join(result)
# print(translator("hello there student"))

# grades = {"Ayşe": [85, 92, 78], "Mehmet": [55, 61, 48],
#  "Zeynep": [90, 88, 95], "Can": [70, 65, 80]}
#
# def averages(scores):
#     total = 0
#     for score in scores:
#         total += score
#     return total/len(scores)
#
#
# def getGrade(marks):
#     if marks >= 90:
#         return "A"
#     elif marks >= 80:
#         return "B"
#     elif marks >= 70:
#         return "C"
#     elif marks >= 60:
#         return "D"
#     else:
#         return "F"
#
# def topStudent(grades):
#     best = None
#     for name in grades:
#         if best == None or averages(grades[name]) > averages(grades[best]):
#             best = name
#     return best
#
# def reportCard(grades) :
#     for name in grades:
#         avg = averages(grades[name])
#         print(name,round(avg,1),getGrade(avg))
#
# reportCard(grades)
# print("Best Grade : " + str(topStudent(grades)))

