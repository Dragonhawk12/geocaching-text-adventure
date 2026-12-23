room = "menu"
tott = "none"
game_running = True

while game_running:
    #Menu
    if room == "menu":
        print("Welcome to this crappy little text adventure game! To start, please type the word 'start' to... well... start. To see the credits, type 'credits'.")

        answer = input("Type 'start' to start!:")

        if answer == "start":
            room = "entrance"
        elif answer == "credits":
            room = "credits"
        elif answer == "again":
            print("Ha ha, very funny")
        else:
            print("Invalid command. Please try again")
    #Credits
    elif room == "credits":
        print("Credits:")
        print("Game made by: Dragonhawk12/TeamWowza2023")
        print("Based off: Hack Club's Folktale. Made for Hack Club's Voyage")

        answer = input("Type 'menu' to go back to the main menu:")

        if answer == "menu":
            room = "menu"
        else:
            print("Invalid command")

    elif room == "entrance":
        print("Park entrance:")
        print("What a great day for geocaching! You've planned out this geocaching day since last week, and nothing will stop you from geocaching! Problem is... you overslept... so much so it is night time. You only have time for 1 cache before the park closes. What will you do?")

