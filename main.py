#WARNING: THIS PAGE MAY CONTAIN SPOILERS!!! - I see you're snooping around in the source code, hmm? Your sneakiness and enthusiasm is sweet, but I encourage you to go through the game and get the coordinates authentically (I'm looking at you, people who upload puzzle spoilers to Facebook groups!) Where's the fun in getting the answer straight up?
room = "menu"
tott = "none"
useTott = "no"
nuts = 3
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
            print("~~~~")
            print("Invalid command. Please try again")

    #Credits
    if room == "credits":
        print("~~~~")
        print("Credits:")
        print("Game made by: Dragonhawk12/TeamWowza2023")
        print("Build upon from: Hack Club's Folktale (https://folktale.hackclub.com/). Made for Hack Club's Voyage (https://voyage.hackclub.com/).")
        print("Playtested by: XXXX")

        answer = input("Type 'menu' to go back to the menu: ")

        if answer == "menu" or answer == "Menu":
            room = "menu"
        else:
            print("~~~~")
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
        print("Terminology:")
        print("Logbook: A physical record of everyone who has found a geocache.")
        print("TOTT (Tool of the trade): an acronym for any of the tools that someone might use to search for, retrieve, find, or log a geocache.")
        print("Beacon: Obvious hiding spots for a geocache near ground zero.")
        print("Ground zero: The point where your GPS device shows that you have reached the geocache location.")
        print("")
        print("Possible commands: 'Menu' to go back to the menu.")

        answer = input("Enter command: ")

        if answer == "menu" or answer == "Menu":
            room = "menu"
        else:
            print("~~~~")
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
            print('~~~~')
            print("Invalid command")

    #Car
    if room == "car":
        print("~~~~")
        print("You walked back to your car. In the trunk are various TOTTs (Tools of the trade). Your options are a magnet attached to a string, a long-grabby tool, and a 16oz water bottle. You may choose one TOTT to bring with you.")
        print("")
        print("Possible directions are back to the trail.")
        print("Possible commands: 'Take magnet' to choose the magnet, 'Take grabber' to choose the grabber, 'Take water bottle' to choose the water bottle, and 'Walk back' to move back to the trail.")
        print("")

        answer = input("Enter command: ")
            
        if answer == "Take magnet" or answer == "Take Magnet" or answer == "take magnet":
            print("~~~~")
            print("You took your magnet. This magnet can grab or hold onto anything magnetic. You  may type the action 'Use' to use this TOTT when needed.")
            tott = "magnet"
            room = "entrance"
        elif answer == "Take grabber" or answer == "Take Grabber" or answer == "take grabber":
            print("~~~~")
            print("You took your grabber. This grabber can pick up anything up to 10 feet away from you. You may type the action 'Use' to use the TOTT when needed.")
            tott = "grabber"
            room = "entrance"
        elif answer == "take water bottle" or answer == "Take Water Bottle" or answer == "Take Water bottle":
            print("~~~~")
            print("You took your watter bottle. This bottle currently holds 16 oz of water. You may type the action 'Use' to use this TOTT when needed.")
            tott = "water bottle"
            room = "entrance"
        elif answer == "walk back" or answer == "Walk back":
            print("")
            room = "entrance"
        else:
            print("~~~~")
            print("Invalid command.")

    #Path 1
    if room == "path1":
        print("~~~~")
        print("You walk down the path. The forest leers overhead as the slight chill of the wind brushes against you. The path eventually splits into a fork.")
        print("")
        print("Possible directions are left, right, or back up the trail.")
        print("Possible commands: 'Walk left' to walk left, 'Walk right' to walk right, 'Walk back' to walk back up the trail.")
        print("")
        
        answer = input("Enter command: ")

        if answer == "Walk left" or answer == "walk left":
            room = "path2"
        elif answer == "Walk right" or answer == "walk right":
            room = "path5"
        elif answer == "Walk back" or answer == "walk back":
            room = "entrance"
        else:
            print("~~~~")
            print("Invalid command")

    #Path 2
    if room == "path2":
        print("~~~~")
        print("You walk left as the path slopes downwards. You can hear an owl hoot in the distance. The path eventually splits into another fork.")
        print("")
        print("Possible directions are left, right, and back up the trail.")
        print("Possible commands: 'Walk left' to walk left, 'Walk right' to walk right, 'Walk back' to walk back up the trail.")
        print("")

        answer = input("Enter command: ")

        if answer == "Walk left" or answer == "walk left":
            room = "path3"
        elif answer == "Walk right" or answer == "walk right":
            room = "path4"
        elif answer == "Walk back" or answer == "walk back":
            room = "path1"
        else:
            print("~~~~")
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
            room = "cache2Base"
        elif answer == "Walk back" or answer == "walk backw":
            room = "path2"
        else:
            print("~~~~")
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
            room = "cache3Base"
        elif answer == "Walk right" or answer == "walk right": 
            room = "cache4Base"
        elif answer == "Walk back" or answer == 'walk back':
            room = "path2"
        else:
            print("~~~~")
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
            print("~~~~")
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
            room = "cache5Base"
        elif answer == "Walk right" or answer == "walk right":
            room = "cache6Base"
        else: 
            print("~~~~")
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
            room = "cache7Base"
        elif answer == "Walk right" or answer == "walk right":
            room = "cache8Base"
        else:   
            print("~~~~")    
            print("Invalid command.")

    #Caches

    #Cache1
    #Cache 1 Base
    if room == "cache1Base":
        print("~~~~")
        print("You continue to ground zero of a geocache. You spot a fake birdhouse.")
        print("")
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
            print("~~~~")
            print("Invalid command.")

    #Cache 1 Inspect
        
    if room == "cache1Inspect":
        print("~~~~")
        print("You inspect the birdhouse. The birdhouse is painted blue with a drawing of a beach on the front door. There is a PVC pipe going through the top. The door to access the inside of the birdhouse is locked with a padlock. The padlock requires a 3 digit combination code.")
        print("Possible commands: 'Inspect pipe' to inspect the PVC pipe, 'Input code' to input a combonation into the padlock, 'Walk back' to walk back up the trail.")
        if useTott == "yes":
            print("New command: 'Use TOTT' to use your avalible TOTT")
        print("")
   
        answer = input("Enter command: ")

        #Cache 1 Inspect Pipe 
        if answer == 'inspect pipe' or answer == "Inspect pipe":
            useTott = "yes"
            print("~~~~")
            print("You spot something inside the pipe. You may be able to take it out somehow if you have the right TOTT.")
            print("New command: 'Use TOTT' to use a TOTT")
            print("")

            answer = input("Type 'Continue' to continue: ")

            if answer == "Continue" or answer == "continue":
                room = "cache1Inspect"
            else: 
                print("~~~~")
                print("Invalid command.")
        
        elif answer == "input code":
            room = "cache1Padlock"

        elif answer == "walk back" or answer == "Walk back":
            room = "path3"

        elif tott == "water bottle" and answer == "Use TOTT" or tott == "water bottle" and answer == "Use Tott" or tott == "water bottle" and answer == "use tott":
            print("~~~~")
            print("You pour the water into the PVC pipe. As you do, the object at the bottom slowly rises up. As it reaches the top, you can see the code '276' ettched onto it.")

        elif tott == "grabber" and answer == "Use TOTT" or tott == "grabber" and answer == "Use Tott" or tott == "grabber" and answer == "use tott":
            print("~~~~")
            print("You attempt to use the grabber, but it is too large to fit into the PVC pipe. Try a different TOTT.")
        
        elif tott == "magnet" and answer == "Use TOTT" or tott == "magnet" and answer == "Use Tott" or tott == "magnet" and answer == "use tott":
            print("~~~~")
            print("You attempt to use the magnet to fish the object out of the PVC pipe. Unfortunately, the object does not seem to be magnetic. Try a different TOTT.")

        elif tott == "none" and answer == "Use TOTT" or tott == "none" and answer == "Use Tott" or tott == "none" and answer == "use tott":
            print("~~~~")
            print("You don't have a TOTT!")
            
        else:
            print("~~~~")
            print("Invalid command")


    #Cache 1 Padlock
    if room == "cache1Padlock":
        print("~~~~")
        print("Input 3 digit code with no spaces into the padlock (Example: 123) or 'Back' to go back.")
        print("")
        answer = input("Enter command: ")
                
        if answer == "276":
            print("~~~~")
            print("You input the correct code and you open the cache. You sign your name in the logbook and notice the number 'X' written on the back of the birdhouse (A=X).")
            print("That concludes your geocaching day today. Input anything to restart the day and try to find a new cache.")
            print("")
            answer = input("Enter command: ")

            if answer == "restart" or answer == "Restart":
                useTott = "no"
                tott = "none"
                room = "entrance"
            else:
                useTott = "no"
                tott = "none"
                room = "entrance"
        
        elif answer == "Back" or answer == "back":
            room = "cache1Inspect"
        else:
            print("Wrong combonation! Try again!.")

    #Cache 2
    #Cache 2 Base
    if room == "cache2Base":
        print("~~~~")
        print("You arrive at ground zero. Obvious beacons are a tree, bush, and fallen log.")
        print("")
        print("Possible commands: 'Inspect tree' to inspect the tree, 'Inspect bush' to inspect the bush, 'Inspect log' to inspect the fallen log, 'Walk back' to walk back up the trail.")
        print("")

        answer = input("Enter command: ")

        if answer == 'Inspect tree' or answer == "inspect tree":
            room = "cache2Tree"

        elif answer == "Inspect log" or answer == "inspect log":
            room = "cache2Log"
        
        elif answer == "Walk back" or answer == "walk back":
            room = "path3"

        elif answer == "Inspect bush" or answer == "inspect bush":
            room = "cache2Ammo"

        else:
            print("~~~~")
            print("Invalid command.")
    
    #Cache 2 Tree
    if room == "cache2Tree":
        print("~~~~")
        print("You inspect the tree and find a camoflauged pill bottle.")
        print("")
        print("Possible commands: 'Open bottle' to open the pill bottle.")
        print("")
        answer = input('Enter command: ')

        if answer == "Open bottle" or answer == 'open bottle':
            print("~~~~")
            print("You open the pill bottle. Inside is a slip of paper that reads 'Decoy cache! Sorry! Keep looking!")
            print("")
            print("Possible commands: 'Back' to go back to ground zero")
            print("")

            answer = input('Enter command: ')
            if answer == 'back' or answer == "Back":
                room = "cache2Base"
            else: 
                print("~~~~")
                print("Invalid command.")
        else:
            print("~~~~")
            print("Invalid command.")

    #Cache 2 Log
    if room == "cache2Log":
        print("~~~~")
        print("You inspect the fallen log and find a small tupperware container.")
        print("")
        print("Possible commands: 'Open Tupperware' to open the tupperware container.")
        print("")

        answer = input("Enter command: ")
        if answer == 'Open tupperware' or answer == 'open tupperware':
            print("~~~~")
            print("You open the tupperware container. Inside is a slip of paper that reads 'Decoy cache! Sorry! Keep looking!'. Another cacher wrote their name on the piece of paper. Their find obviously does not count.")
            print("")
            print("Possible commands: 'Back' to go back to ground zero.")
            print("")

            answer = input("Enter command: ")
            if answer == 'Back' or answer == 'back':
                room = "cache2Base"

            else:
                print("~~~~")
                print("Invalid command.")     
        else:
            print("~~~~")
            print("Invalid command.")    
            
    
    #Cache 2 Ammo Can
    if room == "cache2Ammo":
        print("~~~~")
        print("You inspect the bush and find an ammo can.")
        print("")
        print("Possible commands: 'Open can' to open the ammo can.")
        print("")

        answer = input("Enter command: ")

        if answer == 'Open can' or answer == 'open can':
            print("~~~~")
            print("You open the ammo can to see a logbook and a variety of swag! You sign in your name, and on the front cover of the logbook, you see the number 'X' (B=X).")
            print("That concludes your geocaching day today. Input anything to restart the day and try to find a new cache.")

            answer = input("Enter command: ")
            if answer == "Restart" or "restart":
                useTott = "no"
                tott = "none"
                room = "entrance"

            else:
                usetTott = "no"
                tott = "none"
                room = "entrance"

        else:
            print("~~~~")
            print("Invalid command.")

    #Cache 3
    #Cache 3 Base                
    if room == "cache3Base":
        print("~~~~")
        print("You arrive at ground zero. Obvious beacons are a fallen log, a stump, and a bush.")
        print("")
        print("Possible commands: 'Inspect log' to inspect the fallen log, 'Inspect stump' to inspect the stump, 'Inspect bush' to inspect the bush, 'Walk back' to walk back up the trail.")
        print("")

        answer = input("Enter command: ")

        if answer == 'Inspect log' or answer == "inspect log":
            print("~~~~")
            print("You inspect the fallen log. You find a candy wrapper, but there is nothing of interest for you.")
            print("")
            print("Input anything to continue back to ground zero.")
            print("")
            answerA = input("Enter command: ")

            if answerA == 'Back' or answerA == 'back':
                room = "cache3Base"
            else:
                room = "cache3Base"
 
        elif answer == 'Inspect stump' or answer == "inspect stump":
            print("~~~~")
            print("You inspect the stump. You find nothing of interest.")
            print("")
            print("Input anything to continue.")
            print("")

            answer = input("Enter command: ")
            if answer == "americanizedbeef":
                room = 'cache3Base'
            else:
                room = "cache3Base"

        elif answer == "walk back" or answer == 'Walk back':
            room = "path4"

        elif answer == "Inspect bush" or answer == "inspect bush":
            room = "cache3Box"

        else:
            print("~~~~")
            print("Invalid command.")

    #Cache 3 Box
    if room == "cache3Box":
        print("~~~~")
        print("You inspect the bush. You find a wooden box with a small LED screen, a small keyboard, and a button labed 'turn on'.")
        print("")
        print("Possible commands: 'Push button' to turn the cache on, 'Walk back' to walk back up the path.")
        print("")

        answer = input("Enter command: ")
        if answer == 'Walk back' or answer == "walk back":
            room = "cache3Base"

        elif answer == "Push button" or answer == "push button":
            room = "cache3Screen"

        else:
            print("~~~~")
            print("Invalid command.")

    if room == "cache3Screen":
        print("~~~~")
        print("The cache lights up as the screen displays the following:")
        print("Unscramble the following word to open the cache:")
        print("FABLUFO")
        print("")
        print("Possible commands: Input the unscrambled word.")
        print("")

        answer = input("Enter command: ")
            
        if answer == "Buffalo" or answer == "buffalo":
            print("~~~~")
            print("You input the correct answer, and the cache's lid unlatches. You open the cache to a logbook and a couple pieces of swag. You sign in, and the screen displays the number 'X' (C=X)")
            print("That concludes your geocaching day today. Input anything to restart the day and try to find a new cache.")
            print("")

            answer = input("Enter command: ")

            if answer == "restart" or answer == "Restart":
                useTott = "no"
                tott = "none"
                room = "entrance"
            else:
                useTott = "no"
                tott = "none"
                room = "entrance"

        else: 
            print("~~~~")
            print("Wrong answer! Try again!")

    #Cache 4
    #Cache 4 Base
    if room == "cache4Base":
        print("~~~~")
        print("You arrive at ground zero. Obvious beacons are an oak tree, a birch tree, and a stump.")
        print("")
        print("Possible commands: 'Inspect oak tree' to inspect the oak tree, 'Inspect birch tree' to inspect the birch tree, 'Inspect stump' to inspect the stump, 'Walk back' to walk back up the trail.")
        print("")
        answer = input("Enter command: ")

        if answer == "Walk back" or answer == "walk back":
            room = "path4"
        elif answer == "Inspect oak tree" or answer == "inspect oak tree":
            room = "cache4Tree"
        elif answer == "Inspect birch tree" or answer == "inspect birch tree":
            print("~~~~")
            print("You inspect the birch tree. You don't find anything of interest.")
            print("")
            print("Input anything to go back to ground zero.")
            print("")

            answer = input("Enter command: ")

            if answer == "Hack Club is goated":
                room = "cache4Base"
            else:
                room = "cache4Base"

        elif answer == "inspect stump" or answer == "Inspect stump":
            print("~~~~")
            print("You inspect the stump. You find a doodle of a dinosaur carved onto the stump, but there is nothing else of interest here.")
            print("")
            print("Input anything to go back to ground zero.")
            print("")

            answer = input("Enter command: ")
            if answer == "Silly answer":
                room = "cache4Base"
            else:
                room = "cache4Base"

        else:
            print("~~~~")
            print("Invalid command")

    #Cache 4 Tree
    if room == "cache4Tree":
        print("~~~~")
        print("You inspect the tree. Upon looking up, you spot a pill bottle hanging what looks to be 10 feet up a tree. You may be able to use a TOTT to get it out of the tree.")
        print("")
        print("Possible commands: 'Use TOTT' to use a TOTT, 'Walk back' to walk back up the trail.")

        answer = input("Enter command: ")

        if answer == "Use TOTT" and tott == "magnet" or answer == "Use Tott" and tott == "magnet" or answer == "use tott" and tott == "magnet":
            print("~~~~")
            print("You attempt to use the magnet, but it doesn't reach the cache.")
        
        elif answer == "Use TOTT" and tott == "water bottle" or answer == "Use Tott" and tott == "water bottle" or answer == "use tott" and tott == "water bottle":
            print("~~~~")
            print("You attempt to use the water bottle. You pour water on the ground. It doesn't help. What did you think was going to happen?")

        elif answer == "Use TOTT" and tott == "grabber" or answer == "Use Tott" and tott == "grabber" or answer == "use tott" and tott == "grabber":
            print("~~~~")
            print("You attempt to use the grabber. The grabber reaches the cache and you pull it down. You open the cache, sign your name in the logsheet, and you notice the number 'X' written on the sheet (D=X)")
            print("That concludes your geocaching day today. Input anything to restart the day and try to find a new cache.")
            print("")
            answer = input("Enter command: ")

            if answer == "Woopie":
                useTott = "no"
                tott = "none"
                room = "entrance"
            
            else: 
                useTott = "no"
                tott = "none"
                room = "entrance"
        
        elif answer == "Use TOTT" and tott == "none" or answer == "Use Tott" and tott == "none" or answer == "use tott" and tott == "none":
            print("~~~~")
            print("You don't have a TOTT!")

        elif answer == "Walk back" or answer == "walk back":
            room = "path4"

        else:
            print("~~~~")
            print("Invalid command")

    #Cache 5
    #Cache 5 Base
    if room == "cache5Base":
        print("~~~~")
        print("You arrive at ground zero. Obvious beacons are a tree, a fence, and a signpost.")
        print("")
        print("Possible Commands: 'Inspect tree' to inspect the tree, 'Inspect fence' to inspect the fence, 'Inspect signpost' to inspect the signpost, 'Walk back' to walk back up the trail.")
        print("")

        answer = input("Enter command: ")

        if answer == "Inspect tree" or answer == "inspect tree":
            print("~~~~")
            print("You inspect the tree. You find nothing of interest.")
            print("")
            print("Input anything to go back to ground zero.")
            print("")

            answer = input("Enter command: ")

            if answer == "res":
                room = "cache5Base"
            else:
                room = "cache5Base"

        elif answer == "Inspect fence" or answer == "inspect fence":
            print("~~~~")
            print("You inspect the fence. You find nothing of interest.")
            print("")
            print("Input anything to go back to ground zero.")
            print("")

            answer = input("Enter command: ")

            if answer == "Michael Vsauce":
                room = "cache5Base"
            else:
                room = "cache5Base"
        
        elif answer == "Inspect signpost" or answer == "inspect signpost":
            room = "cache5Sign"
            

        elif answer == "walk back" or answer == "Walk back":
            room = "path6"
        
        else:
            print("~~~~~")
            print("Invalid command: ")

    #Cache 5 Sign
    if room == "cache5Sign":
        print("~~~~")
        print("You inspect the signpost. You peak through the hole at the top of the sign. It looks like something is down there. You may be able to retreive it with a TOTT.")
        print("")
        print("Possible commands: 'Use TOTT' to use a TOTT, 'Walk back' to walk back up the trail.")
        print("")

        answer = input("Enter command: ")

        if tott == "water bottle" and answer == "Use TOTT" or tott == "water bottle" and answer == "Use Tott" or tott == "water bottle" and answer == "use tott":
            print("~~~~")
            print("You attempt to pour water into the hole. Before the water level could rise, it drains out the bottom. Try a different TOTT.")

        elif tott == "grabber" and answer == "Use TOTT" or tott == "grabber" and answer == "Use Tott" or tott == "grabber" and answer == "use tott":
            print("~~~~")
            print("You attempt to use the grabber. The head is too large to fit into the hole. Try a different TOTT.")

        elif tott == "magnet" and answer == "Use TOTT" or tott == "magnet" and answer == "Use Tott" or tott == "magnet" and answer == "use tott":
            print("~~~~")
            print("You attempt to use the magnet. You put it into the hole, and you feel something magnetize to its end. You pull the magnet up, and the cache comes up with it. You open it and sign your name in the logbook, and you note the number 'X' on the logbook's cover (E=X)")
            print("That concludes your geocaching day today. Input anything to restart the day and try to find a new cache.")
            print("")

            answer = input("Enter command: ")
            if answer == "Restarty-Marty":
                useTott = "no"
                tott = "none"
                room = "entrance"

            else:
                useTott = "no"
                tott = "none"
                room = "entrance"

        elif tott == "none" and answer == "Use TOTT" or tott == "none" and answer == "Use Tott" or tott == "none" and answer == "use tott":
            print("~~~~")
            print("You don't have a TOTT!")

        elif answer == "walk back" or "Walk back":
            room = "path6"
        
        else:
            room = "cache5Sign"
            print("~~~~")
            print("Invalid command.")

    #Cache 6
    #Cache 6 Base
    if room == "cache6Base":
        print("~~~~")
        print("You arrive at ground zero. Obvious beacons are a tree, a stump, and a bush.")
        print("")
        print("Possible commands: 'Inspect tree' to inspect the tree, 'Inspect stump' to inspect the stump, 'Inspect bush' to inspect bush, 'Walk back' to walk back up the trail.")
        print("")

        answer = input("Enter command: ")

        if answer == "Inspect tree" or answer == "inspect tree":
            print("~~~~")
            print("You inspect the tree. You find nothing of interest.")
            print("")
            print("Input anything to continue back to ground zero.")
            print("")

            answer = input("Enter command: ")

            if answer == "I":
                rooom = "cache6Base"
            else:
                room = "cache6Base"

        elif answer == "Inspect stump" or answer == "inspect stump":
            print("~~~~")
            print("You inspect the stump. You find nothing of interest.")
            print("")
            print("Input anything to go back to ground zero.")
            print("")
            answer = input("Enter command: ")

            if answer == "S":
                room = "cache6Base"
            else:
                room = "cache6Base"

        elif answer == "Inspect bush" or answer == "inspect bush":
            room = "cache6Box"

        elif answer == "Walk back" or answer == "walk back":
            room = "path6"
        else:
            print("~~~~")
            print("Invalid command.")

    #Cache 6 Box
    if room == "cache6Box":
        print("~~~~")
        print("You inspect the bush. You find a wooden box with a whole lot of nuts and bolts locking the box in place.")
        print("")
        print("Possible commands: 'Unscrew nut' to unscrew a nut, 'Walk back' to walk back up the path.")
        print("")

        answer = input("Enter command: ")
        if answer == 'Walk back' or answer == "walk back":
            room = "cache6Base"

        elif answer == "Unscrew nut" or answer == "unscrew nut":
            room = "cache6Nuts"

        else:
            print("~~~~")
            print("Invalid command.")

    #Cache 6 Nuts
    if room == "cache6Nuts":
        print('~~~~')
        print("You unscrew a nut")
        print("")
        print("Possible commands: 'Unscrew nut' to unscrew a nut. 'Walk back' to walk back.")
        print("")

        answer = input("Enter command: ")

        if answer == "Unscrew nut" or answer == "unscrew nut":
            nuts -= 1
            print("~~~~")
            print("There are " + str(nuts) + " nuts remaining.")
        elif answer == "walk back" or answer == "Walk back":
            nuts = 20
            room = "cache6Base"
        else:
            print("~~~~")
            print("Invalid command.")

    #Cache 6 Opened
    if nuts == 0:
        print("~~~~")
        print("You unscrew the last nut, and you open the box. There is a small logsheet and you sign your name in. On the logsheet is the number 'X' (F=X).")
        print("That concludes your geocaching day today. Input anything to restart the day and try to find a new cache.")
        print("")

        answer = input("Enter command: ")

        if answer == "nuts":
            nuts = 20
            useTott = "no"
            tott = "none"
            room = "entrance"

        else:
            nuts = 20
            useTott = "no"
            tott = "none"
            room = "entrance"