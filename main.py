#WARNING: THIS PAGE MAY CONTAIN SPOILERS!!! - I see you're snooping around in the source code, hmm? Your sneakiness and enthusiasm is sweet, but I encourage you to go through the game and get the coordinates authentically (I'm looking at you, people who upload puzzle spoilers to Facebook groups!) Where's the fun in getting the answer straight up?
room = "menu"
tott = "none"
game_running = True

while game_running:
    #Menu
    if room == "menu":
        print("~~~~")
        print("Welcome to this crappy little geocaching-themed text adventure game! To start, please type the word 'start' to... well... start.")
        print("Possible commands: 'Start' to start, 'Credits' for credits, 'Explain' to explain what geocaching is and your goal.")

        answer = input("Type 'start' to start!: ")

        if answer == "start" or answer == "Start":
            room = "entrance"
        elif answer == "credits" or answer == "Credits":
            room = "credits"
        elif answer == "Explain" or answer == "explain":
            room = "explain"
        elif answer == "again" or answer == "Again":
            print("Ha ha, very funny")
        else:
            print("Invalid command. Please try again")

    #Credits
    if room == "credits":
        print("~~~~")
        print("Credits:")
        print("Game made by: Dragonhawk12/TeamWowza2023")
        print("Based off: Hack Club's Folktale. Made for Hack Club's Voyage")
        print("Playtested by: XXXX")

        answer = input("Type 'menu' to go back to the menu: ")

        if answer == "menu" or answer == "Menu":
            room = "menu"
        else:
            print("Invalid command.")
    
    #Explain
    if room == "explain":
        print("~~~~")
        print("What's geocaching?") 
        print("In short, it's a worldwide treasure hunting game where participants go outside to find hidden containers, known as geocaches, log their name in the cache's logbook, rehide it, and log their find online. A geocaching puzzle requires you to solve a puzzle (or in this case, play a simple game) to obtain the coordinates to the geocache.")
        print("")
        print("Your goal:")
        print("This game has 8 geocaches total. Each ending will provide you a number in the coordinates. Find all the caches, get all the numbers to the coordinates.")
        print("")
        print("Possible commands: 'Menu' to go back to the menu.")

        answer = input("Enter command: ")

        if answer == "menu" or answer == "Menu":
            room = "menu"
        else:
            print("Invalid command.")
            
    #Entrance
    if room == "entrance":
        print("~~~~")
        print("Park entrance:")
        print("What a great day for geocaching! You've planned out this geocaching day since last week, and nothing will stop you from finding caches! Problem is... you overslept... so much so it is night time. You only have time for 1 cache before the park closes. What will you do?")
        print("")
        print("Possible directions are forward along the trail or behind to your car. You have some TOTTs in your car that may be useful.")
        print("Possible commands: 'Walk forward' to walk forward along the path; 'Walk to car' to walk back to your car.")
        print("")
        answer = input("Enter command: ")

        if answer == "walk forward" or answer == "Walk forward" or answer == "Walk Forward" or answer == "walk Forward":
            room = "path1"
        elif answer == "walk to car" or answer == "Walk to car" or answer == "Walk To Car":
            room = "car"
        else:
            print("Invalid command")

    #Car
    if room == "car":
        print("~~~~")
        print("You walked back to your car. In the trunk are various TOTTs (Tools of the trade). Your options are a magnet, a long-grabby tool, and a 16oz water bottle. You may choose one TOTT to bring with you.")
        print("")
        print("Possible directions are back to the trail.")
        print("Possible commands: 'Take magnet' to choose the magnet, 'Take grabber' to choose the grabber, 'Take water bottle' to choose the water bottle, and 'Walk back' to move back to the trail.")
        print("")

        answer = input("Enter command: ")
            
        if answer == "Take magnet" or answer == "Take Magnet" or answer == "take magnet":
            print("")
            print("You took your magnet. This magnet can grab or hold onto anything magnetic. You  may type the action 'Use' to use this TOTT when needed.")
            tott = "magnet"
            room = "entrance"
        elif answer == "Take grabber" or answer == "Take Grabber" or answer == "take grabber":
            print("")
            print("You took your grabber. This grabber can pick up anything up to 10 feet away from you. You may type the action 'Use' to use the TOTT when needed.")
            tott = "grabber"
            room = "entrance"
        elif answer == "take water bottle" or answer == "Take Water Bottle" or answer == "Take Water bottle":
            print("")
            print("You took your watter bottle. This bottle currently holds 16 oz of water. You may type the action 'Use' to use this TOTT when needed.")
            tott = "water bottle"
            room = "entrance"
        elif answer == "walk back" or answer == "Walk back":
            print("")
            room = "entrance"
        else:
            print("Invalid command.")

    #Path 1
    if room == "path1":
        print("~~~~")
        print("You walk down the path. The forest leers overhead as the slight chill of the wind brushes against you. The path eventually splits into a fork.")
        print("")
        print("Possible directions are left, right, or back up the trail.")
        print("Possible commands: 'Walk left' to walk left, 'Walk right' to walk right, 'Walk back' to walk backwards.")
        print("")
        
        answer = input("Enter command: ")

        if answer == "Walk left" or answer == "walk left":
            room = "path2"
        elif answer == "Walk right" or answer == "walk right":
            room = "path5"
        elif answer == "Walk backwards" or answer == "walk backwards":
            room = "entrance"
        else:
            print("Invalid command")

    #Path 2
    if room == "path2":
        print("~~~~")
        print("You walk left as the path slopes downwards. You can hear an owl hoot in the distance. The path eventually splits into another fork.")
        print("")
        print("Possible directions are left, right, and back up the trail.")
        print("Possible commands: 'Walk left' to walk left, 'Walk right' to walk right, 'Walk backwards' to walk back up the trail.")
        print("")

        answer = input("Enter command: ")

        if answer == "Walk left" or answer == "walk left":
            room = "path3"
        elif answer == "Walk right" or answer == "walk right":
            room = "path4"
        elif answer == "Walk backwards" or answer == "walk backwards":
            room = "path1"
        else:
            print("Invalid command.")

    #Path 3
    if room == "path3":
        print("~~~~")
        print("You walk left as the sky grows dimmer. The path veers left, and ahead is a staircase going up.")
        print("")
        print("Possible directions are up the stairs, left, or back up the trail.")
        print("Possible commands: 'Walk left' to walk left, 'Climb stairs' to go up the staircase, 'Walk back' to walk back up the trail.")
        print("")

        answer = input("Enter command: ")

        if answer == "Walk left" or answer == "walk left":
            room = "cache1Base"
        elif answer == "Climb stairs" or answer == "climb stairs":
            room = "cache2"
        elif answer == "Walk backwards" or answer == "walk backwards":
            room = "path2"
        else:
            print("Invalid command.")

    #Path 4
    if room == "path4":
        print("~~~~")
        print("You walk right as the light of the creeping moon reaches above the trees. Eventually, the path splits again. On the left, the path goes uphill, and on the right, the path goes downhill.")
        print("")
        print("Possible directions are left, right, or back up the trail.")
        print("Possible commands: 'Walk left' to walk left, 'Walk right' to walk right, 'Walk back' to walk back up the trail.")
        print("")

        answer = input("Enter command: ")

        if answer == "Walk left" or answer == "walk left":
            room = "cache3"
        elif answer == "Walk right" or answer == "walk right": 
            room = "cache4"
        elif answer == "Walk back" or answer == 'walk back':
            room = "path2"
        else:
            print("Invalid command.")

    #Path 5
    if room == "path5":
        print("~~~~")
        print("You walk right as the sounds of the animals get louder over the quiet forest. Eventually, the path splits into a fork again.")
        print("")
        print("Possible directions are left, right, or back up the trail.")
        print("Possible commands: 'Walk left' to walk left, 'Walk right' to walk right, 'Walk back' to walk back up the trail.")
        print("")

        answer = input("Enter command: ")

        if answer == "Walk left" or answer == "walk left":
            room = "path6"
        elif answer == "Walk right" or answer == "walk right":
            room = "path7"
        elif answer == "Walk back" or answer == "walk back":
            room = "path1"
        else:
            print("Invalid command.")

    #Path 6
    if room == "path6":
        print("~~~~")
        print("You walk left as the path gets muddier. Eventually, the path forks again.")
        print("")
        print("Possible directions are left, right, or back up the trail.")
        print("Possible commands: 'Walk left' to walk left, 'Walk right' to walk right, 'Walk back' to walk back up the trail.")
        print("")

        answer = input("Enter command: ")

        if answer == "Walk left" or answer == "walk left":
            room = "cache5"
        elif answer == "Walk right" or answer == "walk right":
            room = "cache6"
        else: 
            print("Invalid command.")

    #Path 7
    if room == "path7":
        print("~~~~")
        print("You walk right as the path gets sandier. Eventually, the path forks again.")
        print("")
        print("Possible directions are left, right, or back up the trail.")
        print("Possible commands: 'Walk left' to walk left, 'Walk right' to walk right, 'Walk back' to walk back up the trail.")
        print("")

        answer = input("Enter command: ")

        if answer == "Walk left" or answer == "walk left":
            room = "cache7"
        elif answer == "Walk right" or answer == "walk right":
            room = "cache8"
        else:
            print("Invalid command.")

    #Caches

    #Cache1
    #Cache 1 Base
    if room == "cache1Base":
        print("~~~~")
        print("You continue to ground zero of a geocache. You spot a fake birdhouse.")
        print("")
        print("Possible directions are back up the trail.")
        print("'Inspect birdhouse' to inspect the birdhouse, 'Walk back' to walk back up the trail.")
        print("")

        answer = input("Enter command: ")

        if answer == "walk back" or answer == "Walk back":
            room = "path3"

        elif answer == "inspect birdhouse" or answer == "Inspect birdhouse" or answer == "continue":
            room = "cache1Inspect"

        elif answer == "input code" or answer == "Input code":
                room ="cache1Paclock"
        else: 
            print("Invalid command.")

    #Cache 1 Inspect
        
    if room == "cache1Inspect":
        print("~~~~")
        print("You inspect the birdhouse. The birdhouse is painted blue with a drawing of a beach on the front door. There is a PVC pipe going through the top. The door to access the inside of the birdhouse is locked with a padlock. The padlock requires a 3 digit combination code.")
        print("Possible commands: 'Inspect pipe' to inspect the PVC pipe, 'Input code' to input a combonation into the padlock, 'Walk back' to walk back up the trail.")
        print("")
        
        answer = input("Enter command: ")
        if answer == 'inspect pipe' or answer == "Inspect pipe":
            print("~~~~")
            print("You spot something inside the pipe. You may be able to take it out somehow if you have the right TOTT.")
            print("New command: 'Use TOTT' to use a TOTT")
            print("")

            answer = input("Type 'Continue' to continue: ")

            if answer == "Continue" or answer == "continue":
                room = "cache1Inspect"
            else: 
                print("Invalid command.")
        
        elif answer == "input code":
            room = "cache1Padlock"

        elif answer == "walk back" or answer == "Walk back":
            room = "path3"

        elif tott == "water bottle" and answer == "Use TOTT" or tott == "water bottle" and answer == "Use Tott" or tott == "water bottle" and answer == "use tott":
            print("Test")
        else:
            print("Invalid command")


    #Cache 1 Padlock
    if room == "cache1Padlock":
        print("~~~~")
        print("Input 3 digit code with no spaces (Example: 123) or 'Back' to go back.")
        print("")
        answer = input("Enter command: ")
                
        if answer == "276":
            print("~~~~")
            print("You input the correct code and you open the cache. You sign your name in the logbook and notice the number X written on the back of the birdhouse (A=X).")
            print("That concludes your geocaching day today. Input 'Restart' to restart the day and try to find a new cache.")
            print("")
            answer = input("Enter command: ")

            if answer == "restart" or answer == "Restart":
                room = "entrance"
            else:
                print("Invalid command.")
        
        elif answer == "Back" or answer == "back":
            room = "cache1Inspect"
        else:
            print("Wrong combonation! Try again!.")
                    
