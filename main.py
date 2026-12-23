room = "menu"
tott = "none"
game_running = True

while game_running:
    #Menu
    if room == "menu":
        print("Welcome to this crappy little text adventure game! To start, please type the word 'start' to... well... start. To see the credits, type 'credits'.")

        answer = input("Type 'start' to start!:")

        if answer == "start" or answer == "Start":
            room = "entrance"
        elif answer == "credits" or answer == "Credits":
            room = "credits"
        elif answer == "again" or answer == "Again":
            print("Ha ha, very funny")
        else:
            print("Invalid command. Please try again")
    #Credits
    if room == "credits":
        print("")
        print("Credits:")
        print("Game made by: Dragonhawk12/TeamWowza2023")
        print("Based off: Hack Club's Folktale. Made for Hack Club's Voyage")

        answer = input("Type 'menu' to go back to the menu:")

        if answer == "menu" or answer == "Menu":
            room = "menu"
        else:
            print("Invalid command. Please try again")

    #Entrance
    if room == "entrance":
        print("")
        print("Park entrance:")
        print("What a great day for geocaching! You've planned out this geocaching day since last week, and nothing will stop you from finding caches! Problem is... you overslept... so much so it is night time. You only have time for 1 cache before the park closes. What will you do?")
        print("Possible directions are forward along the trail or behind to your car.")
        print("Possible choices: 'Walk forward' to walk forward along the path; 'Walk to car' to walk back to your car.")

        answer = input("Enter command:")

        if answer == "walk forward" or answer == "Walk forward" or answer == "Walk Forward" or answer == "walk Forward":
            room = "path1"
        elif answer == "walk to car" or answer == "Walk to car" or answer == "Walk To Car":
            room = "car"
        else:
            print("Invalid command")

    #Car
    if room == "car":
        print("")
        print("You walked back to your car. In the trunk are various TOTTs (Tools of the trade). Your options are a magnet, a long-grabby tool, and a 16oz water bottle. You may choose one TOTT to bring with you.")
        print("Possible directions are back to the trail.")
        print("Possible choices: 'Take magnet' to choose the magnet, 'Take grabber' to choose the grabber, 'Take water bottle' to choose the water bottle, and 'Walk back' to move back to the trail.")

        answer = input("Enter command:")
            
        if answer == "Take magnet" or answer == "Take Magnet" or answer == "take magnet":
            print("")
            print("You took your magnet. This magnet can grab or hold onto anything magnetic.")
            tott = "magnet"
            room = "entrance"
        elif answer == "Take grabber" or answer == "Take Grabber" or answer == "take grabber":
            print("")
            print("You took your grabber. This grabber can pick up anything 10 feet away from you.")
            tott = "grabber"
            room = "entrance"
        elif answer == "take water bottle" or answer == "Take Water Bottle" or answer == "Take Water bottle":
            print("")
            print("You took your watter bottle. This bottle currently holds 16 oz of water.")
            tott = "water bottle"
            room = "entrance"
        elif answer == "walk back" or answer == "Walk back":
            print("")
            room = "entrance"
        else:
            print("Invalid command.")