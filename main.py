import random
playing = True

while playing:

    print("\n================================")
    print("Welcome to the Adventure Game")
    print("==================================")
    
    hero_name = input("\nWhat is your hero's name? ")
    print(f"You see three weapons on the ground!")
    # sword attack 15-18, ax attack 10-20, bow attack 15
    print("1. Sword")
    print("2. Axe")
    print("3. Bow")
    hero_weapon = input("Choose a weapon: ")

    if hero_weapon == "1":
        weapon_name = "Sword"
    elif hero_weapon == "2":
            weapon_name = "Axe"
    else:
        weapon_name = "Bow"

    hero_health = 100
    hero_attack = 20

    enemy_health = 75
    enemy_weapon = "Club"
    enemy_attack = 20

    battle_round = 1

    print(f"\nName: {hero_name}")
    print (f"Health: {hero_health}")
    print(f"Weapon: {weapon_name} with an attack of {hero_attack}")

    print (f"\nWelcome, {hero_name}")
    print("\nYou wake up in a room. After looking around, you can go LEFT or RIGHT")

    choice = input("There are two doors. Do you go LEFT or RIGHT? ")

    if choice.lower().strip() == "left":
        print (f"\nYou chose {choice.strip()}")
        print(f"Way to go {hero_name}! You found a room full of treasure!")
        print("YOU WIN!")
    else:
        print(f"\nYpu chose to go {choice.strip()}")
        print ("A big ol goblin guy jumps out!")

        attack_run_choice = input("\nWould you like to ATTACK or RUN?")
        if attack_run_choice.lower().strip() == "attack":
            while hero_health > 0 and enemy_health > 0: 
                print(f"\nRound {battle_round}:")
                input("Press ENTER to attack!")

                if weapon_name == "Sword":
                    hero_attack == random.randint(15,18)
                elif weapon_name == "Ax":
                    hero_attack == random.randint(10,20)
                else:
                    hero_attack = 15

                print(f"\nYou use your {weapon_name} and dealt {hero_attack} damage!") 
                enemy_health -= hero_attack
                print("\n---------------")
                if enemy_health <= 0:
                    print("Yay, you conquered the monster!")
                    break 
                print(f"\nGoblin Health: {enemy_health}/75")
                enemy_attack = random.randint(13,25)
                print(f"The goblin attacked and dealt {enemy_attack} damage! ")

                hero_health -= enemy_attack
                if hero_health <= 0:
                    print(f"{hero_name} - you have been defeated!")
                    break
                print("---------------")
                print(f"{hero_name}'s health: {hero_health}/100")
                print("---------------")
                battle_round += 1
            print ("Yay, you conquered the monster!")

        else:
            print("you esacped!")

    play_again = input("Play again? ")

    if play_again.lower() != "yes":  
        playing = False
        print(f"Good game {hero_name}!")


# We need to limit the options users can input
# We need to check after each round if the user wants to keep attacking 
# We need to figure out what happens AFTER we defeat the monster and continue