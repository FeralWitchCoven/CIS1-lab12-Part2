# Adventure Game Jacklyn Rix

import random

print("You are lost underground in a maze of tunnels.")

dangerTunnel = random.randint(1, 2)
#print("Dragon in tunnel ", dangerTunnel)

tunnelChoice = 0
while tunnelChoice < 1 or tunnelChoice > 2:
    tunnelChoice = int(input("Choose tunnel 1 or tunnel 2: "))
print("You choose tunnel ", tunnelChoice)
if tunnelChoice == dangerTunnel:
    print("Oh no! You entered the dragon's lair! It eats you!")
else:
    print("You entered an empty tunnel. You are safe for now.")

while int(tunnelChoice) != dangerTunnel:
    print("You survived! You found treasure!")

    # Reset the danger tunnel and ask again so the loop can end eventually
    dangerTunnel = random.randint(1, 2)
    tunnelChoice = input("Pick another tunnel (1 or 2): ")

print("Oh no! You entered the dragon's lair! It eats you!")
