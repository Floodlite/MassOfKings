#Replit used mainly to code the project (with usage of auto-complete suggestions)
#CodeHS used to hold a backup for the project, record the video, and take screenshots

import random
import time


##PROMPTS
def continue_prompt(button):
    while (True):
        lineBreak()
        playerInput = input("[Enter '" + button + "' to continue] ")
        if (playerInput == button or playerInput == "uuddlrlrbastart"):
            break
    lineBreak() 


def introspectionPrompt(button):
    while (True):
        lineBreak()
        playerInput = input(button + " [Enter the message] ")
        if (playerInput == button or playerInput == "uuddlrlrbastart"):
            break
    lineBreak()


def special_prompt(button, action):
    global hp
    while (True):
        lineBreak()
        playerInput = input("[Enter '" + button + "' to " + action + "] ")
        if (playerInput == button or playerInput == "uuddlrlrbastart"):
            break
        else:
            hp -= 1
            hurtList = [
                "Ow!", "Ouch!", "Yikes!", "Oof!"
                "Eugh!"
                "Ack!", "Oops!", "Womp. Womp.", "Damnation."
            ]
            randomItem = random.randint(0, len(hurtList) - 1)
            print(hurtList[randomItem])
            print("-1 HP: " + str(hp))
        if (hp <= 0):
            print("You ran out of health.")
            print("Game over! You lose.")
            quit()
            #if(hp<=-20):
            #    print("Stop trying to input things, you died!")
    lineBreak()


def demoComplete():
    print("====")
    print("To be continued...")
    print("$$$$")
    print("DEMO COMPLETE!")
    print("$$$$")


##PROMPTS


##LINE BREAKS
def underscores():
    print("______")


def lineBreak():
    print("====")


def asterisksLine():
    print("****")


def tildeLine():
    print("~~~~")


def plusLine():
    print("++++")


def achieveLine(achieveName, achieveDesc):
    print("<><><><><>")
    print("Achievement Unlocked!: " + achieveName)
    print(achieveDesc)
    print("<><><><><>")


##LINE BREAKS


##COMMANDS
def playerCommandsList():
    asterisksLine()
    print("y/n: answer prompts")
    print("s: scrounge for items")
    print("t: travel to places")
    #print("c: engage combat")
    #print("u: use items")
    print("i: investigate your inventory")
    if (inventoryDict["holdTorch"]["access"]):
        print("f: Fire up your torch")
    print("l: look at this list again")
    asterisksLine()


def viewInventory():
    global inventoryDict
    asterisksLine()
    for item in inventoryDict:
        if (inventoryDict[item]["access"]):
            print(inventoryDict[item]["name"])
    asterisksLine()


##COMMANDS


##OTHER
def loseHealth():
    global hp
    hp -= 1
    print("Ouch! -1 HP: " + str(hp))
    if (hp <= 3):
        print("Dude, just stop trying already!")
    if (hp <= 0):
        print("You ran out of health.")
        print("Game over! You lose.")
        quit()
    #if(hp<=-20):
    #print("Stop trying to input things, you died!")


def loseHealthRat():
    global hp
    hp -= 1
    print("Ouch! -1 HP: " + str(hp))
    if (hp <= 3):
        print("Dude, just stop trying already!")
    if (hp <= 0):
        achieveLine("Death% Speedrun", "Die to a rat and you die to yourself")
        print("XXXX")
        print("You ran out of health.")
        print("Game over! You lose.")
        quit()


def addInventory(itemName, item):
    global inventoryDict
    print("Added to inventory: " + itemName)
    inventoryDict[item]["access"] = True
    #Example: inventoryDict["holdBrick"]["access"] = True


def enemyBattle(playerHP, enemyHP, combatStartHeal, refreshTurns,
                combatEndHeal, attackList, enemyName):
    global inventoryDict
    global hp
    global xp
    global hardMode
    armorActive = False
    if (inventoryDict["holdArmor"]["access"]):
        armorActive = True
    print(str(name.upper()) + " VS " + enemyName.upper())

    plusLine()
    if (inventoryDict["holdArmor"]["access"]):
        combatStartHeal += 2
    hp += combatStartHeal
    print("+" + str(combatStartHeal) + " HP: " + str(hp))
    plusLine()

    while (enemyHP > 0.0):
        print("Enemy Health: " + str(enemyHP))

        for item in cooldownDict:
            cooldownDict[item] = False
        asterisksLine()
        print("Weapons refreshed!")
        asterisksLine()
        for i in range(refreshTurns):
            while (True):
                playerInput = input(
                    "What is your next move? [Enter i to inspect your inventory, or 'a' to prepare to attack!] "
                )
                if (playerInput == "i"):
                    viewInventory()
                if (playerInput == "a"):
                    playerInput2 = input("What will you attack with? ")
                    aDamage = attackDamage(playerInput2, enemyHP)
                    if (aDamage == "null"):
                        print("Wrong input. Turn skipped.")
                        break
                    if (aDamage == "cooldown"):
                        continue
                    if (inventoryDict["holdArmor"]["access"]):
                        aDamage += 1
                    enemyHP -= aDamage
                    print("Enemy HP: " + str(enemyHP))
                    break
            if (inventoryDict["holdRatFriend"]["access"]):
                print("Your Rat Friend attacks, dealing 0.5 damage!")
                enemyHP -= 0.5
                print("Enemy HP: " + str(enemyHP))
            lineBreak()
            if (enemyHP <= 0.0):
                print("You defeated the " + enemyName)
                plusLine()
                print("+" + str(combatEndHeal) + " HP: " + str(hp))
                plusLine()
                xp += 2
                hp += combatEndHeal
                break
            lineBreak()
            randomDamage = attackList[random.randint(0, len(attackList) - 1)]
            if (inventoryDict["holdArmor"]["access"]):
                randomDamage -= 0.5
            print("The " + enemyName + " attacks, dealing " +
                  str(randomDamage) + " damage")
            hp -= randomDamage
            if (hp <= 0 and armorActive):
                hp += 5
                print(
                    "The armor absorbs the fatal blow, and you are left with "
                    + str(hp) + " HP.")
            if (hp <= 0 and not armorActive):
                print("You ran out of health.")
                print("Game over! You lose.")
                print("XXXX")
                while (True):
                    finalDecision = input("Reload combat? (y/n) ")
                    if (finalDecision == "y"):
                        if (enemyName == "Skeleton Guard"):
                            hp = 10
                            enemyBattle(
                                hp, 8.0, 2.0, 2, 3.0,
                                [1.0, 1.0, 1.0, 1.0, 1.0, 2.0, 2.0, 2.0, 3.0],
                                "Skeleton Guard")
                        elif (enemyName == "Angry Bricks"):
                            hp = 15
                            enemyBattle(
                                hp, 16.0, 3.5, 2, 6.0,
                                [1.0, 2.0, 2.0, 2.2, 2.0, 2.4, 2.4, 2.4, 3.6],
                                "Angry Bricks")
                        elif (enemyName == "Specter"):
                            hp = 17
                            enemyBattle(
                                hp, 27.0, 4.5, 4, 6.0,
                                [1.0, 1.0, 1.1, 1.1, 1.1, 1.5, 1.5, 2.0, 5.0],
                                "Specter")
                        elif (enemyName == "Forest Creature"):
                            hp = 20
                            enemyBattle(
                                hp, 20.0, 6.0, 3, 7.0,
                                [1.0, 1.5, 1.5, 1.5, 2.0, 2.0, 2.5, 4.0, 6.5],
                                "Forest Creature")

                        elif (enemyName == "Mass of Kings"):
                            hp = 24
                            enemyBattle(
                                hp, 40.0, 16.0, 3, 6.0,
                                [2.0, 2.5, 3.0, 3.5, 4.0, 4.0, 5.0, 6.0, 8.0],
                                "Mass of Kings")

                    elif (finalDecision == "n"):
                        quit()
            hurtMessage()
            print("Your HP: " + str(hp))
            lineBreak()


def attackDamage(playerInput, enemyHP):
    global inventoryDict
    global cooldownDict
    global hp
    #return 3.0
    if (playerInput == "Pocketknife"
            and inventoryDict["holdPocketknife"]["access"]):
        attackMessage(1.0, "Pocketknife")
        return 1.0
    if (playerInput == "Stone Brick" and inventoryDict["holdBrick"]["access"]
            and not cooldownDict["brickCooldown"]):
        attackMessage(2.5, "Stone Brick")
        cooldownDict["brickCooldown"] = True
        return 2.5
    if (playerInput == "Stone Brick" and inventoryDict["holdBrick"]["access"]
            and cooldownDict["brickCooldown"]):
        print("Your Stone Brick is on cooldown.")
        return "cooldown"
    if (playerInput == "Main Door Key"
            and inventoryDict["holdMainDoorKey"]["access"]
            and not cooldownDict["mainDoorKeyCooldown"]):
        attackMessage(1.1, "Main Door Key")
        cooldownDict["mainDoorKeyCooldown"] = True
        return 1.1
    if (playerInput == "Main Door Key"
            and inventoryDict["holdMainDoorKey"]["access"]
            and cooldownDict["mainDoorKeyCooldown"]):
        print("Your Main Door Key is on cooldown.")
        return "cooldown"
    if (playerInput == "Armory Key"
            and inventoryDict["holdMainDoorKey"]["access"]
            and not cooldownDict["armoryKeyCooldown"]):
        if (hp > 3):
            attackMessage(1.0, "Armory Key")
            cooldownDict["armoryKeyCooldown"] = True
            return 1.0
        elif (hp <= 3):
            attackMessage(5.0, "Armory Key [CRITICAL]")
            cooldownDict["armoryKeyCooldown"] = True
            return 5.0
    if (playerInput == "Armory Key"
            and inventoryDict["holdArmoryKey"]["access"]
            and cooldownDict["armoryKeyCooldown"]):
        print("Your Armory Key is on cooldown.")
        return "cooldown"
    if (playerInput == "Crowbar" and inventoryDict["holdCrowbar"]["access"]
            and not cooldownDict["crowbarCooldown"]):
        attackMessage(1.5, "Crowbar")
        cooldownDict["crowbarCooldown"] = True
        return 1.5
    if (playerInput == "Crowbar" and inventoryDict["holdCrowbar"]["access"]
            and cooldownDict["crowbarCooldown"]):
        print("Your Crowbar is on cooldown.")
        return "cooldown"
    if (playerInput == "Rat Snack" and inventoryDict["holdRatSnack"]["access"]
            and not cooldownDict["snackCooldown"]):
        attackMessage(1.1, "Rat Snack")
        cooldownDict["snackCooldown"] = True
        return 1.1
    if (playerInput == "Rat Snack" and inventoryDict["holdRatSnack"]["access"]
            and cooldownDict["snackCooldown"]):
        print("Your Rat Snack is on cooldown.")
        return "cooldown"
    if (playerInput == "Skull" and inventoryDict["holdSkull"]["access"]
            and not cooldownDict["skullCooldown"]):
        attackMessage(2.0, "Skull")
        cooldownDict["skullCooldown"] = True
        return 2.0
    if (playerInput == "Skull" and inventoryDict["holdSkull"]["access"]
            and cooldownDict["skullCooldown"]):
        print("Your Skull is on cooldown.")
        return "cooldown"
    if (playerInput == "Torch" and inventoryDict["holdTorch"]["access"]
            and not cooldownDict["torchCooldown"]):
        attackMessage(0.5 + 0.75 * xp, "Torch")
        cooldownDict["torchCooldown"] = True
        return 0.5 + 0.75 * xp
    if (playerInput == "Torch" and inventoryDict["holdTorch"]["access"]
            and cooldownDict["torchCooldown"]):
        print("Your Torch is on cooldown.")
        return "cooldown"
    if (playerInput == "Busted Dagger"
            and inventoryDict["holdBustedDagger"]["access"]
            and not cooldownDict["torchCooldown"]):
        attackMessage(2.0, "Busted Dagger")
        cooldownDict["bustedCooldown"] = True
        return 2.0
    if (playerInput == "Busted Dagger"
            and inventoryDict["holdBustedDagger"]["access"]
            and cooldownDict["bustedCooldown"]):
        print("Your Busted Dagger is on cooldown.")
        return "cooldown"
    if (playerInput == "Pristine Dagger"
            and inventoryDict["holdPristineDagger"]["access"]
            and not cooldownDict["pristineCooldown"]):
        attackMessage(3.0, "Pristine Dagger")
        cooldownDict["pristineCooldown"] = True
        return 3.0
    if (playerInput == "Pristine Dagger"
            and inventoryDict["holdPristineDagger"]["access"]
            and cooldownDict["pristineCooldown"]):
        print("Your Pristine Dagger is on cooldown.")
        return "cooldown"
    if (playerInput == "Empty Bottle of Water"
            and inventoryDict["holdEmptyBottle"]["access"]
            and not cooldownDict["emptyCooldown"]):
        attackMessage(1.05, "Empty Bottle or Water")
        cooldownDict["emptyCooldown"] = True
        return 1.05
    if (playerInput == "Empty Bottle of Water"
            and inventoryDict["holdEmptyBottle"]["access"]
            and cooldownDict["emptyCooldown"]):
        print("Your Empty Bottle of Water is on cooldown.")
        return "cooldown"
    if (playerInput == "Bottle of Water"
            and inventoryDict["holdBottle"]["access"]
            and not cooldownDict["bottleCooldown"]):
        asterisksLine()
        print("All weapons refreshed!")
        asterisksLine()
        print("----")
        plusLine()
        print("+1 HP: " + str(hp))
        plusLine()
        for item in cooldownDict:
            cooldownDict[item] = False
        cooldownDict["bottleCooldown"] = True
        return 0.0
    if (playerInput == "Bottle of Water"
            and inventoryDict["holdBottle"]["access"]
            and cooldownDict["bottleCooldown"]):
        print("Your Bottle of Water is on cooldown.")
        return "cooldown"
    if (playerInput == "Broken Shard"
            and inventoryDict["holdBrokenShard"]["access"]
            and not cooldownDict["brokenCooldown"]):
        attackMessage(5.0, "Broken Shard")
        cooldownDict["brokenCooldown"] = True
        if (hp > 5):
            loseHealth()
        print("XXXX")
        if (hp > 2):
            print("The shard digs into your flesh")
        elif (hp <= 2):
            print("The pain of your past still hurts you.")
        loseHealth()
        print("XXXX")
        return 5.0
    if (playerInput == "Broken Shard"
            and inventoryDict["holdBrokenShard"]["access"]
            and cooldownDict["brokenCooldown"]):
        print("Your Broken Shard is on cooldown.")
        return "cooldown"
    if (playerInput == "Lawn Orb" and inventoryDict["holdLawnOrb"]["access"]
            and not cooldownDict["orbCooldown"]):
        attackMessage(5.0, "Lawn Orb")
        print("You exert yourself trying to crush your enemy with the orb.")
        asterisksLine()
        print("All weapons on cooldown!")
        asterisksLine()
        for item in cooldownDict:
            cooldownDict[item] = True
        return 5.0
    if (playerInput == "Vine Cutters"
            and inventoryDict["holdVineCutters"]["access"]
            and not cooldownDict["cuttersCooldown"]):
        attackMessage(2.7, "Vine Cutters")
        cooldownDict["cuttersCooldown"] = True
        return 2.7
    if (playerInput == "Vine Cutters"
            and inventoryDict["holdVineCutters"]["access"]
            and cooldownDict["cuttersCooldown"]):
        print("Your Vine Cutters are on cooldown.")
        return "cooldown"
    if (((playerInput == "Firewood 1" or playerInput == "Firewood 2")
         or playerInput == "Firewood 3") and
        (inventoryDict["wood1"]["access"] or inventoryDict["wood2"]["access"])
            or inventoryDict["wood3"]["access"]
            and not cooldownDict["woodCooldown"]):
        woodDamage = 0.0
        if (inventoryDict["wood1"]["access"]):
            woodDamage += 1.0
        if (inventoryDict["wood2"]["access"]):
            woodDamage += 1.0
        if (inventoryDict["wood3"]["access"]):
            woodDamage += 1.0
        attackMessage(woodDamage, "Firewood")
        cooldownDict["woodCooldown"] = True
        return woodDamage
    if (((playerInput == "Firewood 1" or playerInput == "Firewood 2")
         or playerInput == "Firewood 3") and
        (inventoryDict["wood1"]["access"] or inventoryDict["wood2"]["access"])
            or inventoryDict["wood3"]["access"]
            and cooldownDict["woodCooldown"]):
        print("Your Firewood is cooldown.")
        return "cooldown"
    if (playerInput == "Specteral Gemstone" or playerInput == "Flower"
            or playerInput == "Final Armor"):
        print("You cannot use this to attack.")
        return "cooldown"

    else:
        return "null"


def attackMessage(dmg, item):
    attackList = [
        "Wham!", "Pow!", "Bam!", "Boom!", "Hi-yah!", "Yee-haw!", "Take that!",
        "En garde!", "Wombo-combo!"
    ]
    lineBreak()
    print(attackList[random.randint(0, len(attackList) - 1)])
    print("You attack with your " + item + ", dealing " + str(dmg) +
          " damage.")


def hurtMessage():
    hurtList = [
        "Ow!", "Ouch!", "Yikes!", "Oof!", "Eugh!", "Ack!", "Oops!",
        "Womp. Womp.", "Damn."
    ]
    print(hurtList[random.randint(0, len(hurtList) - 1)])


##OTHER


##ROOMS
def enterStartingRoom():
    global hp
    global xp
    global checkFootprintsStart
    underscores()
    print("Location: Starting Room")
    underscores()
    print("Several torches illuminate the dark, stony walls")
    underscores()
    print("A cold breeze makes you shiver")
    if (inventoryDict["holdTorch"]["access"]):
        print("but your torch keeps you warm")
    while (True):
        if (not inventoryDict["holdTorch"]["access"]):
            tildeLine()
            print("Note: There is still an important item in the room")
            tildeLine()
        playerInput = input(
            "You stand in the Starting Room. What is your next action? ")
        if (playerInput == "t"):
            print("Where now?")
            while (True):
                lineBreak()
                playerInput = input("[Enter 'e' for east, or 'w' for west] ")
                if (playerInput == "e"):
                    lineBreak()
                    enterDoorRoom()
                if (playerInput == "w"):
                    lineBreak()
                    enterSpookyHallway()
                    break
                else:
                    continue
        if (playerInput == "l"):
            playerCommandsList()
        if (playerInput == "i"):
            viewInventory()
        if (playerInput == "s"):
            scroungeLocation = input(
                "Will you check near the wall, torches, or floor? ")
            if (scroungeLocation == "wall"):
                print(
                    "Near the bottom of the wall, where it reaches the floor, you find a small mouse hole."
                )
                underscores()
                print(
                    "You figure that this is the home of the rat that scurried by you about an hour ago."
                )
                while (True):
                    if (inventoryDict["holdRatSnack"]["access"]):
                        print(
                            "If you would like to try to use your rat snack for this, enter 'rat_snack' for the next prompt "
                        )
                    playerInput = input(
                        "Try to stick your arm in the hole again? (y/n) ")
                    if (playerInput == "y"):
                        print(
                            "You only manage to wedge your hand into the divot."
                        )
                        underscores()
                        print(
                            "The rat does not appreciate your sudden act of breaking-and-entering, and it lashes out."
                        )
                        loseHealthRat()
                    if (playerInput == "n"):
                        break
                    if (playerInput == "rat_snack"
                            and inventoryDict["holdRatSnack"]["access"]):
                        print(
                            "You slide the snack inside the hole, and the rat jumps out!"
                        )
                        underscores()
                        print("You seem to have made a new friend.")
                        addInventory("Rat Friend", "holdRatFriend")
            if (scroungeLocation == "torches"):
                print(
                    "Most of the torches are out of reach, but two are low down enough to be grabbed."
                )
                underscores()
                print(
                    "The first torch looks like it is falling apart, but burns brightly. The second torch is quite dim, but still glows."
                )
                underscores()
                playerInput = input("Which torch do you reach for? (1/2) ")
                if (playerInput == "1"):
                    print(
                        "You reach for the first torch, but end up burning yourself."
                    )
                    loseHealth()
                if (playerInput == "2"):
                    special_prompt("Carefully...", "not burn yourself")
                    print(
                        "You successfully reach for the second torch without getting singed, and the deathly darkness recedes."
                    )
                    underscores()
                    inventoryDict["holdTorch"]["access"] = True
            if (scroungeLocation == "floor" and not checkFootprintsStart):
                print(
                    "You press the side of your head against the floor to get a better look."
                )
                if (not inventoryDict["holdTorch"]["access"]):
                    print(
                        "You can scarcely make out some imprints, but it is too dark to see."
                    )
                elif (inventoryDict["holdTorch"]["access"]):
                    print(
                        "You can scarcely make out some imprints. Your torch deepens the outlines, allowing you to identify them as footprints!"
                    )
                    checkFootprintsStart = True
                    print(
                        "They seem to be coming in from the east, but they start to fade away around the room's doorway."
                    )
                    print(
                        "If you had a brighter torch, you could probably see them better."
                    )
                    lineBreak()
                    print(
                        "Whenever you enter a room, you can now enter 'f' to fire up your torch and brighten the room."
                    )
                    print(
                        "This may identify secrets and lore that were previously hidden in the shadows..."
                    )
                    lineBreak()
                    xp += 1
            if (scroungeLocation == "floor" and checkFootprintsStart):
                print("The footprints lead to the Spooky Hallway")
                print(
                    "Reminder: You can now enter 'f' to fire up your torch and brighten up the rooms."
                )
        if (playerInput == "f"
                and inventoryDict["holdPristineDagger"]["access"]):
            tildeLine()
            print(
                "The room is well-lit, so nothing new is illuminated by the torch."
            )
            tildeLine()


def enterDoorRoom():
    global xp
    global seeHole
    global brightOutside
    global windowBroken

    global inventoryDict

    print("Location: Door Room")
    underscores()
    print(
        "You climb down a stairwell to enter a sprawling parlor with a massive oaken door overshadowing the antechamber"
    )
    underscores()
    print(
        "The gateway is covered with several iron-wrought fortifications and a padlock."
    )
    underscores()
    print(
        "Several brown crates are stacked beneath the stairs you entered from."
    )
    underscores()
    print(
        "A stained glass window depicting some unfamiliar entity hangs above the gate."
    )
    underscores()
    while (True):
        playerInput = input(
            "You stand in the Door Room. What is your next action? ")
        if (playerInput == "t"):
            print("Where now?")
            while (True):
                lineBreak()
                playerInput = input("[Enter 'e' for east, or 'w' for west] ")
                if (playerInput == "e"):
                    lineBreak()
                    if (inventoryDict["holdMainDoorKey"]["access"]):
                        if (not brightOutside):
                            print(
                                "You prepare to step out into the world, but it is pitch black outside."
                            )
                            print(
                                "You don't want to risk exploring the exterior at this time, but if you wait a bit"
                            )
                            print("(maybe after a brief nap),")
                            print("it may be bright enough to venture out.")
                        elif (brightOutside):
                            print(
                                "It's not too sunny outside, but the early twilight hours are still bright enough to leave the castle."
                            )
                            enterCourtyard()
                    elif (not inventoryDict["holdMainDoorKey"]["access"]):
                        print("The gate is locked.")
                        continue
                if (playerInput == "w"):
                    lineBreak()
                    enterStartingRoom()
                    break
                else:
                    continue

        if (playerInput == "l"):
            playerCommandsList()
        if (playerInput == "i"):
            viewInventory()
        if (playerInput == "f" and inventoryDict["holdTorch"]["access"]):
            tildeLine()
            print(
                "Some light is able to shine through the cracks in the outer wall."
            )
            print(
                "If there was even a small hole in the wall, then you may be able to see out of it."
            )
            #Hint alluding to inspecting the door twice
            tildeLine()
        if (playerInput == "s"):
            scroungeLocation = input(
                "Will you check near the door, crates, or window? ")
            if (scroungeLocation == "door"):
                print("You run your hand near the walls outlining the door.")
                if (inventoryDict["holdBrick"]["access"] and seeHole):
                    lineBreak()
                    print("You feel a tremor")
                    print("There is nothing left to be seen")
                    #lineBreak()
                    #print(xp)
                elif (inventoryDict["holdBrick"]["access"] and not seeHole):
                    print(
                        "As you turn away, you notice that the hole left by the brick lets you see outside."
                    )
                    if (inventoryDict["holdRatFriend"]["access"]):
                        print(
                            "Your rat friend can fit through, but you worry that something dangerous lurks out there"
                        )
                    continue_prompt("y")
                    print(
                        "Saturated in the moonlight, you can see an ornate courtyard and a dark forest"
                    )
                    introspectionPrompt("What else can I see?")
                    print(
                        "A black creature shambles out of the treeline. It holds your gaze for a few seconds before returning to the undergrowth."
                    )
                    seeHole = True
                    xp += 1
                if (not inventoryDict["holdBrick"]["access"]):
                    print("A cracked brick seems to be close to falling out.")
                    while (True):
                        lineBreak()
                        playerInput = input("Take the brick? (y/n) ")
                        if (playerInput == "y"):
                            print(
                                "You manage to extract the brick from the formation."
                            )
                            print("Added to inventory: Stone Brick")
                            inventoryDict["holdBrick"]["access"] = True
                            break
                        if (playerInput == "n"):
                            break
                lineBreak()
                #break
            if (scroungeLocation == "crates"
                    and (inventoryDict["holdBustedDagger"]["access"]
                         or inventoryDict["holdPristineDagger"]["access"])):
                print("The crates are stacked high upon each other.")
                print("You step away, having already claimed your prize")
                lineBreak()
                break
            if (scroungeLocation == "crates"
                    and not (inventoryDict["holdBustedDagger"]["access"] or
                             inventoryDict["holdPristineDagger"]["access"])):
                print("The crates are stacked high upon each other.")
                print(
                    "Just off the main pile, you spot a stray crate that looks a bit damaged."
                )
                print(
                    "If you had the right tool, you could bust this one open.")
                if (inventoryDict["holdBrick"]["access"]):
                    print(
                        "You can try to use your brick to bash it open, but you may end up damaging whatever is inside."
                    )
                    if (inventoryDict["holdCrowbar"]["access"]):
                        print(
                            "Alternatively, you could just use your crowbar and open it safely."
                        )
                        print(
                            "If you want to do that, enter 'crowbar' for the next prompt."
                        )
                    while (True):
                        lineBreak()
                        playerInput = input("Try with your brick? (y/n) ")
                        if (playerInput == "y"):
                            print(
                                "With some difficulty, you smash the wooden lid into teeny-tiny splinters."
                            )
                            print(
                                "You rip away layers of packing paper to find a steel dagger!"
                            )
                            print(
                                "However, your blunt swings have crumpled part of the edge."
                            )
                            addInventory("Busted Dagger", "holdBustedDagger")
                            break
                        if (playerInput == "n"):
                            break
                        if (playerInput == "crowbar"
                                and inventoryDict["holdCrowbar"]["access"]):
                            print(
                                "With little difficulty, you pry open the wooden lid."
                            )
                            print(
                                "You sift through layers of packing paper to find a steel dagger!"
                            )
                            print(
                                "Thanks to your caution, the edge is unscathed."
                            )
                            addInventory("Pristine Dagger",
                                         "holdPristineDagger")
                            break
                        break
            if (scroungeLocation == "window" and not windowBroken):
                if (xp < 8):
                    lineBreak()
                    if (not inventoryDict["holdTorch"]["access"]):
                        print(
                            "You try your best to make out the details, but you can't quite figure out what's going on here."
                        )
                        print(
                            "Maybe if you were to come back here when you become more *experienced,* you can find some answers."
                        )
                    elif (inventoryDict["holdTorch"]["access"]):
                        print("Your torch is not strong enough.")
                    lineBreak()
                    if (inventoryDict["holdRatFriend"]["access"]):
                        print(
                            "Hiding behind your heel, your Rat Friend starts to tremble."
                        )
                elif (xp >= 8 and not inventoryDict["holdTorch"]["access"]):
                    #print("You have certainly become more experienced than I thought")
                    print(
                        "You have certainly become more experienced, but you are missing your torch."
                    )
                    lineBreak()
                    print("You're almost there!")
                    lineBreak()
                    #print("You can see the outside world, but it's pitch black outside.")
                elif (scroungeLocation == "window" and xp >= 8
                      and not inventoryDict["holdTorch"]["access"]):
                    lineBreak()
                    print(
                        "After a long and perilous journey through this cavernous, cagey castle, you are finally able to see this window for all it really is."
                    )
                    print(
                        "As it turns out, this is not a stained glass window, but a regular, clear window."
                    )
                    print(
                        "And that 'peculiar entity' depicted in the window is not just 'depicted...'"
                    )
                    introspectionPrompt("It's real!")
                    #print("It's a giant, black, three-headed, three-legged, three-armed
                    lineBreak()
                    print(
                        "That's right. The ghastly entity smashes through the window and descends upon you."
                    )
                    print(
                        "As hundreds of shards rain down around you, you draw your weapon and prepare to put this fiend to the sword!"
                    )
                    windowBroken = True
                    enemyBattle(hp, 27.0, 4.5, 4, 6.0,
                                [1.0, 1.0, 1.1, 1.1, 1.1, 1.5, 1.5, 2.0, 5.0],
                                "Specter")
                    lineBreak()
                    print(
                        "After the battle, the ghoul kneels down in front of you, as if surrendering."
                    )
                    print(
                        "The specter does not appear to speak, but you can hear its voice:"
                    )
                    #print("You have done well, my friend. You have defeated the specter.")
                    print("[][][][][[]][]")
                    print(
                        "YOU HAVE BESTED ME IN A DUEL. I NOW BESTOW UPON YOU A RELIC THAT WILL AID YOU."
                    )
                    print("[][][][][[]][]")
                    print(
                        "It holds up a small crystal emanating a cyan light.")
                    print("[][][][][[]][]")
                    print(
                        "BRING IT TO THE FOREST, AND IT WILL GUIDE YOU THROUGH THE DARKNESS"
                    )
                    print("[][][][][[]][]")
                    print("You reach out and grab the gemstone from its hand.")
                    addInventory("Spectral Gemstone", "holdSpecterGem")
                    print("[][][][][[]][]")
                    print("FAREWELL")
                    print("[][][][][[]][]")
                    print(
                        "The specter flies out of the window and disappears into the black sky above."
                    )
                    #print("You have obtained the Crystal of the Specter!")


def enterSpookyHallway():
    global xp
    global hp
    global checkFootprintsHall
    global checkFootprintsStart
    global checkFeet
    print("Location: Spooky Hallway")
    underscores()
    print(
        "Quite frankly, there is not much to be said about the self-explanatory Spooky Hallway"
    )
    underscores()
    print(
        "Irregardless, a thin layer of dust coats the walls, and the air is thick with a sense of dread."
    )
    while (True):
        playerInput = input(
            "You stand in the Spooky Hallway. What is your next action? ")
        if (playerInput == "t"):
            print("Where now?")
            while (True):
                lineBreak()
                playerInput = input(
                    "[Enter 'n' for north, 's' for south, or 'w' for west] ")
                if (playerInput == "n"):
                    enterLivingRoom()
                if (playerInput == "s"):
                    enterDiningRoom()
                if (playerInput == "w"):
                    enterStartingRoom()
        if (playerInput == "l"):
            playerCommandsList()
        if (playerInput == "i"):
            viewInventory()
        if (playerInput == "f" and inventoryDict["holdTorch"]["access"]
                and not checkFootprintsStart):
            tildeLine()
            print("You are able to identify some black marks on the floor.")
            print(
                "However, you feel like you are going out of order, and should do somehting else first."
            )
            checkFootprintsHall = True
            tildeLine()
        elif (playerInput == "f" and inventoryDict["holdTorch"]["access"]
              and checkFootprintsStart):
            tildeLine()
            print("Some footprints lead to the northern doorway.")
            print(
                "The darkness beyond the southern doorway looks thicker than anything you have seen before."
            )
            checkFootprintsHall = True
            tildeLine()
        if (playerInput == "s"):
            scroungeLocation = input(
                "Will you check near the ceiling, or the floor? ")
            if (scroungeLocation == "ceiling"):
                underscores()
                print(
                    "You look up at the ceiling, and curiously enough, someone has taped a crowbar to the ceiling"
                )
                if (inventoryDict["holdTorch"]["access"]):
                    print(
                        "You point your rat friend at the crowbar, but it looks bewildered."
                    )
                    special_prompt(
                        "Squeak, squeak, get crowbar",
                        "convince your rat friend to get it down for you (and not make a fool of yourself in the process)"
                    )
                    print(
                        "Your rat friend understands your message, scurries up on the walls, onto the roof, and nibbles away at the tape."
                    )
                    print(
                        "The rusted crowbar clatters onto the floor, and you pick it up."
                    )
                    (addInventory("Crowbar", "holdCrowbar"))
                    underscores()
                elif (not inventoryDict["holdTorch"]["access"]):
                    print("You are not sure how to get it down.")
                    underscores()
            if (scroungeLocation == "floor" and checkFeet):
                underscores()
                print("You think of all the potential shoes you can find.")
                print("Maybe some heels, sneakers, loafers, or even boots?")
                underscores()
            elif (scroungeLocation == "floor" and not checkFeet):
                underscores()
                print(
                    "There is nothing unilluminated of interest on the ground, but as you look down at your feet,"
                )
                print(
                    "you do notice that you have been barefoot this entire time."
                )
                print(
                    "Maybe you should try to find some shoes. You can't ever be sure."
                )
                xp += 1
                checkFeet = True
                underscores()


def enterCourtyard():
    global scroungeCourtyardCounter
    global inventoryDict
    global xp
    print("Location: Courtyard")
    underscores()
    print(
        "Rolling expanses of marble and grass stretch out until the darkened treeline."
    )
    underscores()
    print(
        "Carefully maintained flowers huddle together in a small dirt plot off to the side."
    )
    underscores()
    print("Large, grey clouds hang in the sky like dying whales.")
    underscores()
    while (True):
        playerInput = input(
            "You stand in the Courtyard. What is your next action? ")
        if (playerInput == "t"):
            print("Where now?")
            while (True):
                lineBreak()
                playerInput = input("[Enter 'n' for north, or 's' for south] ")
                if (playerInput == "n"):
                    enterGarden()
                if (playerInput == "s"):
                    enterForest()
        if (playerInput == "l"):
            playerCommandsList()
        if (playerInput == "i"):
            viewInventory()
        if (playerInput == "f" and inventoryDict["holdTorch"]["access"]):
            tildeLine()
            print("There is nothing you can't see that has to be illuminated.")
            tildeLine()
        if (playerInput == "s"):
            lineBreak()
            print("There is nothing to scrounge for")
            if (not inventoryDict["wood3"]["access"]):
                print("besides a stray chunk of wood.")
                print(
                    "It's embedded rigidly in the ground, so you may have to scrounge here multiple times to get it loose enough to take."
                )
            scroungeCourtyardCounter += 1
            lineBreak()
            if (scroungeCourtyardCounter > 2
                    and not inventoryDict["wood3"]["access"]):
                print(
                    "You dig the piece of lumber free of the grasping ground.")
                addInventory("Firewood 3", "wood3")
            if (scroungeCourtyardCounter > 8
                    and not inventoryDict["holdLawnOrb"]["access"]
                    and inventoryDict["wood3"]["access"]):
                print("Fine. You want to scrounge? I'll let you scrounge.")
                while (True):
                    playerInput = input(
                        "Will you dig around in the dirt randomly? (y/n) ")
                    if (playerInput == "n"):
                        break
                    if (playerInput == "y"):
                        underscores()
                        print(
                            "After some searching, you evantually decide on collecting one of those massive lawn gazing orbs."
                        )
                        addInventory("Lawn Orb", "holdLawnOrb")
                        achieveLine(
                            "Treasure Hunter",
                            "Establish your rank as one of the *Elite Scroungers*"
                        )
                        xp += 1
                        print(
                            "The deep, royal blue hues of the orb entrance you."
                        )
                        break


def enterForest():
    global inventoryDict
    global checkWood
    global xp
    global vinesCleared
    print(
        "A massive wall of trees encircles the castle, like an ocean surrounding an island"
    )
    underscores()
    print(
        "A worn dirt path seems to lead into a thinner section of the thickets."
    )
    underscores()
    print(
        "The silence of the woods is only broken up by the occasional rustling of dissident leaves or the scraping on stone."
    )
    underscores()
    while (True):
        playerInput = input(
            "You stand on the boundary of the Forest. What is your next action? "
        )
        if (playerInput == "t"):
            print("Where now?")
            while (True):
                lineBreak()
                playerInput = input("[Enter 'n' for north] ")
                if (playerInput == "n"):
                    enterCourtyard()
        if (playerInput == "l"):
            playerCommandsList()
        if (playerInput == "i"):
            viewInventory()
        if (playerInput == "f" and inventoryDict["holdTorch"]["access"]):
            tildeLine()
            print(
                "Most of the 'trees' of the forest really just seem to be piles of dead wood."
            )
            print(
                "It almost seems as if this forest was artificially constructed."
            )
            if (not checkWood):
                xp += 1
                checkWood = True
            print("You draw back your torch, fearing a wildfire.")
            tildeLine()
        if (playerInput == "s"):
            scroungeLocation = input(
                "Will you check near the branches, or the breach? ")
            if (scroungeLocation == "branches"
                    and not inventoryDict["wood1"]["access"]):
                underscores()
                print("Most of the tree branches are small and frail.")
                print(
                    "Evantually, you find a thick and sturdy piece of wood and pry it off the tree."
                )
                addInventory("Firewood 1", "wood1")
                underscores()
            if (scroungeLocation == "branches"
                    and inventoryDict["wood1"]["access"]):
                underscores()
                print("All the other branches are broken.")
                underscores()
            if (scroungeLocation == "breach"):
                underscores()
                print(
                    "You stare deep into the deep maw of the blackened forest")
                if (xp >= 2):
                    print(
                        "You can feel that there is something waiting for you at its center."
                    )
                if (not vinesCleared):
                    lineBreak()
                    print("The path is blocked by thorny vines.")
                    if ((inventoryDict["holdCutters"]["access"]
                         and not inventoryDict["holdCutters2"]["access"])
                            or (not inventoryDict["holdCutters"]["access"]
                                and inventoryDict["holdCutters2"]["access"])):
                        print(
                            "These tools are only half the cutters they used to be."
                        )
                        print(
                            "You will need both halves if you wish to venture beyond the breach."
                        )
                    if (inventoryDict["holdCutters"]["access"]
                            and inventoryDict["holdCutters2"]["access"]):
                        while (True):
                            playerInput = input(
                                "Do you use your vine cutters to cut the trees? (y/n) "
                            )
                            if (playerInput == "n"):
                                print("You decide to give up for now.")
                                break
                            if (playerInput == "y"):
                                print(
                                    "You use your tool to rend the vines apart."
                                )
                                vinesCleared = True
                                print("You can now try to enter the breach.")
                elif (vinesCleared):
                    while (True):
                        if (not inventoryDict["holdFlower"]["acccess"]):
                            playerInput = input(
                                "Do you try to make it through the forest? (y/n) "
                            )
                            if (playerInput == "n"):
                                break
                            elif (playerInput == "y"):
                                mazeSolution = []
                                for i in range(11):
                                    letter = random.randint(0, 3)
                                    if (letter == 0):
                                        mazeSolution.append("north")
                                    elif (letter == 1):
                                        mazeSolution.append("east")
                                    elif (letter == 2):
                                        mazeSolution.append("south")
                                    elif (letter == 3):
                                        mazeSolution.append("west")
                                enterTediousMaze(mazeSolution)
                        elif (inventoryDict["holdFlower"]["acccess"]):
                            print(
                                "You don't need to or want to go back in there."
                            )
                            time.sleep(0.2)
                            break


def enterTediousMaze(mazeSolution):
    global inventoryDict
    global hp
    successfulGuesses = 0
    fancyWordsN = [
        "NEVERMORE", "NOCTURNE", "NIGHTMARE", "NULL", "NEFARIOUS", "NOOSE"
    ]
    fancyWordsE = [
        "EFFERVESCENCE", "ENIGMA", "EPITAPH", "ECHO", "ERROR", "EPIPHANY",
        "EXALTATION", "EXPUNGE"
    ]
    fancyWordsS = [
        "SILENCE", "SHADOW", "SIN", "SUBJUGATION", "STUPEFACTION", "SEPULCHER",
        "SLATE"
    ]
    fancyWordsW = [
        "WILDFIRE", "WALLOW", "WRETCHED", "WRATH", "WAR", "WEAKNESS", "WICKED",
        "WEIGHT", "WORLD", "WHORL"
    ]
    despairMessage = [
        "The darkness envelops you",
        "Dead twigs crumble beneath under your feet",
        "Something wails in the distance", "A shiver runs through you",
        "The trees close in around you", "You almost trip on a tree root",
        "You see something move in the distance",
        "A large trunk falls in front of you",
        "A dead animal corpse sprawls across the branches",
        "You feel a sharp pain in your chest",
        "Tree branches blot out the sky", "Your pulse quickens",
        "Something is watching you",
        "You identify a dead body impaled atop a barren tree"
    ]
    lineBreak()
    print("As you enter the breach, nightfall comes fast")
    if (inventoryDict["holdTorch"]["access"]):
        print(
            "It is too risky to use your torch, so you will have to run through the maze in darkness and go by instinct alone"
        )
    if (inventoryDict["holdRatFriend"]["access"]):
        print("You tell your Rat Friend to stay at the entrance")
    print("...")
    print("You start running into the forest")
    for i in range(11):
        for j in range(i + 2):
            print("Running")
            time.sleep(0.5)
        time.sleep(0.5)
        print(despairMessage[random.randint(0, len(despairMessage) - 1)])
        if (inventoryDict["holdSpecterGem"]["access"]):
            print(
                "You see a glowing cyan dendroglyph engraved in the tree in front of you: "
            )
            if (mazeSolution[i] == "north"):
                print(fancyWordsN[random.randint(0, len(fancyWordsN) - 1)])
            if (mazeSolution[i] == "east"):
                print(fancyWordsE[random.randint(0, len(fancyWordsE) - 1)])
            if (mazeSolution[i] == "south"):
                print(fancyWordsS[random.randint(0, len(fancyWordsS) - 1)])
            if (mazeSolution[i] == "west"):
                print(fancyWordsW[random.randint(0, len(fancyWordsW) - 1)])
        playerInput = input("Where do you turn now? (north/east/south/west) ")
        if (playerInput == mazeSolution[i]):
            successfulGuesses += 1
    if (successfulGuesses == 11):
        lineBreak()
        print(
            "Finally, you find a respite from the endless sea of twisted trees and dead branches,"
        )
        print("a clearing in the forest.")
        underscores()
        print("However, it seems that you are not out of the woods yet,")
        print(
            "as a large, vaguely humanoid figure smashes through the treeline to destroy you."
        )
        enemyBattle(hp, 20.0, 6.0, 3, 7.0,
                    [1.0, 1.5, 1.5, 1.5, 2.0, 2.0, 2.5, 4.0, 6.5],
                    "Forest Creature")
        lineBreak()
        print("You succesfully beat the creature into the dirt,")
        print("and are now free to explore the clearing.")
        enterClearing()
    else:
        lineBreak()
        print("You collapse to the ground, and the forest is silent.")
        print("You have failed your mission,")
        print("failed them all.")
        print("You let the darkness take you...")
        hp -= 1
        time.sleep(3)
        print("...and you find yourself back in the courtyard.")
        if (inventoryDict["holdRatFriend"]["access"]):
            print(
                "Your Rat Friend nudges your cheek, seeing if you're still alive."
            )
            print("And what's this? You are.")
        lineBreak()
        print(
            "As you rise back to your feet, you think back to that stained glass window back in the Door Room."
        )
        print("Maybe there is something there that can help you escape.")
        enterCourtyard()


def enterClearing():
    global inventoryDict
    print("Location: Clearing")
    underscores()
    print("The clouds seem to part in the sky above you")
    underscores()
    print("A glade of green grass flows beneath your feet")
    underscores()
    print("A large grey cave is positioned in the center")
    underscores()
    while (True):
        playerInput = input(
            "You stand in the Clearing. What is your next action? ")
        if (playerInput == "t"):
            print(
                "You feel like you are missing something, and should not leave yet."
            )
        if (playerInput == "l"):
            playerCommandsList()
        if (playerInput == "i"):
            viewInventory()
        if (playerInput == "f" and inventoryDict["holdTorch"]["access"]):
            tildeLine()
            print("There is nothing left to be unseen.")
            tildeLine()
        if (playerInput == "s"):
            while (True):
                playerInput = input("Will you check in the cave? (y/n)")
                if (playerInput == "n"):
                    break
                elif (playerInput == "y"):
                    underscores()
                    print(
                        "Full of trepidation and anticipation, you shove aside the massive rock blocking the cave entrance."
                    )
                    print("You enter a circular sculpted room.")
                    print(
                        "Illuminated by a skylight, a lone flower pot stands atop a plinth in the center of the room."
                    )
                    print(
                        "Shimmering in the moonlight, the vibrant petals of the blue daisy make you feel calm."
                    )
                    underscores()
                    while (True):
                        playerInput = input(
                            "Do you pick up the flower? (y/n) ")
                        if (playerInput == "n"):
                            break
                        if (playerInput == "y"):
                            addInventory("Flower", "holdFlower")
                            lineBreak()
                            print(
                                "As you hold the flower in your hands, a blue light surrounds you."
                            )
                            time.sleep(1)
                            print(
                                "You close your eyes, and feel yourself get transported elsewhere in this realm."
                            )
                            time.sleep(0.5)
                            print("The armory awaits")
                            enterStartingRoom()


def enterGarden():
    global inventoryDict
    global jumpscare
    global xp
    print("Location: Garden")
    underscores()
    print("Several nondescript flowers are sprinkled throughout the garden")
    underscores()
    print("An unassuming wooden shed hides out of view")
    underscores()
    while (True):
        playerInput = input(
            "You stand in the Garden. What is your next action? ")
        if (playerInput == "t"):
            print("Where now?")
            while (True):
                lineBreak()
                playerInput = input("[Enter 's' for south] ")
                if (playerInput == "s"):
                    enterCourtyard()
        if (playerInput == "l"):
            playerCommandsList()
        if (playerInput == "i"):
            viewInventory()
        if (playerInput == "f" and inventoryDict["holdTorch"]["access"]
                and not jumpscare):
            tildeLine()
            print(
                "You find what is either a broken sword or a broken shovel lying on the ground"
            )
            print("Do you try to interact with it? (y/n) ")
            time.sleep(2)
            jumpscare_delay = 1
            for i in range(65):
                time.sleep(jumpscare_delay)
                print("DESTINY COMES")
                if (jumpscare_delay > 0.2):
                    jumpscare_delay -= 0.1
            jumpscare = True
            tildeLine()
        if (playerInput == "f" and inventoryDict["holdTorch"]["access"]
                and jumpscare):
            tildeLine()
            print("The sword is gone")
            tildeLine()
        if (playerInput == "s"):
            scroungeLocation = input(
                "Will you check near the flowers or the shed? ")
            if (scroungeLocation == "flowers"):
                underscores()
                print("Nothing seems to out of the ordinary in the dirt.")
                print(
                    "There are a couple carnations, poinsettias, heliotropes, and sunflowers."
                )
                print(
                    "However, right in the middle, there is an empty earthenware pot,"
                )
                print("as if something was ripped out from this hole.")
                print(
                    "You turn around the pot and find that someone has affixed a piece of paper on the back of it."
                )
                introspectionPrompt("What does it say?")
                print(
                    "It says, 'MOVED TO THE FOREST GARDEN UNTIL FUTHER NOTICE' "
                )
                lineBreak()
                print(
                    "If you were to check out this 'Forest Garden,' maybe you could see what is the deal with this flower."
                )
            if (scroungeLocation == "shed"
                    and not inventoryDict["holdCutters"]):
                underscores()
                print(
                    "You throw open the shed door and find an admittedly pathetic display of gardening tools."
                )
                print(
                    "However, you do decide to take a shiny pair of vine cutters"
                )
                time.sleep(0.7)
                print("Well, half of a pair, at least.")
                addInventory("First Half of the Vine Cutters", "holdCutters")
                underscores()
            if (scroungeLocation == "shed" and inventoryDict["holdCutters"]):
                underscores()
                print(
                    "You take a better look at the items on display in the shed,"
                )
                print(
                    "and decide to take a nicely-shaped chunk of wood as well."
                )
                addInventory("Firewood 2", "wood2")
                xp += 1
                underscores()
            if (scroungeLocation == "shed" and not inventoryDict["wood2"]):
                underscores()
                print("You have looted all items of value in the shed.")
                underscores()


def enterLivingRoom():
    global inventoryDict
    global footprintsComplete
    global checkFootprintsStart
    global checkFootprintsHall
    global diningRug
    global list2
    global brightOutside
    global xp
    global hp
    global crowbarLock
    global daggerLock
    global bottleLock

    print("Location: Living Room")
    underscores()
    print("A brick hearth occupies an outcropping in the wall")
    underscores()
    print("A large rug stretches across the floor")
    underscores()
    print(
        "A mid-century modern couch rests comfortably in the corner of the room"
    )
    underscores()
    while (True):
        playerInput = input(
            "You stand in the Living Room. What is your next action? ")
        if (playerInput == "t"):
            print("Where now?")
            while (True):
                if (not footprintsComplete):
                    lineBreak()
                    playerInput = input("[Enter 's' for south] ")
                    if (playerInput == "s"):
                        enterSpookyHallway()
                elif (footprintsComplete):
                    lineBreak()
                    playerInput = input(
                        "[Enter 's' for south or ''??'' for ?????????] ")
                    if (playerInput == "s"):
                        enterSpookyHallway()
                    if (playerInput.lower() == "ne"
                            or playerInput.lower() == "northeast"
                            or playerInput.lower() == "northeastern"):
                        print(
                            "You throw yourself against the wall, and you end up crashing into a secret hallway"
                        )
                        enterArmory()
        if (playerInput == "l"):
            playerCommandsList()
        if (playerInput == "i"):
            viewInventory()
        if (playerInput == "f" and inventoryDict["holdTorch"]["access"]
                and not checkFootprintsHall):
            tildeLine()
            print("You don't know what to do yet,")
            print("try backtracking.")
            tildeLine()
        if (playerInput == "f" and inventoryDict["holdTorch"]["access"]
                and checkFootprintsHall and not footprintsComplete):
            tildeLine()
            print(
                "You crouch down on the flooor and run your hand across the carpet,"
            )
            print("You know what to do.")
            print(
                "The footprints take you on a wild path throughout the whole castle,"
            )
            print("but the path ultimately ends back in the Living Room.")
            underscores()
            special_prompt("The search is on...",
                           "embark on an epic travel montage")
            underscores()
            print(
                "After a grueling journey, the trail leads you back in the living room."
            )
            print("However, you have come the end of the footprints.")
            #while(True):
            introspectionPrompt("Where do they lead?")
            print(
                "Curiously, the footprints seem to fade off into the northeastern corner of the room."
            )
            footprintsComplete = True
        if (playerInput == "f" and inventoryDict["holdTorch"]["access"]
                and checkFootprintsHall and footprintsComplete):
            tildeLine()
            print(
                "Curiously, the footprints seem to fade off into the northeastern corner of the room."
            )
            tildeLine()
        if (playerInput == "s"):
            scroungeLocation = input(
                "Will you check near the fireplace, rug, or sofa? ")
            if (scroungeLocation == "fireplace"
                    and not inventoryDict["holdCutters2"]["access"]):
                underscores()
                print("The fireplace is built from brick and clay.")
                print("A metal fence gates off the inside of the hearth.")
                print(
                    "Shadowy ashes drift throughout the empty enclosure, devoid of any kindling."
                )
                underscores()
                if (not crowbarLock or not daggerLock or not bottleLock):
                    print("There are three locks on the gate:")
                    print("The first requires brute force to open,")
                    print("(Unlocked?: " + format(crowbarLock) + ")")
                    #"Format" converts the Boolean to a String that can be used
                    print("the second requires somehting sharp to open,")
                    print("(Unlocked?: " + format(daggerLock) + ")")
                    print(
                        "and the third one does not need a key, but is covered in a strange goop that prevents you from unlocking it."
                    )
                    print("(Unlocked?: " + format(bottleLock) + ")")
            if (not inventoryDict["holdCrowbar"]["access"]
                    and not crowbarLock):
                while (True):
                    playerInput = input(
                        "Do you try to beat open the lock (and lose 3 HP)? (y/n) "
                    )
                    if (playerInput == "n"):
                        break
                    if (playerInput == "y"):
                        loseHealth()
                        loseHealth()
                        loseHealth()
                        print(
                            "You give that lock the ol' one-two and finish it off with an uppercut."
                        )
                        print("The lock falls off the gate.")
                        crowbarLock = True
                    elif (inventoryDict["holdCrowbar"]["access"]
                          and not crowbarLock):
                        while (True):
                            playerInput = input(
                                "Will you use your crowbar on the first lock? (y/n)"
                            )
                            if (playerInput == "n"):
                                break
                            if (playerInput == "y"):
                                special_prompt("Put your back into it",
                                               "pry the lock open")
                                print("The lock comes undone.")
                                crowbarLock = True
                                break
                        if ((inventoryDict["holdBustedDagger"]["access"]
                             or inventoryDict["holdPristineDagger"]["access"])
                                and not daggerLock):
                            while (True):
                                playerInput = input(
                                    "Will you use your dagger on the second lock? (y/n) "
                                )
                                if (playerInput == "n"):
                                    break
                                if (playerInput == "y"
                                        and inventoryDict["holdBustedDagger"]):
                                    special_prompt("Put your wrist into it",
                                                   "pry the lock open")
                                    print(
                                        "The second lock comes undone with some difficulty."
                                    )
                                    daggerLock = True
                                    break
                                if (playerInput == "y" and
                                        inventoryDict["holdPristineDagger"]):
                                    print(
                                        "The second lock comes undone without much difficulty."
                                    )
                                    daggerLock = True
                                    break
                        if (inventoryDict["holdEmptyBottle"]["access"]
                                and not bottleLock):
                            playerInput = input(
                                "Will you use your bottle on the third lock? (y/n) "
                            )
                            print(
                                "You have the right idea, but your bottle is empty."
                            )
                        if (inventoryDict["holdBottle"]["access"]
                                and not bottleLock):
                            while (True):
                                playerInput = input(
                                    "Will you use your bottle of water on the third lock? (y/n) "
                                )
                                if (playerInput == "n"):
                                    break
                                if (playerInput == "y"):
                                    print(
                                        "The gunk washes away off the third lock."
                                    )
                                    bottleLock = True
                                    break
                    elif (crowbarLock and daggerLock and bottleLock):
                        print("The fireplace gate is open.")
                        print(
                            "Maybe if you found enough firewood outside the castle (all 3 pieces of firewood, to be exact), you could put them inside the fireplace."
                        )
                        if (inventoryDict["wood1"]["access"]
                                and inventoryDict["wood2"]["access"]
                                and inventoryDict["wood3"]["access"]):
                            while (True):
                                playerInput = input(
                                    "Do you put in your firewood (y/n)? ")
                                if (playerInput == "n"):
                                    break
                                if (playerInput == "y"):
                                    lineBreak()
                                    print(
                                        "You prepare to bring out your Torch to ignite the miniature pyre,"
                                    )
                                    print("but before you do so,")
                                    print(
                                        "a voice booms up from high upon the hearth:"
                                    )
                                    print("'WHO GOES THERE!?'")
                                    time.sleep(1)
                                    print(
                                        "A sizable, chunky creature made of bricks and soot crawls down from the chimney."
                                    )
                                    underscores()
                                    print(
                                        "'THIS IS NO PLACE FOR HUMANOIDS. YOU LEAVE NOW.'"
                                    )
                                    introspectionPrompt(
                                        "So can I just go free?")
                                    print("'NO.'")
                                    enemyBattle(hp, 16.0, 3.5, 2, 6.0, [
                                        1.0, 2.0, 2.0, 2.2, 2.0, 2.4, 2.4, 2.4,
                                        3.6
                                    ], "Angry Bricks")
                                    lineBreak()
                                    print(
                                        "After that unexpected encounter, you successfuly beat the Angry Bricks back down into their sediment forms."
                                    )
                                    print(
                                        "You notice a shiny, metallic object in the debris and pick it up."
                                    )
                                    underscores()
                                    addInventory(
                                        "Second Half of the Vine Cutters",
                                        "holdCutters2")
                                    lineBreak()
            if (scroungeLocation == "fireplace"
                    and inventoryDict["holdCutters2"]["access"]):
                underscores()
                print("You wonder what was the deal with that stone guy.")
                print("He was not a gneiss guy,")
                print("but a brick guy.")
                underscores()
            if (scroungeLocation == "rug" and not diningRug):
                underscores()
                print(
                    "You are not quite sure why, but you feel that you should look at another rug before you examine this one."
                )
                underscores()
            if (scroungeLocation == "rug " and diningRug):
                underscores()
                print(
                    "You stand up on the sofa to get a good look at the whole carpet."
                )
                if (inventoryDict["holdRatFriend"]["access"]):
                    underscores()
                    print(
                        "You hold up your rat friend so they can see all of it too."
                    )
                underscores()
                print("The rug seems to be divided into seven sections.")
                print("The first four zones are blank,")
                print(
                    "but the last three parts have several patterns (left to right):"
                )
                lineBreak()
                print("1. ???")
                print("2. ???")
                print("3. ???")
                print("4. ???")
                for i in range(3):
                    if (list2[i] == "1"):
                        print(str(i + 1) + ". Arrows")
                    elif (list2[i] == "2"):
                        print(str(i + 1) + ". Zig-Zags")
                    elif (list2[i] == "3"):
                        print(str(i + 1) + ". Hearts")
                    elif (list2[i] == "4"):
                        print(str(i + 1) + ". Polka-Dots")
                    elif (list2[i] == "5"):
                        print(str(i + 1) + ". Clouds")
                    elif (list2[i] == "6"):
                        print(str(i + 1) + ". Circles")
                    elif (list2[i] == "7"):
                        print(str(i + 1) + ". Curves")
                lineBreak()
            if (scroungeLocation == "sofa"):
                underscores()
                print(
                    "After traversing this realm of brick and stone, the soft (but firm) neon orange couch calls out to you."
                )
                if (not brightOutside):
                    print("You lie down on the couch, and slowly fall asleep.")
                    if (xp > 5):
                        print("You dream of someplace far away from here.")
                    print("You wake up a few hours later.")
                    brightOutside = True
                    plusLine()
                    print("2 HP healed")
                    hp += 2
                    plusLine()
                elif (brightOutside):
                    print("However, you have a job to do,")
                    print("not take naps in spooky castles all day.")
                underscores()


def enterBathroom():
    global hp
    global xp
    global inventoryDict
    global name
    global towelSolution

    mirrorBroken = False
    towelPuzzleSolved = False

    print("Location: Bathroom")
    underscores()
    print("A remarkably modern toilet sits in the center of the room")
    underscores()
    print("Several decorative towels neatly adorn a wall-mounted rack")
    underscores()
    print(
        "A pearly mirror encased in an engraved wooden frame hovers over the sink"
    )
    underscores()
    while (True):
        playerInput = input(
            "You stand in the Bathroom. What is your next action? ")
        if (playerInput == "t"):
            print("Where now?")
            while (True):
                lineBreak()
                playerInput = input("[Enter 'n' for north (that's it)] ")
                if (playerInput == "n"):
                    enterDiningRoom()
        if (playerInput == "l"):
            playerCommandsList()
        if (playerInput == "i"):
            viewInventory()
        if (playerInput == "f" and inventoryDict["holdTorch"]["access"]
                and not mirrorBroken):
            tildeLine()
            print(
                "At first, it seems like there is nothing noteworthy in the room."
            )
            underscores()
            print("However, you see something in the mirror.")
            introspectionPrompt("What is it?")
            print("You.")
            underscores()
            print("Well, the reflection of you.")
            print(
                "Who was this man ensconced in the strange garments, pale skin, and a fading smile?"
            )
            print("What did he see?")
            print("What did he do?")
            print("Where is he now?")
            if (xp < 6):
                print("The figure is too blurred to find the answer.")
                print("(" + str(xp) + "/6)")
            elif (xp >= 6):
                print("The torchlight outlines a sordid truth:")
                introspectionPrompt("Someplace far away from here.")
                xp += 2
                name += "?"
                print("Someplace *very* far away.")
                underscores()
                playerInput = input("Make them forget? (y/n) ")
                if (playerInput == "n"):
                    print(name + " wishes he had a choice.")
                underscores()
                print(
                    "Like a man possesed, you drive your fist right into the mirror."
                )
                if (hp > 1):
                    hp -= 1
                    print("-1 HP: " + str(hp))
                addInventory("Broken Shard", "holdBrokenShard")
                mirrorBroken = True
                print("Who are you now?")
                demoComplete()
            tildeLine()
        if (playerInput == "f" and inventoryDict["holdTorch"]["access"]
                and mirrorBroken):
            tildeLine()
            print("The mirror is broken---")
            tildeLine()
        if (playerInput == "s"):
            scroungeLocation = input(
                "Will you check near the toilet, towels, or sink? ")
            if (scroungeLocation == "toilet"
                    and not inventoryDict["holdMainDoorKey"]["access"]):
                underscores()
                print(
                    "I know what you're thinking---and no---you cannot use the toilet."
                )
                introspectionPrompt("I can't?")
                print("No, but I will let you kick it.")
                underscores()
                special_prompt("Kick!", "kick the toilet")
                underscores()
                print(
                    "You kick the toilet, only to collapse and fall on the floor shortly afterwards because it's sturdier than you thought"
                )
                print("On the floor, you spot something behind the toilet")
                introspectionPrompt("What is it?")
                print(
                    "A silver-grey key with a paper tag reading, 'MAIN DOOR'")
                addInventory("Main Door", "holdMainDoorKey")
                underscores()
                if (inventoryDict["holdRatFriend"]["access"]):
                    print(
                        "On the bathroom floor, it's almost like you have a rat-eye view of the world"
                    )
            if (scroungeLocation == "toilet"
                    and inventoryDict["holdMainDoorKey"]["access"]):
                underscores()
                print("You don't want to kick it again")
                underscores()
            if (scroungeLocation == "towels" and not towelPuzzleSolved):
                underscores()
                print(
                    "Each of the towels has a pattern embroidered on it (left to right): "
                )
                print("Blue arrows (1)")
                print("Green zig-zags (2)")
                print("Red hearts (3)")
                print("Orange polka-dots (4)")
                print("Purple clouds (5)")
                print("Yellow circles (6)")
                print("Auburn curves (7)")
                underscores()
                playerInput = input("Do you want to re-arrange them? (y/n) ")
                if (playerInput == "n"):
                    print(
                        "You decide not to mess with the owner's decor style")
                    enterBathroom()
                if (playerInput == "y"):
                    print(
                        "From left to right, what order do you want to arrnage them in? "
                    )
                    print("[Example: 1234567]")
                    playerInput = input("Order: ")
                    if (playerInput == towelSolution):
                        underscores()
                        print(
                            "You arrange the towels in the correct order, and a secret compartment reveals itself in the wall!"
                        )
                        lineBreak()
                        print(
                            "You reach inside the metallic alcove, and pull out a gilded key engraved with, 'ARMORY KEY'"
                        )
                        xp += 1
                        addInventory("Armory Key", "holdArmoryKey")
                        towelPuzzleSolved = True
                        if (xp >= 2):
                            tildeLine()
                            print(
                                "As you pocket the key, the air pressure in the castle seems to drop"
                            )
                            if (xp >= 3):
                                print(
                                    "This key was very important to someone, and they may be wanting it back"
                                )
                            tildeLine()
                    else:
                        underscores()
                        print(
                            "Nothing happens. You put the towels back in the original order and move on."
                        )
                        enterBathroom()

            if (scroungeLocation == "towels" and towelPuzzleSolved):
                underscores()
                print("You already solved the puzzle, good on you")
                underscores()
                enterBathroom()
            if (scroungeLocation == "sink"):
                underscores()
                print(
                    "After that crazy encounter, you feel the need to splash some water on your face and wipe the sweat off your brow"
                )
                underscores()
                if (inventoryDict["holdRatFriend"]["access"]):
                    print("Your Rat Friend takes a sip from the tap")
                    underscores()
                if (inventoryDict["holdEmptyBottle"]["access"]):
                    print(
                        "Curious, you realize that you finally have a place to fill up your empty water bottle"
                    )
                    special_prompt("Gulp, gulp, gulp!",
                                   "fill up your empty water bottle")
                    underscores()
                    print(
                        "You have a feeling that this bottle of water will allow you to refresh yourself and remain coolheaded in dangerous situations"
                    )
                    xp += 1
                    addInventory("Bottle of Water", "holdBottle")
                    inventoryDict["holdEmptyBottle"]["access"] = False


def enterDiningRoom():
    global hp
    global xp
    global seeHole
    global name
    global list2
    global diningRug

    global inventoryDict

    skeletonAlive = True
    skeletonSeeYou = False
    print("Location: Dining Room")
    underscores()
    print("The room is dark, but you steel yourself for any dangers ahead")
    underscores()
    print("A large, rectangular table stands in the center of the room")
    underscores()
    print("An ornate red rug covers the floor.")
    if (xp >= 3):
        underscores()
        print("It feels like you are being watched...")
    underscores()
    while (True):
        playerInput = input(
            "You stand in the Dining Chamber. What is your next action? ")
        if (playerInput == "t"):
            print("Where now?")
            while (True):
                lineBreak()
                playerInput = input("[Enter 'n' for north, or 's' for south] ")
                if (playerInput == "n"):
                    enterSpookyHallway()
                if (playerInput == "s" and skeletonAlive):
                    underscores()
                    print("You have a feeling that the way is blocked.")
                    if (not inventoryDict["holdTorch"]["access"]):
                        print(
                            "If you want more information about what exactly is blocking the door, you'll have to investigate it manually with 's'"
                        )
                    elif (inventoryDict["holdTorch"]["access"]):
                        print(
                            "If you want more information about what exactly is blocking the door, you'll have to investigate it manually with 's', or safely take out your torch with 'f'"
                        )
                        underscores()
                elif (playerInput == "s" and not skeletonAlive):
                    enterBathroom()
        if (playerInput == "l"):
            playerCommandsList()
        if (playerInput == "i"):
            viewInventory()
        if (playerInput == "f" and inventoryDict["holdTorch"]["access"]
                and skeletonAlive):
            tildeLine()
            print(
                "The chamber has poor lighting, so you hold your torch closely as you march around the room."
            )
            print(
                "Suddenly, a large, skeletal figure appears in the corner of the room."
            )
            #print("It looks like it's been here for a while, and it's not happy to see you.")
            #print("Skeleton: 'Hello, human. I am the skeleton. I have been here for a while, and I am not happy")
            underscores()
            print("Skeleton: Hey, turn that off!")
            underscores()
            introspectionPrompt("Sorry")
            print("You each move back to your own corners of the room.")
            if (not skeletonSeeYou):
                xp += 1
            skeletonSeeYou = True
            tildeLine()
        if (playerInput == "f" and inventoryDict["holdTorch"]["access"]
                and not skeletonAlive):
            tildeLine()
            print(
                "The chamber has poor lighting, so you hold your torch closely as you march around the room."
            )
            print(
                "Suddenly, you come across the remains of that skeleton you just beat up."
            )
            print("You pick up its skull and hold it in your hand.")
            playerInput = input(
                "Do you want to make an arbitrary Shakespeare reference? (y/n)"
            )
            if (playerInput == "y"):
                print("Alas, poor Skeleton Guard. I knew thee well.")
                achieveLine("I Haven't Actually Read it Yet",
                            "Make an arbitrary Shakespeare reference")
            if (playerInput == "n"):
                print(
                    "You decide to not make an arbitrary Shakespeare reference."
                )
            else:
                print(
                    "You did not input 'y' or 'n,' but I do not really feel like making a 'while True loop, so I will just count this one as a 'no.'"
                )
            print(
                "You decide to take the skull with you as a keepsake (and general reminder of your mortality"
            )
            #holdSkull = True
            addInventory("Skull", "holdSkull")
            tildeLine()
        if (playerInput == "s"):
            scroungeLocation = input(
                "Will you check near the table, rug, or southern door? ")
            if (scroungeLocation == "table"):
                underscores()
                print("The table is wide, and the mahogany is impressive.")
                if (seeHole):
                    introspectionPrompt("Hang on, I looked outside.")
                    print("Huh?")
                    introspectionPrompt(
                        "There aren't any mahogany trees around here.")
                    print("The table is wide, and the mahogany is impressive.")
                    introspectionPrompt("Was it imported?")
                    print("The table is wide, and---")
                    introspectionPrompt("How expensive was importing that?")
                    print("It's oak.")
                    introspectionPrompt(
                        "Like an oak-based mahogany imitation?")
                    print(
                        "Okay, fine. I was trying to make it sound fancy. Now you ruined it."
                    )
                    introspectionPrompt("Hmph.")
                    achieveLine(
                        "Lore Obsession",
                        "Question how high the tariffs are in the Text Adventure world"
                    )
                print("You feel like you should take a seat and eat something")
                #print(inventoryDict["holdRatSnack"]["access"])
                if (inventoryDict["holdRatSnack"]["access"]):
                    print("However, you already took a delicious meal to-go.")
                elif (not inventoryDict["holdRatSnack"]["access"]):
                    print(
                        "However, all there is to eat is a small brown pouch with a label reading, 'RAT SNACK'"
                    )
                    while (True):
                        playerInput = input("Take the rat snack? (y/n) ")
                        if (playerInput == "n"):
                            print(
                                "You hope that someplace outside this twisted castle, there is a burger joint or other restaurant that offers better food than thse dubious 'rat snacks.'"
                            )
                            break
                        if (playerInput == "y"):
                            underscores()
                            print("You reach for the rat snack,")
                            if (not skeletonAlive):
                                inventoryDict["holdRatSnack"]["access"] = True
                            elif (skeletonAlive):
                                print(
                                    "but as you do so, you see a massive skeleton charge at you with its sword in the air!"
                                )
                                special_prompt(
                                    "Yoink!",
                                    "take the rat snack before you get cleaved"
                                )
                                print(
                                    "You successfully manage to snatch the rat snack."
                                )
                                inventoryDict["holdRatSnack"]["access"] = True
                                print(
                                    "Feeling curious, you reach into the pouch and take a small nibble of the snack."
                                )
                                print("Suprisingly, it tastes pretty good.")
                                plusLine()
                                print("1 HP healed")
                                hp += 1
                                plusLine()
                                print(
                                    "Instead of engaging pursuit, the skeleton shakes its head and lumbers back to guarding the sourthern door."
                                )
                                playerInput = input(
                                    "Fold your arms like a rap star? (y/n) ")
                                #https://www.bugmartini.com/wp-content/uploads/2013/05/2013-05-21-Talkin-Bout-My-G.png
                                if (playerInput == "n"):
                                    print(
                                        "You stare that skeleton down, and it looks at you with a confused expression."
                                    )
                                    underscores()
                                    break
                                if (playerInput == "y"):
                                    xp += 1
                                    print(
                                        "You fold your arms like a rap star, signaling how you just outclassed that skeleton fool."
                                    )
                                    print(
                                        "The skeleton grumbles and turns away from you."
                                    )
                                    achieveLine("Rap Star",
                                                "*Fold your arms resolutely")
                                    break
                                else:
                                    print(
                                        "You can't think of anything cool to do."
                                    )
                                    print(
                                        "The skeleton gives you an almost sympathetic look. It seems to be waiting for you to make a decision."
                                    )
                                    underscores()
            if (scroungeLocation == "southern door" and skeletonAlive):
                underscores()
                print(
                    "You prepare to march through the southern doorway, when you bump into a hulking mass"
                )
                print(
                    "[Warning: You may want to do some more exploring before answering 'yes']"
                )
                playerInput = input("Do you dare progress? (y/n) ")
                if (playerInput == "y"):
                    print(
                        "You look up as you back away to see two glowing eyes trace your movement."
                    )
                    print(
                        "The skeletal mass unleashes a mighty battle cry and charges at you!"
                    )
                    print("Skeleton Guard: RAAAAGH!")
                    enemyBattle(hp, 8.0, 2.0, 2, 3.0,
                                [1.0, 1.0, 1.0, 1.0, 1.0, 2.0, 2.0, 2.0, 3.0],
                                "Skeleton Guard")
                if (playerInput == "n"):
                    lineBreak()
                    print(
                        "You scamper away back to the Spooky Hallway in fear.")
                    enterSpookyHallway()
                else:
                    print(
                        "You freeze in place as two glowing eyes trace your movement."
                    )
                    print(
                        "The skeletal mass shouts a mighty battle cry and charges at you!"
                    )
                    print("Skeleton Guard: RAAAAGH!")
                    print(str(name.upper()) + " VS SKELETON GUARD")
                    enemyBattle(hp, 8.0, 2.0, 2, 3.0,
                                [1.0, 1.0, 1.0, 1.0, 1.0, 2.0, 2.0, 2.0, 3.0],
                                "Skeleton Guard")
            if (scroungeLocation == "southern door" and not skeletonAlive):
                print("Time to see what was being guarded so carefully.")
                lineBreak()
                print("[You can safely enter the souther doorway now]")
            if (scroungeLocation == "rug"):
                diningRug = True
                underscores()
                print(
                    "You get down under the table on your hands and knees to get a better look at the rug"
                )
                underscores()
                print("The rug seems to be divided into seven segments.")
                print("The last three parts are blank,")
                print(
                    "but the first four zones have several patterns (left to right):"
                )
                lineBreak()
                for i in range(4):
                    if (list2[i] == "1"):
                        print(str(i + 1) + ". Arrows")
                    elif (list2[i] == "2"):
                        print(str(i + 1) + ". Zig-Zags")
                    elif (list2[i] == "3"):
                        print(str(i + 1) + ". Hearts")
                    elif (list2[i] == "4"):
                        print(str(i + 1) + ". Polka-Dots")
                    elif (list2[i] == "5"):
                        print(str(i + 1) + ". Clouds")
                    elif (list2[i] == "6"):
                        print(str(i + 1) + ". Circles")
                    elif (list2[i] == "7"):
                        print(str(i + 1) + ". Curves")
                print("5. ???")
                print("6. ???")
                print("7. ???")
                lineBreak()


def enterArmory():
    global invnetoryDict
    global armoryUnlocked
    global xp
    global seeArmor
    global hp
    global podiumUnlocked
    if (not armoryUnlocked):
        print(
            "The passageway ends in a massive chamber with a large bronze door guarding the entryway."
        )
        if (not inventoryDict["holdArmoryKey"]["access"]):
            print(
                "You do not have a key to open this door, so you turn back to the Living Room."
            )
            lineBreak()
            enterLivingRoom()
        elif (inventoryDict["holdArmoryKey"]["access"]):
            while (True):
                playerInput = input(
                    "Will you try to use your Armory Key to open the door? (y/n) "
                )
                if (playerInput == "n"):
                    print(
                        "Uou fear what could possibly await you beyond its boundaries."
                    )
                    print("You turn back to the Living Room.")
                    enterLivingRoom()
                if (playerInput == "y"):
                    print(
                        "The key slides in perfectly. You can hear stone and metal grind throughout the foundations of the castle as you unlock the door."
                    )
                    armoryUnlocked = True
    print("Location: Armory")
    underscores()
    print(
        "Plates of metal cover the scorched walls and floors of the room like patches of grafted skin."
    )
    underscores()
    print("Several decrepit weapon ranks line the walls.")
    underscores()
    print("A marble pedestal rises from the floor in the center of the room.")
    underscores()
    while (True):
        playerInput = input(
            "You stand in the Armory. What is your next action? ")
        if (playerInput == "t"):
            print("Where now?")
            while (True):
                lineBreak()
                playerInput = input("[Enter 'sw' for southwest] ")
                if (playerInput == "sw"):
                    enterLivingRoom()
        if (playerInput == "l"):
            playerCommandsList()
        if (playerInput == "i"):
            viewInventory()
        if (playerInput == "f" and inventoryDict["holdTorch"]["access"]
                and not seeArmor):
            tildeLine()
            print(
                "Curious, you wonder if the person who left the footprints can be found in this room."
            )
            print(
                "The light of your torch bounces off the wall platings, making it seem like the person ran on the walls."
            )
            print(
                "However, when you take a closer look at the reflections on the wall, the dust prints are real."
            )
            print("You look up,")
            time.sleep(0.5)
            print("and you see a suit of armor nailed to the ceiling.")
            xp += 2
            seeArmor = True
            print(
                "The armor falls to the ground with a loud crash, and you jump back in fear."
            )
            print(
                "You carefully open up its visor, and you see the head of a decaying man inside."
            )
            print("It seems to be trying to say something.")
            introspectionPrompt("What is it saying?")
            print("'...''")
            print("'" + name + "...'")
            time.sleep(1)
            print("'you are still here?...'")
            time.sleep(1)
            print("...you couldn't save them...")
            time.sleep(1)
            print("...but you can still save yourself...")
            time.sleep(0.5)
            print("...move on...")
            time.sleep(2)
            #print("The figure turns to face you, and you see a smile on its face.")
            print("The man fades away into the aether.")
        if (playerInput == "f" and inventoryDict["holdTorch"]["access"]
                and seeArmor):
            tildeLine()
            print("The man is gone, but the armor is still there.")
            print("You couldn't save this man, but he's right.")
            print("Maybe you can still save yourself.")
            underscores()
            print(
                "You take on his armor and suit up, ready to face whatever comes next."
            )
            addInventory("Final Armor", "holdArmor")
            plusLine()
            hp += 5
            print("+5 HP: " + str(hp))
            plusLine()
            achieveLine("Memoriam", "Equip the armor")
            tildeLine()
        if (playerInput == "s"):
            scroungeLocation = input(
                "Will you check near the racks, the walls, or the podium? ")
            if (scroungeLocation == "walls"):
                underscores()
                print("You take a closer look at the weird walls.")
                print(
                    "You pry back one of less secure metal plates to reveal a wall of pure marble."
                )
                print(
                    "You try to peel off more scraps, and you find more marble surfaces."
                )
                print(
                    "Curious, you glance back at the podium, which is also made of the same white material."
                )
                print(
                    "There is something almost strange and ethereal about this room,"
                )
                print(
                    "as if the whole room---no, the entire castle---was built around it."
                )
                underscores()
            if (scroungeLocation == "racks"):
                underscores()
                print(
                    "You throw open the locker doors, but there is nothing inside."
                )
                print(
                    "It seems that someone left in a hurry, and looted everything here."
                )
                if (inventoryDict["holdRatFriend"]["access"]):
                    print(
                        "Your Rat Friend also scurries through the rucksacks, but comes up empty too."
                    )
                underscores()
            if (scroungeLocation == "podium"):
                underscores()
                print(
                    "On the top of the podium, you feel out a circular indent."
                )
                if (inventoryDict["holdFlower"]["access"]):
                    print(
                        "You take a look at your flower, and you realize that the base of its pot perfectly matches the indent."
                    )
                    print("Do you place the flower atop the poduim?")
                    print(
                        "[WARNING: If you answer 'yes,' you will be forced into the final sequence of the game, and not be able to go back]"
                    )
                    while (True):
                        playerInput = input("(yes/no) ")
                        if (playerInput == "no"):
                            print("Very well then.")
                        if (playerInput == "yes"):
                            print("Very well then.")
                            lineBreak()
                            special_prompt(
                                "Destiny comes.",
                                "place the flower atop the podium.")
                            print("You place the flower atop the podium.")
                            time.sleep(1)
                            print(
                                "The room strats to shake with the force of an earthquake."
                            )
                            time.sleep(1)
                            print(
                                "The metal racks and plates holding up the walls begin to fall of one by one,"
                            )
                            print(
                                "revealing a large marble entryway embedded in the wall."
                            )
                            time.sleep(1)
                            print(
                                "You are not sure how long the rumbling will last, so you "
                            )
                            if (inventoryDict["holdRatFriend"]["access"]):
                                print("pick up your Rat Friend and ")
                            print("charge through the doorway.")
                            time.sleep(1)
                            enterEvilLair()


def enterEvilLair():
    underscores()
    print("Location: Evil Lair?")
    lineBreak()
    print("At the end of a dark tunnel, you enter a massive circular room.")
    underscores()
    print("Opulent treasures and artifacts stack themselves in unsteady piles in the corners of the chamber")
    #print("A masssive skylight takes up most of the ceiling, bringing in light from somewhere that cannot possibly be from this realm.")
    print("The room is illuminated by the familiar red glow of a hate meter installed on the ceiling.")
    print("A massive object stands in the center of the room.")
    underscores()
    special_prompt("s", "scrounge near the object")
    underscores()
    print("The object seems to be emanating a dark green light,")
    print("with pink fog billowing out from underneath it")
    continue_prompt("y")
    print("When you put your ear up to it, you can scarcely hear sounds ")
    print(
        "that can only be described as many voices gnarling and gnashing over each other."
    )
    continue_prompt("y")
    print(
        "As you continue to feel around for what this object could possibly be, a thought appears in your mind."
    )
    continue_prompt("y")
    #print("You can't help but feel that this is the end of the world.")
    print(
        "If this is a castle, then how come you haven't come across a throne room yet?"
    )
    introspectionPrompt("Hmmm...")
    print("You step back and take a better look at the room.")
    print("It does seem like a room fit for a throne.")
    continue_prompt("y")
    lineBreak()
    print("Location: Throne Room")
    lineBreak()
    print(
        "Now that this matter is resolved, you get back to scrounging, starting with the golden goods."
    )
    continue_prompt("y")
    print("You pilfer a handful of doubloons and shove them in your pockets.")
    continue_prompt("y")
    print("You continue to scrounge for the next few minutes.")
    continue_prompt("y")
    print("However, a new thought uneases you.")
    introspectionPrompt("Hmmm...")
    print("A realm has a castle")
    time.sleep(2)
    print("A castle has a throne room")
    time.sleep(2)
    print("A throne room has a throne")
    time.sleep(2)
    print("And then a throne has...")
    time.sleep(0.5)
    lineBreak()
    print("Suddenly, an inhuman noise catches your attention.")
    print("...a king.")
    print("The object whirls around to reveal that it was truly a throne.")
    print("An eldritch being sits upon the seat of the throne.")
    print("It seems to be some sort of composite being:")
    print(
        "The parts of its body are rapidly shifting between many different appearances and forms, as if lots of different entities not supposed to be in the same dimension are trying to occupy the exact same position in time and space, right down to the exact quarks."
    )
    print(
        "However, its torso remains the same, but violently vibrates in place, like it is struggling to hold everything together."
    )
    underscores()
    print("Atop the mass,there is a goldem crown.")
    print(
        "As it gleams and sparkles in the strange light, the headpiece seems out of place on the monster."
    )
    underscores()
    print("It's all a very unnatural sight to behold.")
    print(
        "However, this may be your last chance to communicate with a sentient being that may be able to answer your questions."
    )
    underscores()
    introspectionPrompt("What is this place, why am I here?")
    print(
        "As it starts to rise upwards, the voices of the being shout over each other:"
    )
    gibberish = [
        "A", "B", "C", "D", "E", "F", "G", "H", "I", "J", "K", "L", "M", "N",
        "O", "P", "Q", "R", "S", "T", "U", "V", "W", "X", "Y", "Z"
    ]
    for i in range(25):
        fake_word = ""
        for j in range(35):
            fake_word += random.choice(gibberish)
        print(fake_word)
        time.sleep(0.05)
    underscores()
    print(
        "The chaotic mass writhes and wriggles in the air, and the room becomes immersed in a horrible pink light."
    )
    print(
        "Pressure begins to build, and the world seems to spin around you. Or you around it."
    )
    introspectionPrompt("What is happening to this world?")
    print(
        "Letting out a final screech, the being clad in crowns and claws reaches out for you."
    )
    underscores()
    print("You can never get answers from madness")
    print("But maybe if you just hold out hope,")
    print("you can see it through and find your own conclusion.")
    introspectionPrompt("...")
    enemyBattle(hp, 40.0, 16.0, 3, 6.0,
                [2.0, 2.5, 3.0, 3.5, 4.0, 4.0, 5.0, 6.0, 8.0], "Mass of Kings")
    lineBreak()
    if (inventoryDict["holdRatFriend"]["access"]):
        achieveLine("Friends 'Til the End",
                    "Beat the final boss with your Rat Friend by your side")
    print("The Mass of Kings falls to the ground, and the light fades away.")
    print("The ever-changing body parts coalesce and phase out of existence")
    print("The torso reforms itself into a shadowy figure.")
    print("It summons a glowing pink portal and jumps inside.")
    print(
        "You think about pursuing the mass core, but then you realize that wherever this thing is going, you should not follow."
    )
    lineBreak()
    print(
        "The golden crown from the mass falls to the ground and spins around before becoming still."
    )
    introspectionPrompt("Maybe I should pick it up?")
    print("You pick up the crown and place it on the throne. It feels right.")
    time.sleep(2)
    underscores()
    print("Suddenly, the crown starts to hover off the ground.")
    time.sleep(0.5)
    print(
        "A constellation of blinking sparks in the shape of a man forms beneath the crown."
    )
    time.sleep(1.5)
    print("The sparks glow bright white, forcing you to shield your eyes.")
    print(
        "After a few seconds, the light becomes dim enough for you to see what has appeared."
    )
    introspectionPrompt("What is this?")
    print("You turn around to see a king with a crown.")
    print("A King and a Castle.")
    continue_prompt("y")
    print("He begins to say something:")
    print("'I would usually punish a trespasser...'")
    time.sleep(3)
    print(
        "'But you have done me a great service by freeing my domain of those monsters.'"
    )
    time.sleep(3)
    print("'And so, I will let you leave this realm without resistance.")
    time.sleep(3)
    introspectionPrompt("Wait, but I want answers!")
    print("'Very well then.'")
    time.sleep(1)
    introspectionPrompt("What is this place?")
    print(
        "'This place is a sort of liminal space between dimensions and worlds. I am the guardian of this realm.'"
    )
    time.sleep(2)
    introspectionPrompt("Wait, is this purgatory!?")
    print("'In a metaphorical way, yes, but this is not purgatory.'")
    time.sleep(2)
    introspectionPrompt("Why am I here?")
    print(
        "'I am not entirely sure. You must have been transported to this place by accident.'"
    )
    time.sleep(1.5)
    introspectionPrompt("What? That's it?")
    print(
        "'I am sorry, but in a strange place like this, we can never be sure of ourselves.'"
    )
    continue_prompt("y")
    print(
        "'You could be an adventurer, a space traveler, or even an eldritch anomaly.'"
    )
    time.sleep(1.5)
    print("'Who can say for sure?'")
    introspectionPrompt("Huh...")
    underscores()
    print("You look down at your own hands,")
    print("and you wonder who you really are in this universe")
    underscores()
    introspectionPrompt("I guess Ill have to think about that.")
    print(
        "'I expect that you will find your resolution when the time comes, " +
        name + ".'")
    lineBreak()
    print(
        "The King taps his scepter on the ground, and the skylight above transforms into a swirling portal."
    )
    print("You begin to hover off the ground, towards the gateway")
    print(
        "As you float upwards in the air, you give one final salute to the King."
    )
    lineBreak()
    print(
        "You then enter the portal, leaving this adventure, and going off into another one."
    )
    special_prompt("The End", "complete the game")
    asterisksLine()
    print("THE END")
    asterisksLine()


##ROOMS

##VALUES
hp = 8
xp = 0

inventoryDict = {
    "holdBrick": {
        "access": False,
        "name": "Stone Brick"
    },
    "holdBustedDagger": {
        "access": False,
        "name": "Busted Dagger"
    },
    "holdCrowbar": {
        "access": False,
        "name": "Crowbar"
    },
    "holdPristineDagger": {
        "access": False,
        "name": "Pristine Dagger"
    },
    "holdMainDoorKey": {
        "access": False,
        "name": "Main Door Key"
    },
    "holdRatSnack": {
        "access": False,
        "name": "Rat Snack"
    },
    "holdRatFriend": {
        "access": False,
        "name": "Rat Friend"
    },
    "holdTorch": {
        "access": False,
        "name": "Torch " + "(lvl " + str(xp) + ")"
    },
    "holdPocketknife": {
        "access": True,  #This should be set to True
        "name": "Pocketknife"
    },
    "holdSkull": {
        "access": False,
        "name": "Skull"
    },
    "holdBrokenShard": {
        "access": False,
        "name": "Broken Shard"
    },
    "holdBottle": {
        "access": False,
        "name": "Bottle of Water"
    },
    "holdArmoryKey": {
        "access": False,
        "name": "Armory Key"
    },
    "holdEmptyBottle": {
        "access": True,  #This should be set to True
        "name": "Empty Bottle of Water"  #(with the holes along the bottom)
    },
    "holdOrb": {
        "access": False,
        "name": "Lawn Orb"
    },
    "wood1": {
        "access": False,
        "name": "Firewood 1"
    },
    "wood2": {
        "access": False,
        "name": "Firewood 2"
    },
    "wood3": {
        "access": False,
        "name": "Firewood 3"
    },
    "holdCutters": {
        "access": False,
        "name": "First Half of the Vine Cutters"
    },
    "holdCutters2": {
        "access": False,
        "name": "Second Half of the Vine Cutters"
    },
    "holdSpecterGem": {
        "access": False,
        "name": "Spectral Gemstone"
    },
    "holdFlower": {
        "access": False,
        "name": "Flower"
    },
    "holdArmor": {
        "access": False,
        "name": "Final Armor"
    }
}

cooldownDict = {
    "brickCooldown": False,
    "mainDoorKeyCooldown": False,
    "crowbarCooldown": False,
    "snackCooldown": False,
    "skullCooldown": False,
    "torchCooldown": False,
    "bustedCooldown": False,
    "pristineCooldown": False,
    "bottleCooldown": False,
    "brokenCooldown": False,
    "emptyCooldown": False,
    "armoryKeyCooldown": False,
    "orbCooldown": False,
    "cuttersCooldown": False,
    "woodCooldown": False
}

## MISC VARIABLES
seeHole = False
hardMode = False
checkFootprintsStart = False
checkFootprintsHall = False
footprintsComplete = False
diningRug = False
brightOutside = False
checkFeet = False
scroungeCourtyardCounter = 0
crowbarLock = False
daggerLock = False
bottleLock = False
checkWood = False
jumpscare = False
vinesCleared = False
armoryUnlocked = False
windowBroken = False
seeArmor = False
podiumUnlocked = False
##MISC VARIABLES

#Randomly generates a solution for the towel puzzle
list1 = ["1", "2", "3", "4", "5", "6", "7"]
list2 = ["99", "99", "99", "99", "99", "99", "99"]
#99s designate unfilled spaces in the lsit
for index, item in enumerate(list1):
    findingEmpty = True
    while (findingEmpty):
        rand = random.randint(0, 6)
        if (list2[rand] == "99"):
            list2[rand] = list1[index - 1]
            findingEmpty = False
towelSolution = ("").join(list2)

#Selects a random spot in list2 and checks if it is empty
#If the spot is empty, the current iteration's list item is assigned there
#Otherwise, another random number is generated until an empty spot is found

##VALUES

##START
name = input("Player, enter your name! ")
if (name == "your name" or name == "Your Name" or name == "Your name"
        or name == "your Name" or name == "your name!"):
    achieveLine("Verbatim", "You're not funny")
if (name == "y"):
    achieveLine("Yes-Man", "Set your name to 'y'")
if (name == "uuddlrlrbastart"):
    achieveLine("Cheater!!!", "Set your name to 'uuddlrlrbastart'")
print("Welcome, " + name + "...")
print("To your Text Adventure!")
continue_prompt("y")
print("In this game, you will explore strange places,")
print("battle fearsome foes,")
print("and face your destiny!")
continue_prompt("y")
print("Here are your commands: ")
asterisksLine()
print("y/n: answer prompts")
print("s: scrounge for items")
print("t: travel to places")
print("i: investigate your inventory")
print("l: look at this list again")
asterisksLine()
print(
    "One more tip: After you scrounge in a location, try to interact with the location again,"
)
print("You may find something new!")
continue_prompt("I am ready")
print("Then let us begin...")
underscores()
inventoryDict["holdPocketknife"]["access"] = True
print("In a strange room, a chill wind passes through you,")
print("releasing you from your once-indefinite slumber.")
print("A black rat skitters by you, prompting you to clamber off the floor.")
special_prompt("y", "rise to your feet")
print("Suddenly, as you rise, an evil laugh reverberates through the chamber.")
print("The sound nearly makes you fall over again, but you brace yourself")
print("against the torchlight-illuminated stonework wall.")
special_prompt("Brace myself!", "not fall over")
print(
    "After that brush with death, it is probably best that you do not remain here."
)

print("Will you travel east, or west?")

while (True):
    lineBreak()
    playerInput = input("[Enter 'e' for east, or 'w' for west] ")
    if (playerInput == "e"):
        lineBreak()
        enterDoorRoom()
    if (playerInput == "w"):
        lineBreak()
        enterSpookyHallway()
