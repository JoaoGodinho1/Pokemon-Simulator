import random
class Attack:
    def __init__(self, name, type,attack_type, power, accuracy,priority):
        self.name = name#Attack name – something just to identify the attack
        self.type = type#Attack typing, which can be Normal, Fire, Water, etc.
        self.attack_type = attack_type
        #Physical or Special, depending on whether the attack uses the Pokémon's Attack or Special Attack stat
        self.power = power#Attack power, which is the base damage it deals
        self.accuracy = accuracy
        #Certain attacks can miss, such as Hyper Beam, which has 90% accuracy
        self.priority = priority 
    #Moves like Quick Attack have higher priority than normal moves

#class status_attack:
#Maybe i will add status attacks like Toxic, Thunder Wave, etc but for now i will just make a simulator that only use damage attacks

class Pokemon:
    def __init__(self, name,types, stats, attacks):
        self.name = name #Name of the Pokémon, which is used to identify the Pokémon
        self.types = types 
        #Pokémon types can be Normal, Fire, Water, etc. Some Pokémon have more than one type—for example, Bulbasaur is both Grass and Poison type. This is used to calculate the effectiveness of attacks.
        self.hp = stats["hp"] 
        #A Pokémon's HP, which represents its health. When its HP reaches 0, the Pokémon faints.
        self.attack = stats["attack"] 
        #Pokémon's Attack, which is used to calculate the damage of physical attacks
        self.defence = stats["defence"] 
        #defence of the Pokémon, used to calculate the damage it takes from physical attacks
        self.speed = stats["speed"] 
        #Pokémon speed, which is used to determine which Pokémon attacks first
        self.sp_attack = stats["sp_attack"] 
        #Pokémon's special attack, which is used to calculate the damage of special attacks
        self.sp_defence = stats["sp_defence"] 
        #A Pokémon's Special defence, which is used to calculate the damage it takes from special attacks
        self.attacks = attacks 
        #List of Pokémon moves—the attacks a Pokémon can use in battle. Here, we’ll use a `.choice` method to select up to 6 moves, with the selection being random.
def pokemon_accuracy(attack):
    accuracy = random.randint(1,100)
    if accuracy <= attack.accuracy:
        return True
    else:
        return False
#This function make the battle, it simulate 500 battle bitween pokemons so i take 1 pokemon anda another they will fight 500 times, a pokemon cant battle him self
def pokemon_damage(attacker, defender, attack):
    #global attacker_damage
    if attack.attack_type == "Physical": #See if the attack is physical or special and calculate the damage accordingly
        attacker_damage = ((((2*100/5)+2)*attack.power*((attacker.attack)/defender.defence))/50)+2 #calculate the damage of the attack based on the attacker's stats and the defender's stats
        if attack.type in attacker.types:
            attacker_damage = attacker_damage * 1.5 #STAB (Same Type Attack Bonus) is a 1.5x multiplier applied to attacks that match the Pokémon's type
            multiplier = 1
            for type in defender.types:
                multiplier *= pokemon_types[attack.type][type]#Calculate the effectiveness of the attack based on the defender's types
            if random.randint(1,24)==1:
                            multiplier *=1.5
            attacker_damage = attacker_damage*multiplier
        else:
            multiplier = 1
            for type in defender.types:
                multiplier *= pokemon_types[attack.type][type]
            if random.randint(1,24)==1:
                multiplier *=1.5
            attacker_damage = attacker_damage*multiplier
    else:
        attacker_damage = ((((2*100/5)+2)*attack.power*((attacker.sp_attack)/defender.sp_defence))/50)+2 #calculate the damage of the attack based on the attacker's stats and the defender's stats
        if attack.type in attacker.types:
            attacker_damage = attacker_damage * 1.5 #STAB (Same Type Attack Bonus) is a 1.5x multiplier applied to attacks that match the Pokémon's type
            multiplier = 1
            for type in defender.types:
                multiplier *= pokemon_types[attack.type][type]#Calculate the effectiveness of the attack based on the defender's types
            if random.randint(1,24)==1:
                            multiplier *=1.5
            attacker_damage = attacker_damage*multiplier
        else:
            multiplier = 1
            for type in defender.types:
                multiplier *= pokemon_types[attack.type][type]
            if random.randint(1,24)==1:
                            multiplier *=1.5
            attacker_damage = attacker_damage*multiplier
    return attacker_damage
#In this function pokemon will simulate 500 battle with eatch other, first e calculate de hp of both pokemon and them e select the attack for both, after the attack is selecter e check for priority attacks, else e check for speed diference, if the pokemons have the same speed i choose 1 randomly, an them i use the function pokemon_damage to calculate the pokemon damage
def batalha(pokemon1, pokemon2):
    #global pokemon1_hp, pokemon2_hp, pokemon1_hp_battle, pokemon2_hp_battle,pokemon1_attack,pokemon2_attack,pokemon1_damage,pokemon2_damage, pokemon1_types, pokemon2_types, pokemon1_victories I think this is not necessary because i will return the pokemon1_victories and i will use it to calculate the percentage of victories of the pokemon1
    battle = 0
    pokemon1_victories = 0 
    pokemon1_hp = (((2 * pokemon1.hp + 31+(252/4)) * 100) // 100 + 100 + 10)
    pokemon2_hp = (((2 * pokemon2.hp + 31+(252/4)) * 100) // 100 + 100 + 10)
    pokemon1_hp_battle = pokemon1_hp
    pokemon2_hp_battle = pokemon2_hp
    while battle < 500:
        pokemon1_hp_battle = pokemon1_hp
        pokemon2_hp_battle = pokemon2_hp
        while ((pokemon1_hp_battle>0)and(pokemon2_hp_battle>0)):
            pokemon1_attack = random.choice(pokemon1.attacks)
            pokemon2_attack = random.choice(pokemon2.attacks)
            if pokemon1_attack.priority==pokemon2_attack.priority:
                if pokemon1.speed > pokemon2.speed:
                    while True:
                        if pokemon1_hp_battle>0:
                            if pokemon_accuracy(pokemon1_attack): #Checks for accuracy also
                                pokemon1_damage = pokemon_damage(pokemon1,pokemon2,pokemon1_attack)
                                pokemon2_hp_battle -= pokemon1_damage
                            else:
                                pokemon1_damage = 0
                        if pokemon2_hp_battle<=0:
                            battle +=1
                            pokemon1_victories+=1
                            break
                        
                        if pokemon2_hp_battle>0: #If pokemon still alive
                            if pokemon_accuracy(pokemon2_attack):
                                pokemon2_damage = pokemon_damage(pokemon2,pokemon1,pokemon2_attack)
                                pokemon1_hp_battle -= pokemon2_damage
                            else:
                                pokemon2_damage = 0

                        if pokemon1_hp_battle<=0:
                            battle +=1
                            break

                if pokemon1.speed < pokemon2.speed:
                    while True:
                        if pokemon2_hp_battle>0:
                            if pokemon_accuracy(pokemon2_attack):
                                pokemon2_damage = pokemon_damage(pokemon2,pokemon1,pokemon2_attack)
                                pokemon1_hp_battle -= pokemon2_damage
                            else:
                                pokemon2_damage = 0
                        if pokemon1_hp_battle<=0:
                            battle +=1
                            break
                        
                        if pokemon1_hp_battle>0:
                            if pokemon_accuracy(pokemon1_attack):
                                pokemon1_damage = pokemon_damage(pokemon1,pokemon2,pokemon1_attack)
                                pokemon2_hp_battle -= pokemon1_damage
                            else:
                                pokemon1_damage = 0 

                        if pokemon2_hp_battle<=0:
                            battle +=1
                            pokemon1_victories   += 1
                            break
                
                if pokemon1.speed == pokemon2.speed:
                    escolha = random.choice([1,2])
                    if escolha == 1:
                        while True:
                            if pokemon1_hp_battle>0:
                                if pokemon_accuracy(pokemon1_attack):
                                    pokemon1_damage = pokemon_damage(pokemon1,pokemon2,pokemon1_attack)
                                    pokemon2_hp_battle -= pokemon1_damage
                                else:
                                    pokemon1_damage = 0
                            if pokemon2_hp_battle<=0:
                                battle +=1
                                pokemon1_victories+= 1
                                break
                            
                            if pokemon2_hp_battle>0:
                                if pokemon_accuracy(pokemon2_attack):
                                    pokemon2_damage = pokemon_damage(pokemon2,pokemon1,pokemon2_attack)
                                    pokemon1_hp_battle -= pokemon2_damage
                                else:
                                    pokemon2_damage = 0
    
                            if pokemon1_hp_battle<=0:
                                battle +=1
                                break
                    else:
                        while True:
                            if pokemon2_hp_battle>0:
                                if pokemon_accuracy(pokemon2_attack):
                                    pokemon2_damage = pokemon_damage(pokemon2,pokemon1,pokemon2_attack)
                                    pokemon1_hp_battle -= pokemon2_damage
                                else:
                                    pokemon2_damage = 0
                            if pokemon1_hp_battle<=0:
                                battle +=1
                                break
                            
                            if pokemon1_hp_battle>0:
                                if pokemon_accuracy(pokemon1_attack):
                                    pokemon1_damage = pokemon_damage(pokemon1,pokemon2,pokemon1_attack)
                                    pokemon2_hp_battle -= pokemon1_damage
                                else:
                                    pokemon1_damage = 0

                            if pokemon2_hp_battle<=0:
                                battle +=1
                                pokemon1_victories+= 1
                                break
                #dar dano
            if pokemon1_attack.priority > pokemon2_attack.priority:
                while True:
                    if pokemon1_hp_battle>0:
                        pokemon1_damage = pokemon_damage(pokemon1,pokemon2,pokemon1_attack)
                        pokemon2_hp_battle -= pokemon1_damage
                    if pokemon2_hp_battle<=0:
                        battle +=1
                        pokemon1_victories += 1
                        break
                    
                    if pokemon2_hp_battle>0:
                        pokemon2_damage = pokemon_damage(pokemon2,pokemon1,pokemon2_attack)
                        pokemon1_hp_battle -= pokemon2_damage

                    if pokemon1_hp_battle<=0:
                        battle +=1
                        break
                
            if pokemon2_attack.priority > pokemon1_attack.priority:
                while True:
                    if pokemon2_hp_battle>0:
                        pokemon2_damage = pokemon_damage(pokemon2,pokemon1,pokemon2_attack)
                        pokemon1_hp_battle -= pokemon2_damage
                    if pokemon1_hp_battle<=0:
                        battle +=1
                        break
                    
                    if pokemon1_hp_battle>0:
                        pokemon1_damage = pokemon_damage(pokemon1,pokemon2,pokemon1_attack)
                        pokemon2_hp_battle -= pokemon1_damage

                    if pokemon2_hp_battle<=0:
                        battle +=1
                        pokemon1_victories += 1
                        break
    return(pokemon1_victories)
#that’s basically where I look for weaknesses and super-effective attacks
pokemon_types = {
    "Normal":{
            "Normal": 1,
            "Fighting": 1,
            "Fly": 1,
            "Poison": 1,
            "Ground": 1,
            "Rock": 0.5,
            "Bug": 1,
            "Ghost": 0,
            "Steel": 0.5,
            "Fire": 1,
            "Water": 1,
            "Grass": 1,
            "Electric": 1,
            "Psychic": 1,
            "Ice": 1,
            "Dragon": 1,
            "Dark": 1,
            "Fairy": 1,
        },
    "Fighting":{
            "Normal": 2,
            "Fighting": 1,
            "Fly": 0.5,
            "Poison": 0.5,
            "Ground": 1,
            "Rock": 2,
            "Bug": 0.5,
            "Ghost": 0,
            "Steel": 2,
            "Fire": 1,
            "Water": 1,
            "Grass": 1,
            "Electric": 1,
            "Psychic": 0.5,
            "Ice": 2,
            "Dragon": 1,
            "Dark": 2,
            "Fairy": 0.5,
        },
    "Fly":{
            "Normal": 1,
            "Fighting": 2,
            "Fly": 1,
            "Poison": 1,
            "Ground": 1,
            "Rock": 0.5,
            "Bug": 2,
            "Ghost": 1,
            "Steel": 0.5,
            "Fire": 1,
            "Water": 1,
            "Grass": 2,
            "Electric": 0.5,
            "Psychic": 1,
            "Ice": 1,
            "Dragon": 1,
            "Dark": 1,
            "Fairy": 1,
         },
    "Poison":{
            "Normal": 1,
             "Fighting": 1,
             "Fly": 1,
             "Poison": 0.5,
             "Ground": 0.5,
             "Rock": 0.5,
             "Bug": 1,
             "Ghost": 0.5,
             "Steel": 0,
             "Fire": 1,
             "Water": 1,
             "Grass": 2,
             "Electric": 1,
             "Psychic": 1,
             "Ice": 1,
             "Dragon": 1,
             "Dark": 1,
             "Fairy": 2,
        },
    "Ground":{
            "Normal": 1,
            "Fighting": 1,
            "Fly": 0,
            "Poison": 2,
            "Ground": 1,
            "Rock": 2,
            "Bug": 0.5,
            "Ghost": 1,
            "Steel": 2,
            "Fire": 2,
            "Water": 1,
            "Grass": 0.5,
            "Electric": 1,
            "Psychic": 1,
            "Ice": 1,
            "Dragon": 1,
            "Dark": 1,
            "Fairy": 1,
        },
    "Rock":{
            "Normal": 1,
            "Fighting":0.5,
            "Fly": 2,
            "Poison": 1,
            "Ground": 0.5,
            "Rock": 1,
            "Bug": 2,
            "Ghost": 1,
            "Steel": 0.5,
            "Fire": 2,
            "Water": 1,
            "Grass": 1,
            "Electric": 1,
            "Psychic": 1,
            "Ice": 2,
            "Dragon": 1,
            "Dark": 1,
            "Fairy": 1,
        },
    "Bug":{
            "Normal": 1,
            "Fighting": 0.5,
            "Fly": 0.5,
            "Poison": 0.5,
            "Ground": 1,
            "Rock": 0.5,
            "Bug": 1,
            "Ghost": 0.5,
            "Steel": 0.5,
            "Fire": 0.5,
            "Water": 1,
            "Grass": 2,
            "Electric": 1,
            "Psychic": 2,
            "Ice": 1,
            "Dragon": 1,
            "Dark": 2,
            "Fairy": 0.5,
        },
    "Ghost":{
            "Normal": 0,
            "Fighting": 1,
            "Fly": 1,
            "Poison": 1,
            "Ground": 1,
            "Rock": 1,
            "Bug": 1,
            "Ghost": 2,
            "Steel": 0.5,
            "Fire": 1,
            "Water": 1,
            "Grass": 1,
            "Electric": 1,
            "Psychic": 2,
            "Ice": 1,
            "Dragon": 1,
            "Dark": 0.5,
            "Fairy": 1,
        },
    "Steel":{
            "Normal": 1,
            "Fighting": 1,
            "Fly": 1,
            "Poison": 1,
            "Ground": 1,
            "Rock": 2,
            "Bug": 1,
            "Ghost": 1,
            "Steel": 0.5,
            "Fire": 0.5,
            "Water": 0.5,
            "Grass": 1,
            "Electric": 0.5,
            "Psychic": 1,
            "Ice": 2,
            "Dragon": 1,
            "Dark": 1,
            "Fairy": 2,
        },
    "Fire":{
            "Normal": 1,
            "Fighting": 1,
            "Fly": 1,
            "Poison": 1,
            "Ground": 1,
            "Rock": 0.5,
            "Bug": 2,
            "Ghost": 1,
            "Steel": 2,
            "Fire": 0.5,
            "Water": 0.5,
            "Grass": 2,
            "Electric": 1,
            "Psychic": 1,
            "Ice": 2,
            "Dragon": 0.5,
            "Dark": 1,
            "Fairy": 1,
        },
    "Water":{
            "Normal": 1,
            "Fighting": 1,
            "Fly": 1,
            "Poison": 1,
            "Ground": 2,
            "Rock": 2,
            "Bug": 1,
            "Ghost": 1,
            "Steel": 1,
            "Fire": 2,
            "Water": 0.5,
            "Grass": 0.5,
            "Electric": 1,
            "Psychic": 1,
            "Ice": 1,
            "Dragon": 0.5,
            "Dark": 1,
            "Fairy": 1,
        },
    "Grass":{
            "Normal": 1,
            "Fighting": 1,
            "Fly": 0.5,
            "Poison": 0.5,
            "Ground": 2,
            "Rock": 2,
            "Bug": 0.5,
            "Ghost": 1,
            "Steel": 0.5,
            "Fire": 0.5,
            "Water": 2,
            "Grass": 0.5,
            "Electric": 1,
            "Psychic": 1,
            "Ice": 1,
            "Dragon": 0.5,
            "Dark": 1,
            "Fairy": 1,
        },
    "Electric":{
            "Normal": 1,
            "Fighting": 1,
            "Fly": 2,
            "Poison": 1,
            "Ground": 0,
            "Rock": 1,
            "Bug": 1,
            "Ghost": 1,
            "Steel": 1,
            "Fire": 1,
            "Water": 2,
            "Grass": 0.5,
            "Electric": 0.5,
            "Psychic": 1,
            "Ice": 1,
            "Dragon": 0.5,
            "Dark": 1,
            "Fairy": 1,
        },
    "Psychic":{
            "Normal": 1,
            "Fighting": 2,
            "Fly": 1,
            "Poison": 2,
            "Ground": 1,
            "Rock": 1,
            "Bug": 1,
            "Ghost": 1,
            "Steel": 0.5,
            "Fire": 1,
            "Water": 1,
            "Grass": 1,
            "Electric": 1,
            "Psychic": 0.5,
            "Ice": 1,
            "Dragon": 1,
            "Dark": 0,
            "Fairy": 1,
        },
    "Ice":{
            "Normal": 1,
            "Fighting": 1,
            "Fly": 2,
            "Poison": 1,
            "Ground": 1,
            "Rock": 1,
            "Bug": 1,
            "Ghost": 1,
            "Steel": 0.5,
            "Fire": 0.5,
            "Water": 0.5,
            "Grass": 2,
            "Electric": 1,
            "Psychic": 1,
            "Ice": 0.5,
            "Dragon": 2,
            "Dark": 1,
            "Fairy": 1,
        },
    "Dragon":{
            "Normal": 1,
            "Fighting": 1,
            "Fly": 1,
            "Poison": 1,
            "Ground": 1,
            "Rock": 1,
            "Bug": 1,
            "Ghost": 1,
            "Steel": 0.5,
            "Fire": 1,
            "Water": 1,
            "Grass": 1,
            "Electric": 1,
            "Psychic": 1,
            "Ice": 1,
            "Dragon": 2,
            "Dark": 1,
            "Fairy": 0,
        },
    "Dark":{
            "Normal": 1,
            "Fighting": 0.5,
            "Fly": 1,
            "Poison": 1,
            "Ground": 1,
            "Rock": 1,
            "Bug": 1,
            "Ghost": 2,
            "Steel": 1,
            "Fire": 1,
            "Water": 1,
            "Grass": 1,
            "Electric": 1,
            "Psychic": 2,
            "Ice": 1,
            "Dragon": 1,
            "Dark": 0.5,
            "Fairy": 0.5,
        },
    "Fairy":{
            "Normal": 1,
            "Fighting": 2,
            "Fly": 1,
            "Poison": 0.5,
            "Ground": 1,
            "Rock": 1,
            "Bug": 1,
            "Ghost": 1,
            "Steel": 0.5,
            "Fire": 0.5,
            "Water": 1,
            "Grass": 1,
            "Electric": 1,
            "Psychic": 1,
            "Ice": 1,
            "Dragon": 2,
            "Dark": 2,
            "Fairy": 1,
        },   
}

#Create the attacks , name, type, Physical or special could be stats but im lazy to do that, power , accuracy, priority
#Attacks like Hyper beam have been Reworked because i dont wanna do the mechanic that makes the pokemon who uses Hyper Beam rest for 1 turn :)
#Normal Attacks
tackel = Attack("Tackel", "Normal", "Physical", 40, 100, 0)
bodyslam = Attack("Body Slam", "Normal", "Physical", 85, 100, 0)
quickattack = Attack("Quick Attack", "Normal", "Physical", 40, 100, 1)
extremespeed = Attack("Extreme Speed", "Normal", "Physical", 80, 100, 2)
slash = Attack("Slash", "Normal", "Physical", 70, 100, 0)
scratch = Attack("Scratch", "Normal", "Physical", 40, 100, 0)
hyperbeam = Attack("Hyper Beam", "Normal", "Special", 120 , 90, -1) 
hypervoice = Attack("Hyper Voice", "Normal", "Special", 90, 100, 0)
hyperfang = Attack("Hyper Fang", "Normal", "Physical", 80, 90, 0)
razorwind = Attack("Razor Wind", "Normal", "Special", 80, 100, -1)
triattack = Attack("Tri Attack", "Normal", "Special", 90, 100, 0)
uproar = Attack("Uproar", "Normal", "Special", 90, 100, 0)
#Fighting Attacks
aurasphere = Attack("Aura_Sphere", "Fighting", "Special", 80, 100,0)
brickbreak = Attack("Brick Break", "Fighting", "Physical", 75, 100, 0)
closecombat = Attack("Close Combat", "Fighting", "Physical", 110, 100, 0)
focusblast = Attack("Focus Blast", "Fighting", "Special", 120, 70,0)
machpunch = Attack("Mach Punch", "Fighting", "Physical", 40, 100, 1)
sacredsword = Attack("Sacred Sword", "Fighting", "Physical", 90, 100, 0)
vacuumwave = Attack("Vacuum Wave", "Fighting", "Special", 40, 100, 1)
collisioncourse = Attack("Collision Course", "Fighting","Physical", 100,100,0)
hammerarm = Attack("Hammer Arm", "Fighting", "Physical", 100,90,0)
rochsmash = Attack("Rock Smash", "Fighting", "Physical", 40, 100, 0)
superpower = Attack("Super Power", "Fighting", "Physical", 125, 100, 0)
vitalthrow = Attack("Vital Throw","Fighting", "Physical", 70, 100, -5)
#Fly Attacks
wingattack = Attack("Wing Attack","Fly","Physical", 60, 100, 0)
pluck = Attack("Pluck", "Fly", "Physical", 65, 100, 0)
peck = Attack("Peck", "Fly", "Physical", 35, 100,0)
hurricane = Attack("Hurricane", "Fly", "Special", 110, 70, 0)
acrobatics = Attack("Acrobatics", "Fly", "Physical", 55, 100, 0)
aeroblast = Attack("Aeroblast", "Fly", "Special", 105, 90, 0)
airslash = Attack("Air Slash", "Fly", "Special", 80, 95, 0)
chatter = Attack("Chatter","Fly", "Special", 80, 100, 0)
aircutter = Attack("Air Cutter", "Fly","Special",65,95,0)
floatyfall = Attack("Floaty Fall", "Fly","Physical", 95, 95,0)
breakwind = Attack("Break Wind", "Fly","Special", 100, 85, 0)
bravebird = Attack("Brave Bird", "Fly","Physical", 130, 100, 0)
#Poison Attacks
venoshock = Attack("Venoshock", "Poison", "Special", 65, 100, 0)
smog = Attack("Smog","Poison", "Special", 30, 80, 0)
sludgewave = Attack("Sludge Wave", "Poison", "Special", 95, 100, 0)
sludgebomb = Attack("Sludge Bomb", "Poison", "Special", 100, 100, 0)
sludge = Attack("Sludge", "Poison", "Special", 70, 100, 0)
poisontail = Attack("Poison Tail", "Poison", "Physical", 60, 100, 0)
poisonsting = Attack("Poison Sting", "Poison", "Physical", 30, 100, 0)
poisonjab = Attack("Poison Jab", "Poison", "Physical", 85, 100, 0)
poisonfang = Attack("Poison Fang", "Poison", "Physical", 60, 100, 0)
noxioustorque = Attack("Noxious Torque", "Poison", "Physical", 110, 100, 0)
gunkshot = Attack("Gunk Shot", "Poison", "Physical", 130, 80,0)
acid = Attack("Acid", "Poison", "Special", 40, 100, 0)
#Ground Attacks
boneclub = Attack("Bone Club", "Ground", "Physical", 70, 85, 0)
bulldoze = Attack("Bulldoze", "Ground","Physical", 70, 100, 0)
drillrun = Attack("Drill Run", "Ground", "Physical", 85, 95, 0)
earthpower = Attack("Earth Power", "Ground", "Special", 90, 100, 0)
earthquake = Attack("Earthquake", "Ground", "Physical", 120, 100, 0)
mudbomb = Attack("Mud Bomb", "Ground", "Special", 65,85,0)
mudshot = Attack("Mud Shot", "Ground", "Special", 55,95,0)
highhorsepower = Attack("High Horsepower", "Ground", "Physical", 95, 95, 0)
headlongrush = Attack("Headlong Rush", "Ground", "Physical", 120, 95, 0)
thousandwaves = Attack("Thousand Waves", "Ground", "Physical", 90,100,0)
stompingtantrum = Attack("Stomping Tantrum","Ground" ,"Physical", 75, 100, 0)
schorchingsands = Attack("Schorching Sands", "Ground", "Special", 70, 100, 0)
#Rock Attacks
accelerock = Attack("Accelerock", "Rock", "Physical", 40, 100, 1) #I Know Licanrock is the only one that learn this move but i dont care, i just want to make a simulator
ancientpower = Attack("Ancient Power", "Rock", "Special", 60, 100, 0)
mightycleave = Attack("Mighty Cleave", "Rock", "Physical", 95, 100, 0)
powergem = Attack("Power Gem", "Rock", "Special", 80, 100, 0)
rockslide = Attack("Rock Slide", "Rock", "Physical", 75, 90, 0)
rockthrow = Attack("Rock Throw", "Rock", "Physical", 50, 90, 0)
meteorbeam = Attack("Meteor Beam", "Rock", "Special", 120, 90, -1)
stoneedge = Attack("Stone Edge", "Rock", "Physical", 100, 80, 0)
stoneaxe = Attack("Stone Axe", "Rock", "Physical", 65, 100, 0)#Maybe i will add rocks stick web climate etc but for now i will just balance some attacks
diamondstorm = Attack("Diamond Storm", "Rock", "Physical", 110, 95, 0)
headsmash = Attack("Head Smash", "Rock", "Physical", 110, 80, -1)
rockwrecker = Attack("Rock Wrecker", "Rock", "Physical", 120, 90, -1)

#Bug Attacks
bugbuzz = Attack("Bug Buzz", "Bug", "Special", 90, 100, 0)
bugbite = Attack("Bug Bite", "Bug", "Physical", 60, 100, 0)
attackorder = Attack("Attack Order", "Bug", "Physical", 95, 100, 0)
firstimpression = Attack("First Impression", "Bug", "Physical", 85, 100, 1)
megahorn = Attack("Megahorn", "Bug", "Physical", 120, 85, 0)
x_scissor = Attack("X-Scissor", "Bug", "Physical", 80, 100, 0)
strugglebug = Attack("Struggle Bug", "Bug", "Special", 50, 100, 0)
signalbeam = Attack("Signal Beam", "Bug", "Special", 75, 100, 0)
pollenpuff = Attack("Pollen Puff", "Bug", "Special", 90, 100, 0)
steamroller = Attack("Steamroller", "Bug", "Physical", 70, 100, 0)
silverwind = Attack("Silver Wind", "Bug", "Special", 75, 100, 0)
furrycutter = Attack("Fury Cutter", "Bug", "Physical", 50, 95, 0)

#Ghost Attacks
shadowball = Attack("Shadow Ball", "Ghost", "Special", 80, 100, 0)
shadowclaw = Attack("Shadow Claw", "Ghost", "Physical", 70, 100, 0)
shadowpunch = Attack("Shadow Punch", "Ghost", "Physical", 60, 100, 0)
shadowsneak = Attack("Shadow Sneak", "Ghost", "Physical", 40, 100, 1)
bittermalice = Attack("Bitter Malice", "Ghost", "Special", 90, 100, 0)
astralbarrage = Attack("Astral Barrage", "Ghost", "Physical", 120, 100, 0)
hex = Attack("Hex", "Ghost", "Special", 70, 100, 0)
ominouswind = Attack("Ominous Wind", "Ghost", "Special", 75, 100, 0)
phantomforce = Attack("Phantom Force", "Ghost", "Physical", 90, 100, -1)
poltergeist = Attack("Poltergeist", "Ghost", "Physical", 110, 90, 0)
moongeistbeam = Attack("Moongeist Beam", "Ghost", "Special", 100, 100, 0)
nightshade = Attack("Night Shade", "Ghost", "Special", 100, 100, 0)
#Steel Attacks
bulletpunch = Attack("Bullet Punch", "Steel", "Physical", 40, 100, 1)
flashcannon = Attack("Flash Cannon", "Steel", "Special", 80, 100, 0)
ironhead = Attack("Iron Head", "Steel", "Physical", 80, 100, 0)
irotail = Attack("Iron Tail", "Steel", "Physical", 100, 75, 0)
makeitrain = Attack("Make It Rain", "Steel", "Special", 120, 100, 0)
metalclaw = Attack("Metal Claw", "Steel", "Physical", 50, 95, 0)
meteormash = Attack("Meteor Mash", "Steel", "Physical", 90, 90, 0)
smartstrike = Attack("Smart Strike", "Steel", "Physical", 70, 100, 0)
steelbeam = Attack("Steel Beam", "Steel", "Special", 110, 95, -1)
steelwing = Attack("Steel Wing", "Steel", "Physical", 70, 90, 0)
sunsteelstrike = Attack("Sunsteel Strike", "Steel", "Physical", 100, 100, 0)
mirrorshot = Attack("Mirror Shot", "Steel", "Special", 70, 85, 0)
#Fire Attacks
firespin = Attack("Fire Spin", "Fire", "Special", 40, 85, 0)
flamethrower = Attack("Flamethrower", "Fire", "Special", 90, 100, 0)
fireblast = Attack("Fire Blast", "Fire", "Special", 110, 85, 0)
firepunch = Attack("Fire Punch", "Fire", "Physical", 75, 100, 0)
temperflare = Attack("Temper Flare", "Fire", "Physical", 75, 100, 0)
firefang = Attack("Fire Fang", "Fire", "Physical", 65, 100, 0)
sacredfire = Attack("Sacred Fire", "Fire", "Physical", 100, 95, 0)
mysticalfire = Attack("Mystical Fire", "Fire", "Special", 75, 100, 0)
heatwave = Attack("Heat Wave", "Fire", "Special", 95, 90, 0)
flamecharge = Attack("Flame Charge", "Fire", "Physical", 50, 100, 0)
ember = Attack("Flame Burst", "Fire", "Special", 40, 100, 0)
blazingtorque = Attack("Blazing Torque", "Fire", "Physical", 80, 100, 0)
#Water Attacks
watergun = Attack("Water Gun", "Water", "Special", 40, 100, 0)
waterpulse = Attack("Water Pulse", "Water", "Special", 60, 100, 0)
waterfall = Attack("Waterfall", "Water", "Physical", 80, 100, 0)
hydropump = Attack("Hydro Pump", "Water", "Special", 110, 80, 0)
surf = Attack("Surf", "Water", "Special", 90, 100, 0)
aquajet = Attack("Aqua Jet", "Water", "Physical", 40, 100, 1)
scald = Attack("Scald", "Water", "Special", 80, 100, 0)
liquidation = Attack("Liquidation", "Water", "Physical", 85, 100, 0)
aquatail = Attack("Aqua Tail", "Water", "Physical", 90, 90, 0)
bubble = Attack("Bubble", "Water", "Special", 50, 100, 0)
chillingwater = Attack("Chilling Water", "Water", "Special", 70, 100, 0)
crabhammer = Attack("Crab Hammer", "Water", "Physical", 100, 90, 0)
#Grass Attacks
branchpoke = Attack("Branch Poke", "Grass", "Physical", 70, 100, 0)
gigadrain = Attack("Giga Drain", "Grass", "Special", 80, 100, 0)
megadrain = Attack("Mega Drain", "Grass", "Special", 45, 100, 0)
flowertrick = Attack("Flower Trick", "Grass", "Physical", 90, 100, 0)
grassyglide = Attack("Grassy Glide", "Grass", "Physical", 70, 100, 1)
woodhammer = Attack("Wood Hammer", "Grass", "Physical", 110, 100, 0)
magicalleaf = Attack("Magical Leaf", "Grass", "Special", 60, 100, 0)
vinewhip = Attack("Vine Whip", "Grass", "Physical", 45, 100, 0)
leafblade = Attack("Leaf Blade", "Grass", "Physical", 90, 100, 0)
energyball = Attack("Energy Ball", "Grass", "Special", 90, 100, 0)
seedbomb = Attack("Seed Bomb", "Grass", "Physical", 80, 100, 0)
razorleaf = Attack("Razor Leaf", "Grass", "Physical", 55, 95, 0)
#Electric Attacks
buzzybuzz = Attack("Buzzy Buzz", "Electric", "Special", 90, 100, 0)
boltbreak = Attack("Bolt Break", "Electric", "Physical", 90, 100, 0)
boltstrike = Attack("Bolt Strike", "Electric", "Physical", 130, 85, 0)
discharge = Attack("Discharge", "Electric", "Special", 80, 100, 0)
chargebeam = Attack("Charge Beam", "Electric", "Special", 50, 90, 0)
electroweb = Attack("Electroweb", "Electric", "Special", 55, 95, 0)
nuzzle = Attack("Nuzzle", "Electric", "Physical", 30, 100, 1)
spark = Attack("Spark", "Electric", "Physical", 65, 100, 0)
supercellslam = Attack("Supercell Slam", "Electric", "Physical", 100, 95, 0)
thunder = Attack("Thunder", "Electric", "Special", 110, 70, 0)
thunderbolt = Attack("Thunderbolt", "Electric", "Special", 90, 100, 0)
thunderpunch = Attack("Thunder Punch", "Electric", "Physical", 75, 100, 0)
#Psychic Attacks
zenheadbutt = Attack("Zen Headbutt", "Psychic", "Physical", 80, 90, 0)
psychic = Attack("Psychic", "Psychic", "Special", 90, 100, 0)
psyshock = Attack("Psyshock", "Psychic", "Special", 80, 100, 0)
psystrike = Attack("Psystrike", "Psychic", "Special", 100, 100, 0)
psybeam = Attack("Psybeam", "Psychic", "Special", 65, 100, 0)
psychocut = Attack("Psycho Cut", "Psychic", "Physical", 70, 100, 0)
psyblade = Attack("Psyblade", "Psychic", "Physical", 85, 100, 0)
psychoboost = Attack("Psycho Boost", "Psychic", "Special", 130, 90, 0)
psychicfangs = Attack("Psychic Fangs", "Psychic", "Physical", 85, 100, 0)
extrassensory = Attack("Extrasensory", "Psychic", "Special", 80, 100, 0)
luminacrash = Attack("Lumina Crash", "Psychic", "Special", 80, 100, 0)
psyshieldbash = Attack("Psyshield Bash", "Psychic", "Physical", 70, 95, 0)
#Ice
aurorabeam = Attack("Aurora Beam", "Ice", "Special", 65, 100, 0)
avalanche = Attack("Avalanche", "Ice", "Physical", 60, 100, 0)
blizzard = Attack("Blizzard", "Ice", "Special", 110, 70, 0)
freeze_dry = Attack("Freeze-Dry", "Ice", "Special", 70, 100, 0)
icebeam = Attack("Ice Beam", "Ice", "Special", 90, 100, 0)
iceshard = Attack("Ice Shard", "Ice", "Physical", 40, 100, 1)
icepunch = Attack("Ice Punch", "Ice", "Physical", 75, 100, 0)
icefang = Attack("Ice Fang", "Ice", "Physical", 65, 95, 0)
icywind = Attack("Icy Wind", "Ice", "Special", 55, 95, 0)
icehammer = Attack("Ice Hammer", "Ice", "Physical", 100, 90, 0)
iceburn = Attack("Ice Burn", "Ice", "Special", 110, 90, -1)
mountaingale = Attack("Mountain Gale", "Ice", "Physical", 100, 85, -1)
#Dragon
outrage = Attack("Outrage", "Dragon", "Physical", 110, 100, -1)
breakingswipe = Attack("Breaking Swipe", "Dragon", "Physical", 60, 100, 0)
dracometeor = Attack("Draco Meteor", "Dragon", "Special", 130, 90, -1)
dragonclaw = Attack("Dragon Claw", "Dragon", "Physical", 80, 100, 0)
dragonpulse = Attack("Dragon Pulse", "Dragon", "Special", 85, 100, 0)
dragonbreath = Attack("Dragon Breath", "Dragon", "Special", 60, 100, 0)
dragonrush = Attack("Dragon Rush", "Dragon", "Physical", 100, 75, 0)
dragontail = Attack("Dragon Tail", "Dragon", "Physical", 60, 90, 0)
dynamaxcannon = Attack("Dynamax Cannon", "Dragon", "Special", 100, 100, 0)
roaroftime = Attack("Roar of Time", "Dragon", "Special", 120, 90, -1)
spacialrend = Attack("Spacial Rend", "Dragon", "Special", 100, 95, 0)
glaiverush = Attack("Glaive Rush", "Dragon", "Physical", 100, 100, -1)
#Dark
suckerpunch = Attack("Sucker Punch", "Dark", "Physical", 70, 100, 1)
knockoff = Attack("Knock Off", "Dark", "Physical", 65, 100, 0)
darkpulse = Attack("Dark Pulse", "Dark", "Special", 80, 100, 0)
crunch = Attack("Crunch", "Dark", "Physical", 80, 100, 0)
ceaselessedge = Attack("Ceaseless Edge", "Dark", "Physical", 65, 100, 0)
darkestlariat = Attack("Darkest Lariat", "Dark", "Physical", 85, 100, 0)
baddybad = Attack("Baddy Bad", "Dark", "Special", 90, 100, 0)
fierywrath = Attack("Fiery Wrath", "Dark", "Special", 80, 100, 0)
snarl = Attack("Snarl", "Dark", "Special", 55, 95, 0)
kottowclive = Attack("Kottow Clive", "Dark", "Physical", 85, 100, 0)
bite = Attack("Bite", "Dark", "Physical", 60, 100, 0)
wickedblow = Attack("Wicked Blow", "Dark", "Physical", 80, 100, 0)
#Fairy
alluringvoice = Attack("Alluring Voice", "Fairy", "Special", 80, 100, 0)
dazzlinggleam = Attack("Dazzling Gleam", "Fairy", "Special", 80, 100, 0)
disarmingvoice = Attack("Disarming Voice", "Fairy", "Special", 40, 100, 0)
fairywind = Attack("Fairy Wind", "Fairy", "Special", 40, 100, 0)
magicaltorque = Attack("Magical Torque", "Fairy", "Physical", 100, 100, 0)
playrough = Attack("Play Rough", "Fairy", "Physical", 90, 90, 0)
spiritbreak = Attack("Spirit Break", "Fairy", "Physical", 75, 100, 0)
sparklyswirl = Attack("Sparkly Swirl", "Fairy", "Special", 90, 100, 0)
fleurcannon = Attack("Fleur Cannon", "Fairy", "Special", 120, 90, -1)
mistyexplosion = Attack("Misty Explosion", "Fairy", "Special", 110, 100, -1)
lightofruin = Attack("Light of Ruin", "Fairy", "Special", 120, 90, -1)
moonblast = Attack("Moonblast", "Fairy", "Special", 95, 100, 0)


#Pokemons
# Pokedex: 001 | Simulator: 001
bulbasaur = Pokemon("Bulbasaur",
                    ["Grass", "Poison"],
                    stats={
                        "hp": 45,
                        "attack": 49,
                        "defence": 49,
                        "sp_attack": 65,
                        "sp_defence": 65,
                        "speed": 45
                    },
                    attacks=[tackel, smog, megadrain, quickattack]
                    )

# Pokedex: 002 | Simulator: 002
ivysaur = Pokemon("Ivysaur",
                    ["Grass", "Poison"],
                    stats={
                        "hp": 60,
                        "attack": 62,
                        "defence": 63,
                        "sp_attack": 80,
                        "sp_defence": 80,
                        "speed": 60
                    },
                    attacks=[tackel, acid, razorleaf, megadrain, quickattack]
                    )

# Pokedex: 003 | Simulator: 003
venusaur = Pokemon("Venusaur",
                    ["Grass", "Poison"],
                    stats={
                        "hp": 80,
                        "attack": 82,
                        "defence": 83,
                        "sp_attack": 100,
                        "sp_defence": 100,
                        "speed": 80
                    },
                    attacks=[gigadrain, sludgebomb, sludgewave, quickattack, leafblade, earthpower]
                    )

# Pokedex: 003 | Simulator: 004
mega_venusaur = Pokemon("Mega Venusaur",
                    ["Grass","Poison"],
                    stats={
                        "hp":80,
                        "attack":100 ,
                        "defence":123,
                        "sp_attack": 122,
                        "sp_defence":120,
                        "speed":80
                    },
                    attacks=[gigadrain, sludgebomb, sludgewave, quickattack, leafblade, earthpower]
                    )

# Pokedex: 004 | Simulator: 005
charmander = Pokemon("Charmander",
                    ["Fire"],
                    stats={
                        "hp":39,
                        "attack":52,
                        "defence":43,
                        "sp_attack":60,
                        "sp_defence":50,
                        "speed":65
                    },
                    attacks = [ember, slash, dragonbreath, quickattack]
                    )

# Pokedex: 005 | Simulator: 006
charmeleon = Pokemon("Charmeleon",
                     ["Fire"],
                     stats={
                         "hp": 58,
                         "attack":64,
                         "defence": 58,
                         "sp_attack": 80,
                         "sp_defence": 65,
                         "speed": 80,
                     },
                     attacks = [firepunch,dragonpulse, slash, quickattack,firespin ]
                     )

# Pokedex: 006 | Simulator: 007
charizard = Pokemon("Charizard",
                    ["Fire","Fly"],
                    stats={
                        "hp": 78,
                        "attack": 84,
                        "defence":78,
                        "sp_attack": 109,
                        "sp_defence": 85,
                        "speed": 100
                    },
                    attacks=[flamethrower, firepunch, dragonclaw, dragonpulse, heatwave, slash]
                    )

# Pokedex: 006 | Simulator: 008
mega_charizard_x = Pokemon("Mega Charizard X",
                    ["Fire", "Dragon"],
                    stats={
                        "hp": 78,
                        "attack": 130,
                        "defence": 111,
                        "sp_attack": 130,
                        "sp_defence": 85,
                        "speed": 100
                    },
                    attacks=[flamethrower, firepunch, dragonclaw, dragonpulse, heatwave, slash]
                    )

# Pokedex: 006 | Simulator: 009
mega_charizard_y = Pokemon("Mega Charizard Y",
                    ["Fire", "Fly"],
                    stats={
                        "hp": 78,
                        "attack": 104,
                        "defence": 78,
                        "sp_attack": 159,
                        "sp_defence": 115,
                        "speed": 100
                    },
                    attacks=[flamethrower, fireblast, heatwave, airslash, dragonpulse, hurricane]
                    )

# Pokedex: 007 | Simulator: 010
squirtle = Pokemon("Squirtle",
                    ["Water"],
                    stats={
                       "hp": 44,
                       "attack": 48,
                       "defence": 65,
                       "sp_attack": 50,
                       "sp_defence": 64,
                       "speed": 43
                    },
                    attacks=[tackel, watergun, bubble, aquajet]
                    )

# Pokedex: 008 | Simulator: 011
wartortle = Pokemon("Wartortle",
                    ["Water"],
                    stats={
                        "hp": 59,
                        "attack": 63,
                        "defence": 80,
                        "sp_attack": 65,
                        "sp_defence": 80,
                        "speed": 58,
                    },
                    attacks=[watergun, waterpulse, aquajet, bite, waterfall]
                    )

# Pokedex: 009 | Simulator: 012
blastoise = Pokemon("Blastoise",
                    ["Water"],
                    stats={
                        "hp": 79,
                        "attack": 83,
                        "defence": 100,
                        "sp_attack": 85,
                        "sp_defence": 105,
                        "speed": 78,
                    },
                    attacks=[surf, hydropump, liquidation, icebeam, flashcannon, aquajet]
                    )

# Pokedex: 009 | Simulator: 013
mega_blastoise = Pokemon("Mega Blastoise",
                    ["Water"],
                    stats={
                        "hp": 79,
                        "attack": 103,
                        "defence": 120,
                        "sp_attack": 135,
                        "sp_defence": 115,
                        "speed": 78
                    },
                    attacks=[surf, hydropump, liquidation, icebeam, flashcannon, aquajet]
                    )

# Pokedex: 010 | Simulator: 014
caterpie = Pokemon("Caterpie",
                   ["Bug"],
                   stats={
                        "hp": 45,
                        "attack": 30,
                        "defence": 35,
                        "sp_attack": 20,
                        "sp_defence": 20,
                        "speed": 45
                   },
                   attacks=[tackel, bugbite, furrycutter, strugglebug]
                   )

# Pokedex: 011 | Simulator: 015
metapod = Pokemon("Metapod",
                  ["Bug"],
                  stats={
                    "hp": 50,
                    "attack": 20,
                    "defence": 55,
                    "sp_attack": 25,
                    "sp_defence": 25,
                    "speed": 30
                  },
                  attacks=[tackel, bugbite, furrycutter, strugglebug, quickattack]
                  )

# Pokedex: 012 | Simulator: 016
butterfree = Pokemon("Butterfree",
                  ["Bug", "Fly"],
                  stats={
                      "hp": 60,
                      "attack": 45,
                      "defence": 50,
                      "sp_attack": 90,
                      "sp_defence": 80,
                      "speed": 70,
                  },
                  attacks=[bugbuzz, silverwind, airslash, psychic, psybeam, hurricane]
                  )

# Pokedex: 013 | Simulator: 017
weedle = Pokemon("Weedle",
                  ["Bug", "Poison"],
                  stats={
                      "hp": 40,
                      "attack": 35,
                      "defence": 30,
                      "sp_attack": 20,
                      "sp_defence": 20,
                      "speed": 50,
                  },
                  attacks=[poisonsting, bugbite, tackel, furrycutter]
                  )

# Pokedex: 014 | Simulator: 018
kakuna = Pokemon("Kakuna",
                  ["Bug", "Poison"],
                  stats={
                      "hp": 45,
                      "attack": 25,
                      "defence": 50,
                      "sp_attack": 25,
                      "sp_defence": 25,
                      "speed": 35,
                  },
                  attacks=[poisonsting, tackel, bugbite, furrycutter, strugglebug]
                  )

# Pokedex: 015 | Simulator: 019
beedrill = Pokemon("Beedrill",
                  ["Bug", "Poison"],
                  stats={
                      "hp": 65,
                      "attack": 90,
                      "defence": 40,
                      "sp_attack": 45,
                      "sp_defence": 80,
                      "speed": 75,
                  },
                  attacks=[poisonjab, x_scissor, megahorn, drillrun, bugbite, acrobatics]
                  )

# Pokedex: 015 | Simulator: 020
mega_beedrill = Pokemon("Mega Beedrill",
                  ["Bug", "Poison"],
                  stats={
                      "hp": 65,
                      "attack": 150,
                      "defence": 40,
                      "sp_attack": 15,
                      "sp_defence": 80,
                      "speed": 145,
                  },
                  attacks=[poisonjab, x_scissor, megahorn, drillrun, bugbite, acrobatics]
                  )

# Pokedex: 016 | Simulator: 021
pidgey = Pokemon("Pidgey",
                  ["Normal", "Fly"],
                  stats={
                      "hp": 40,
                      "attack": 45,
                      "defence": 40,
                      "sp_attack": 35,
                      "sp_defence": 35,
                      "speed": 56,
                  },
                  attacks=[peck, wingattack, tackel, quickattack]
                  )

# Pokedex: 017 | Simulator: 022
pidgeotto = Pokemon("Pidgeotto",
                  ["Normal", "Fly"],
                  stats={
                      "hp": 63,
                      "attack": 60,
                      "defence": 55,
                      "sp_attack": 50,
                      "sp_defence": 50,
                      "speed": 71,
                  },
                  attacks=[wingattack, pluck, quickattack, aircutter, acrobatics]
                  )

# Pokedex: 018 | Simulator: 023
pidgeot = Pokemon("Pidgeot",
                  ["Normal", "Fly"],
                  stats={
                      "hp": 83,
                      "attack": 80,
                      "defence": 75,
                      "sp_attack": 70,
                      "sp_defence": 70,
                      "speed": 101,
                  },
                  attacks=[wingattack, airslash, hurricane, bravebird, quickattack, hypervoice]
                  )

# Pokedex: 018 | Simulator: 024
mega_pidgeot = Pokemon("Mega Pidgeot",
                  ["Normal", "Fly"],
                  stats={
                      "hp": 83,
                      "attack": 80,
                      "defence": 80,
                      "sp_attack": 135,
                      "sp_defence": 80,
                      "speed": 121,
                  },
                  attacks=[wingattack, airslash, hurricane, bravebird, quickattack, hypervoice]
                  )

# Pokedex: 019 | Simulator: 025
rattata = Pokemon("Rattata",
                  ["Normal"],
                  stats={
                      "hp": 30,
                      "attack": 56,
                      "defence": 35,
                      "sp_attack": 25,
                      "sp_defence": 35,
                      "speed": 72,
                  },
                  attacks=[tackel, quickattack, bite, hyperfang]
                  )

# Pokedex: 019 | Simulator: 026
alolan_rattata = Pokemon("Alolan Rattata",
                  ["Dark", "Normal"],
                  stats={
                      "hp": 30,
                      "attack": 56,
                      "defence": 35,
                      "sp_attack": 25,
                      "sp_defence": 35,
                      "speed": 72,
                  },
                  attacks=[tackel, quickattack, bite, snarl]
                  )

# Pokedex: 020 | Simulator: 027
raticate = Pokemon("Raticate",
                  ["Normal"],
                  stats={
                      "hp": 55,
                      "attack": 81,
                      "defence": 60,
                      "sp_attack": 50,
                      "sp_defence": 70,
                      "speed": 97,
                  },
                  attacks=[hyperfang, crunch, quickattack, bodyslam, suckerpunch, bite]
                  )

# Pokedex: 020 | Simulator: 028
alolan_raticate = Pokemon("Alolan Raticate",
                  ["Dark", "Normal"],
                  stats={
                      "hp": 75,
                      "attack": 71,
                      "defence": 70,
                      "sp_attack": 40,
                      "sp_defence": 80,
                      "speed": 77,
                  },
                  attacks=[hyperfang, crunch, suckerpunch, knockoff, bodyslam, quickattack]
                  )

# Pokedex: 021 | Simulator: 029
spearow = Pokemon("Spearow",
                  ["Normal", "Fly"],
                  stats={
                      "hp": 40,
                      "attack": 60,
                      "defence": 30,
                      "sp_attack": 31,
                      "sp_defence": 31,
                      "speed": 70,
                  },
                  attacks=[peck, pluck, quickattack, wingattack]
                  )

# Pokedex: 022 | Simulator: 030
fearow = Pokemon("Fearow",
                  ["Normal", "Fly"],
                  stats={
                      "hp": 65,
                      "attack": 90,
                      "defence": 65,
                      "sp_attack": 61,
                      "sp_defence": 61,
                      "speed": 100,
                  },
                  attacks=[peck, pluck, wingattack, drillrun, bravebird, quickattack]
                  )

# Pokedex: 023 | Simulator: 031
ekans = Pokemon("Ekans",
                  ["Poison"],
                  stats={
                      "hp": 35,
                      "attack": 60,
                      "defence": 44,
                      "sp_attack": 40,
                      "sp_defence": 54,
                      "speed": 55,
                  },
                  attacks=[poisonsting, bite, poisontail, acid]
                  )

# Pokedex: 024 | Simulator: 032
arbok = Pokemon("Arbok",
                  ["Poison"],
                  stats={
                      "hp": 60,
                      "attack": 95,
                      "defence": 69,
                      "sp_attack": 65,
                      "sp_defence": 79,
                      "speed": 80,
                  },
                  attacks=[poisonfang, poisonjab, crunch, gunkshot, earthquake, suckerpunch]
                  )

# Pokedex: 025 | Simulator: 033
pikachu = Pokemon("Pikachu",
                  ["Electric"],
                  stats={
                      "hp": 35,
                      "attack": 55,
                      "defence": 40,
                      "sp_attack": 50,
                      "sp_defence": 50,
                      "speed": 90,
                  },
                  attacks=[thunderbolt, spark, quickattack, nuzzle, thunderpunch]
                  )

# Pokedex: 025 | Simulator: 034
partner_pikachu = Pokemon("Partner Pikachu",
                  ["Electric"],
                  stats={
                      "hp": 45,
                      "attack": 80,
                      "defence": 50,
                      "sp_attack": 75,
                      "sp_defence": 60,
                      "speed": 120,
                  },
                  attacks=[thunderbolt, thunderpunch, quickattack, floatyfall, spark]
                  )

# Pokedex: 026 | Simulator: 035
raichu = Pokemon("Raichu",
                  ["Electric"],
                  stats={
                      "hp": 60,
                      "attack": 90,
                      "defence": 55,
                      "sp_attack": 90,
                      "sp_defence": 80,
                      "speed": 110,
                  },
                  attacks=[thunderbolt, discharge, thunderpunch, quickattack, brickbreak, focusblast]
                  )

# Pokedex: 026 | Simulator: 036
alolan_raichu = Pokemon("Alolan Raichu",
                  ["Electric", "Psychic"],
                  stats={
                      "hp": 60,
                      "attack": 85,
                      "defence": 50,
                      "sp_attack": 95,
                      "sp_defence": 85,
                      "speed": 110,
                  },
                  attacks=[thunderbolt, psychic, psyshock, surf, discharge, quickattack]
                  )

# Pokedex: 026 | Simulator: 037
mega_raichu_x = Pokemon("Mega Raichu X",
                  ["Electric"],
                  stats={
                      "hp": 60,
                      "attack": 135,
                      "defence": 95,
                      "sp_attack": 90,
                      "sp_defence": 95,
                      "speed": 110,
                  },
                  attacks=[thunderpunch, supercellslam, brickbreak, quickattack, thunderbolt, ironhead]
                  )

# Pokedex: 026 | Simulator: 038
mega_raichu_y = Pokemon("Mega Raichu Y",
                  ["Electric"],
                  stats={
                      "hp": 60,
                      "attack": 100,
                      "defence": 55,
                      "sp_attack": 160,
                      "sp_defence": 80,
                      "speed": 130,
                  },
                  attacks=[thunderbolt, thunder, discharge, focusblast, surf, chargebeam]
                  )

# Pokedex: 027 | Simulator: 039
sandshrew = Pokemon("Sandshrew",
                  ["Ground"],
                  stats={
                      "hp": 50,
                      "attack": 75,
                      "defence": 85,
                      "sp_attack": 20,
                      "sp_defence": 30,
                      "speed": 40,
                  },
                  attacks=[scratch, bulldoze, rockthrow, rochsmash]
                  )

# Pokedex: 027 | Simulator: 040
alolan_sandshrew = Pokemon("Alolan Sandshrew",
                  ["Ice", "Steel"],
                  stats={
                      "hp": 50,
                      "attack": 75,
                      "defence": 90,
                      "sp_attack": 10,
                      "sp_defence": 35,
                      "speed": 40,
                  },
                  attacks=[scratch, metalclaw, iceshard, icefang]
                  )

# Pokedex: 028 | Simulator: 041
sandslash = Pokemon("Sandslash",
                  ["Ground"],
                  stats={
                      "hp": 75,
                      "attack": 100,
                      "defence": 110,
                      "sp_attack": 45,
                      "sp_defence": 55,
                      "speed": 65,
                  },
                  attacks=[earthquake, drillrun, slash, stoneedge, metalclaw, poisonjab]
                  )

# Pokedex: 028 | Simulator: 042
alolan_sandslash = Pokemon("Alolan Sandslash",
                  ["Ice", "Steel"],
                  stats={
                      "hp": 75,
                      "attack": 100,
                      "defence": 120,
                      "sp_attack": 25,
                      "sp_defence": 65,
                      "speed": 65,
                  },
                  attacks=[icepunch, iceshard, avalanche, ironhead, x_scissor, brickbreak]
                  )

# Pokedex: 029 | Simulator: 043
nidoran_f = Pokemon("Nidoran♀",
                  ["Poison"],
                  stats={
                      "hp": 55,
                      "attack": 47,
                      "defence": 52,
                      "sp_attack": 40,
                      "sp_defence": 40,
                      "speed": 41,
                  },
                  attacks=[poisonsting, scratch, bite, acid]
                  )

# Pokedex: 030 | Simulator: 044
nidorina = Pokemon("Nidorina",
                  ["Poison"],
                  stats={
                      "hp": 70,
                      "attack": 62,
                      "defence": 67,
                      "sp_attack": 55,
                      "sp_defence": 55,
                      "speed": 56,
                  },
                  attacks=[poisonsting, poisontail, bite, poisonfang, bodyslam]
                  )

# Pokedex: 031 | Simulator: 045
nidoqueen = Pokemon("Nidoqueen",
                  ["Poison", "Ground"],
                  stats={
                      "hp": 90,
                      "attack": 92,
                      "defence": 87,
                      "sp_attack": 75,
                      "sp_defence": 85,
                      "speed": 76,
                  },
                  attacks=[earthpower, earthquake, sludgebomb, poisonjab, icebeam, superpower]
                  )

# Pokedex: 032 | Simulator: 046
nidoran_m = Pokemon("Nidoran♂",
                  ["Poison"],
                  stats={
                      "hp": 46,
                      "attack": 57,
                      "defence": 40,
                      "sp_attack": 40,
                      "sp_defence": 40,
                      "speed": 50,
                  },
                  attacks=[poisonsting, scratch, bite, rochsmash]
                  )

# Pokedex: 033 | Simulator: 047
nidorino = Pokemon("Nidorino",
                  ["Poison"],
                  stats={
                      "hp": 61,
                      "attack": 72,
                      "defence": 57,
                      "sp_attack": 55,
                      "sp_defence": 55,
                      "speed": 65,
                  },
                  attacks=[poisonsting, poisonfang, poisontail, bite, slash]
                  )

# Pokedex: 034 | Simulator: 048
nidoking = Pokemon("Nidoking",
                  ["Poison", "Ground"],
                  stats={
                      "hp": 81,
                      "attack": 102,
                      "defence": 77,
                      "sp_attack": 85,
                      "sp_defence": 75,
                      "speed": 85,
                  },
                  attacks=[earthquake, earthpower, poisonjab, sludgebomb, megahorn, icebeam]
                  )

# Pokedex: 035 | Simulator: 049
clefairy = Pokemon("Clefairy",
                  ["Fairy"],
                  stats={
                      "hp": 70,
                      "attack": 45,
                      "defence": 48,
                      "sp_attack": 60,
                      "sp_defence": 65,
                      "speed": 35,
                  },
                  attacks=[disarmingvoice, fairywind, magicalleaf, bodyslam, dazzlinggleam]
                  )

# Pokedex: 036 | Simulator: 050
clefable = Pokemon("Clefable",
                  ["Fairy"],
                  stats={
                      "hp": 95,
                      "attack": 70,
                      "defence": 73,
                      "sp_attack": 95,
                      "sp_defence": 90,
                      "speed": 60,
                  },
                  attacks=[moonblast, dazzlinggleam, psychic, flamethrower, icebeam, hypervoice]
                  )

# Pokedex: 036 | Simulator: 051
mega_clefable = Pokemon("Mega Clefable",
                  ["Fairy", "Fly"],
                  stats={
                      "hp": 95,
                      "attack": 80,
                      "defence": 93,
                      "sp_attack": 135,
                      "sp_defence": 110,
                      "speed": 70,
                  },
                  attacks=[moonblast, dazzlinggleam, airslash, hurricane, psychic, flamethrower]
                  )

# Pokedex: 037 | Simulator: 052
vulpix = Pokemon("Vulpix",
                  ["Fire"],
                  stats={
                      "hp": 38,
                      "attack": 41,
                      "defence": 40,
                      "sp_attack": 50,
                      "sp_defence": 65,
                      "speed": 65,
                  },
                  attacks=[ember, firespin, quickattack, flamecharge]
                  )

# Pokedex: 037 | Simulator: 053
alolan_vulpix = Pokemon("Alolan Vulpix",
                  ["Ice"],
                  stats={
                      "hp": 38,
                      "attack": 41,
                      "defence": 40,
                      "sp_attack": 50,
                      "sp_defence": 65,
                      "speed": 65,
                  },
                  attacks=[iceshard, icywind, aurorabeam, quickattack]
                  )

# Pokedex: 038 | Simulator: 054
ninetales = Pokemon("Ninetales",
                  ["Fire"],
                  stats={
                      "hp": 73,
                      "attack": 76,
                      "defence": 75,
                      "sp_attack": 81,
                      "sp_defence": 100,
                      "speed": 100,
                  },
                  attacks=[flamethrower, fireblast, heatwave, extrassensory, darkpulse, quickattack]
                  )

# Pokedex: 038 | Simulator: 055
alolan_ninetales = Pokemon("Alolan Ninetales",
                  ["Ice", "Fairy"],
                  stats={
                      "hp": 73,
                      "attack": 67,
                      "defence": 75,
                      "sp_attack": 81,
                      "sp_defence": 100,
                      "speed": 109,
                  },
                  attacks=[icebeam, blizzard, moonblast, dazzlinggleam, freeze_dry, iceshard]
                  )

# Pokedex: 039 | Simulator: 056
jigglypuff = Pokemon("Jigglypuff",
                  ["Normal", "Fairy"],
                  stats={
                      "hp": 115,
                      "attack": 45,
                      "defence": 20,
                      "sp_attack": 45,
                      "sp_defence": 25,
                      "speed": 20,
                  },
                  attacks=[tackel, disarmingvoice, fairywind, bodyslam, hypervoice]
                  )

# Pokedex: 040 | Simulator: 057
wigglytuff = Pokemon("Wigglytuff",
                  ["Normal", "Fairy"],
                  stats={
                      "hp": 140,
                      "attack": 70,
                      "defence": 45,
                      "sp_attack": 85,
                      "sp_defence": 50,
                      "speed": 45,
                  },
                  attacks=[hypervoice, moonblast, dazzlinggleam, psychic, flamethrower, icebeam]
                  )

# Pokedex: 041 | Simulator: 058
zubat = Pokemon("Zubat",
                  ["Poison", "Fly"],
                  stats={
                      "hp": 40,
                      "attack": 45,
                      "defence": 35,
                      "sp_attack": 30,
                      "sp_defence": 40,
                      "speed": 55,
                  },
                  attacks=[bite, wingattack, poisonsting, aircutter]
                  )

# Pokedex: 042 | Simulator: 059
golbat = Pokemon("Golbat",
                  ["Poison", "Fly"],
                  stats={
                      "hp": 75,
                      "attack": 80,
                      "defence": 70,
                      "sp_attack": 65,
                      "sp_defence": 75,
                      "speed": 90,
                  },
                  attacks=[airslash, poisonfang, wingattack, bite, acrobatics]
                  )

# Pokedex: 043 | Simulator: 060
oddish = Pokemon("Oddish",
                  ["Grass", "Poison"],
                  stats={
                      "hp": 45,
                      "attack": 50,
                      "defence": 55,
                      "sp_attack": 75,
                      "sp_defence": 65,
                      "speed": 30,
                  },
                  attacks=[acid, megadrain, magicalleaf, razorleaf]
                  )

# Pokedex: 044 | Simulator: 061
gloom = Pokemon("Gloom",
                  ["Grass", "Poison"],
                  stats={
                      "hp": 60,
                      "attack": 65,
                      "defence": 70,
                      "sp_attack": 85,
                      "sp_defence": 75,
                      "speed": 40,
                  },
                  attacks=[acid, megadrain, magicalleaf, sludge, razorleaf]
                  )

# Pokedex: 045 | Simulator: 062
vileplume = Pokemon("Vileplume",
                  ["Grass", "Poison"],
                  stats={
                      "hp": 75,
                      "attack": 80,
                      "defence": 85,
                      "sp_attack": 110,
                      "sp_defence": 90,
                      "speed": 50,
                  },
                  attacks=[gigadrain, sludgebomb, sludgewave, energyball, moonblast, magicalleaf]
                  )

# Pokedex: 046 | Simulator: 063
paras = Pokemon("Paras",
                  ["Bug", "Grass"],
                  stats={
                      "hp": 35,
                      "attack": 70,
                      "defence": 55,
                      "sp_attack": 45,
                      "sp_defence": 55,
                      "speed": 25,
                  },
                  attacks=[scratch, bugbite, furrycutter, megadrain]
                  )

# Pokedex: 047 | Simulator: 064
parasect = Pokemon("Parasect",
                  ["Bug", "Grass"],
                  stats={
                      "hp": 60,
                      "attack": 95,
                      "defence": 80,
                      "sp_attack": 60,
                      "sp_defence": 80,
                      "speed": 30,
                  },
                  attacks=[x_scissor, seedbomb, slash, bugbite, megadrain, brickbreak]
                  )

# Pokedex: 048 | Simulator: 065
venonat = Pokemon("Venonat",
                  ["Bug", "Poison"],
                  stats={
                      "hp": 60,
                      "attack": 55,
                      "defence": 50,
                      "sp_attack": 40,
                      "sp_defence": 55,
                      "speed": 45,
                  },
                  attacks=[tackel, poisonsting, psybeam, strugglebug]
                  )

# Pokedex: 049 | Simulator: 066
venomoth = Pokemon("Venomoth",
                  ["Bug", "Poison"],
                  stats={
                      "hp": 70,
                      "attack": 65,
                      "defence": 60,
                      "sp_attack": 90,
                      "sp_defence": 75,
                      "speed": 90,
                  },
                  attacks=[bugbuzz, sludgebomb, psychic, psybeam, signalbeam, silverwind]
                  )

# Pokedex: 050 | Simulator: 067
diglett = Pokemon("Diglett",
                  ["Ground"],
                  stats={
                      "hp": 10,
                      "attack": 55,
                      "defence": 25,
                      "sp_attack": 35,
                      "sp_defence": 45,
                      "speed": 95,
                  },
                  attacks=[scratch, mudshot, bulldoze, ancientpower]
                  )

# Pokedex: 050 | Simulator: 068
alolan_diglett = Pokemon("Alolan Diglett",
                  ["Ground", "Steel"],
                  stats={
                      "hp": 10,
                      "attack": 55,
                      "defence": 30,
                      "sp_attack": 35,
                      "sp_defence": 45,
                      "speed": 90,
                  },
                  attacks=[scratch, mudshot, metalclaw, bulldoze]
                  )

# Pokedex: 051 | Simulator: 069
dugtrio = Pokemon("Dugtrio",
                  ["Ground"],
                  stats={
                      "hp": 35,
                      "attack": 100,
                      "defence": 50,
                      "sp_attack": 50,
                      "sp_defence": 70,
                      "speed": 120,
                  },
                  attacks=[earthquake, drillrun, rockslide, slash, stompingtantrum, stoneedge]
                  )

# Pokedex: 051 | Simulator: 070
alolan_dugtrio = Pokemon("Alolan Dugtrio",
                  ["Ground", "Steel"],
                  stats={
                      "hp": 35,
                      "attack": 100,
                      "defence": 60,
                      "sp_attack": 50,
                      "sp_defence": 70,
                      "speed": 110,
                  },
                  attacks=[earthquake, ironhead, metalclaw, rockslide, slash, highhorsepower]
                  )

pokedex = [bulbasaur, ivysaur,venusaur, mega_venusaur,charmander,charmeleon,charizard,mega_charizard_x, mega_charizard_y,squirtle,wartortle,blastoise,mega_blastoise, caterpie, metapod, butterfree, weedle, kakuna, beedrill, mega_beedrill,pidgey, pidgeotto, pidgeot, mega_pidgeot, rattata,alolan_rattata, raticate, alolan_raticate, spearow, fearow,ekans, arbok, pikachu,partner_pikachu, raichu,alolan_raichu, mega_raichu_x, mega_raichu_y, sandshrew, alolan_sandshrew,sandslash, alolan_sandslash, nidoran_f, nidorina, nidoqueen,nidoran_m, nidorino, nidoking, clefairy, clefable,mega_clefable, vulpix, alolan_vulpix, ninetales, alolan_ninetales,jigglypuff, wigglytuff, zubat, golbat, oddish,gloom, vileplume, paras, parasect, venonat,venomoth, diglett, alolan_diglett, dugtrio, alolan_dugtrio]

legendaries = []

special_forms = [mega_blastoise,mega_charizard_y,mega_charizard_x, mega_venusaur,mega_beedrill, mega_pidgeot,mega_raichu_x, mega_raichu_y,mega_clefable]


your_pokedex = [] #Imagine you want to simulate only Swampert vs Pikachu, u dont need to simulate all battles, u Write the pokemons name and them they will be add in this list and a loop will put them fighting, or just the legendaries or special forms

while True:
    Estatistic_victories = []
    your_pokedex = []
    print("=======================")
    print("Super Pokemon Simulator")
    print("=======================")
    print("Select -1 to simulate all pokemon incluiding special forms")
    print("Select -2 to simulate all pokemons except special forms")
    print("Select -3 to simulate all pokemons except legendaries")
    print("Select -4 to simulate all pokemons except legendaries and special forms")
    print("Select -5 to simulate just legendaries")
    print("Select -6 to simulate just special forms")
    print("Select -7 to simulate only legendaries and special forms")
    print("Select -8 to simulate to select the pokemons type you want to simulate (If the pokemon has more than 1 type, it will be included in the simulation, the type just need to be one of the types of the pokemon)")
    print("========================")
    print("Select -9 to leave the simulator")
    print("========================")
    select = int(input(f"How many pokemons u want to select to simulate {len(pokedex)}): "))
    if select<=-10:
        while True:
            select = int(input("Pls chose something valid: "))
            if select>-10:
                break
    #All pokemon      
    if select == -1:

        for pokemon in pokedex:
            pokemon1=pokemon
            pokemon1_victories_total = 0
            for pokemon in pokedex:
                pokemon2=pokemon
                if pokemon1 != pokemon2:
                    pokemon1_victories_total+=batalha(pokemon1,pokemon2)
                else:
                    pass
            Estatistic_victories.append(pokemon1_victories_total)
        print("The victories of each pokemon are: ")
        for i in range(len(Estatistic_victories)):
            print(f"{pokedex[i].name}: {Estatistic_victories[i]} victories")
    #No special form
    elif select == -2:

        your_pokedex = pokedex[:]
        for pokemon in special_forms:
            if pokemon in your_pokedex:
                your_pokedex.remove(pokemon)
        for pokemon in your_pokedex:
            pokemon1=pokemon
            pokemon1_victories_total = 0
            for pokemon in your_pokedex:
                pokemon2=pokemon
                if pokemon1 != pokemon2:
                    pokemon1_victories_total+=batalha(pokemon1,pokemon2)
                else:
                    pass
            Estatistic_victories.append(pokemon1_victories_total)
        print("The victories of each pokemon are: ")
        for i in range(len(Estatistic_victories)):
            print(f"{your_pokedex[i].name}: {Estatistic_victories[i]} victories")
    #No legendarie
    elif select == -3:
        your_pokedex = pokedex[:]
        for pokemon in legendaries:
            if pokemon in your_pokedex:
                your_pokedex.remove(pokemon)
        for pokemon in your_pokedex:
            pokemon1=pokemon
            pokemon1_victories_total = 0
            for pokemon in your_pokedex:
                pokemon2=pokemon
                if pokemon1 != pokemon2:
                    pokemon1_victories_total+=batalha(pokemon1,pokemon2)
                else:
                    pass
            Estatistic_victories.append(pokemon1_victories_total)
        print("The victories of each pokemon are: ")
        for i in range(len(Estatistic_victories)):
            print(f"{your_pokedex[i].name}: {Estatistic_victories[i]} victories")
    #No legendarie and special form
    elif select == -4:
        your_pokedex = pokedex[:]
        for pokemon in special_forms:
            if pokemon in your_pokedex:
                your_pokedex.remove(pokemon)
        for pokemon in legendaries:
            if pokemon in your_pokedex:
                your_pokedex.remove(pokemon)
        for pokemon in your_pokedex:
            pokemon1=pokemon
            pokemon1_victories_total = 0
            for pokemon in your_pokedex:
                pokemon2=pokemon
                if pokemon1 != pokemon2:
                    pokemon1_victories_total+=batalha(pokemon1,pokemon2)
                else:
                    pass
            Estatistic_victories.append(pokemon1_victories_total)
        print("The victories of each pokemon are: ")
        for i in range(len(Estatistic_victories)):
            print(f"{your_pokedex[i].name}: {Estatistic_victories[i]} victories")
    #Just Legendaries
    elif select == -5:
        your_pokedex = legendaries[:]
        for pokemon in your_pokedex:
            pokemon1=pokemon
            pokemon1_victories_total = 0
            for pokemon in your_pokedex:
                pokemon2=pokemon
                if pokemon1 != pokemon2:
                    pokemon1_victories_total+=batalha(pokemon1,pokemon2)
                else:
                    pass
            Estatistic_victories.append(pokemon1_victories_total)
        print("The victories of each pokemon are: ")
        for i in range(len(Estatistic_victories)):
            print(f"{your_pokedex[i].name}: {Estatistic_victories[i]} victories")
    #Just Special Forms
    elif select == -6:
        your_pokedex = special_forms[:]
        for pokemon in your_pokedex:
            pokemon1=pokemon
            pokemon1_victories_total = 0
            for pokemon in your_pokedex:
                pokemon2=pokemon
                if pokemon1 != pokemon2:
                    pokemon1_victories_total+=batalha(pokemon1,pokemon2)
                else:
                    pass
            Estatistic_victories.append(pokemon1_victories_total)
        print("The victories of each pokemon are: ")
        for i in range(len(Estatistic_victories)):
            print(f"{your_pokedex[i].name}: {Estatistic_victories[i]} victories")
    #Only legendaries and special forms
    elif select == -7:
        your_pokedex = special_forms[:] + legendaries[:]
        for pokemon in your_pokedex:
            pokemon1=pokemon
            pokemon1_victories_total = 0
            for pokemon in your_pokedex:
                pokemon2=pokemon
                if pokemon1 != pokemon2:
                    pokemon1_victories_total+=batalha(pokemon1,pokemon2)
                else:
                    pass
            Estatistic_victories.append(pokemon1_victories_total)
        print("The victories of each pokemon are: ")
        for i in range(len(Estatistic_victories)):
            print(f"{your_pokedex[i].name}: {Estatistic_victories[i]} victories")
    #You select the type including all pokemons
    elif select == -8:
        types = list(pokemon_types.keys())

        select_type = input("Select the type you want to simulate: ").strip().title()

        while True:
            if select_type not in types:
                print("Having problems? Try typing exactly like:")
                print(types)
                select_type = input("Select something valid: ").strip().title()
            else:
                break

        your_pokedex = []

        for pokemon in pokedex:
            if select_type in pokemon.types:
                your_pokedex.append(pokemon)
    elif select == -9:
        print("Leaving Simulator...")
        break


    
    else:
        for i in range(select):
            pokemon_selected = input("Select a pokemon to add in the battle (name like in the pokedex ex:bulbasaur): ")
            for pokemon in pokedex:
                if pokemon.name.lower() == pokemon_selected.lower():
                    your_pokedex.append(pokemon)
                    print(f"{pokemon} added to the battle")
            
        for pokemon in your_pokedex:
            pokemon1 = pokemon
            for pokemon in your_pokedex:
                pokemon2 = pokemon
                if pokemon1 != pokemon2:
                    pokemon1_victories_total += batalha(pokemon1, pokemon2)
                else:
                    pass
        Estatistic_victories.append(pokemon1_victories_total)



