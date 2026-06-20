rock = '''
    _______
---'   ____)
      (_____)
      (_____)
      (____)
---.__(___)
'''

paper = '''
    _______
---'   ____)____
          ______)
          _______)
         _______)
---.__________)
'''

scissors = '''
    _______
---'   ____)____
          ______)
       __________)
      (____)
---.__(___)
'''

cheat = '''
⠀⠀⠀⠀⠀⠀⠀⠀⢀⣤⣶⣶⣤⡀⠀⠀
⠀⠀⠀⠀⠀⠀⠀⠀⣾⣿⣿⣿⣿⣿⡄⠀
⠀⠀⠀⠀⠀⠀⠀⠀⠹⣿⣿⣿⣿⡿⠁⠀
⠀⠀⠀⠀⠀⠀⠀⠀⠀⠈⠉⠉⠉⠀⠀⠀
⠀⠀⠀⠀⠀⠀⠀⣰⣿⣿⣿⣦⠀⠀⠀⠀
⠀⠀⠀⠀⠀⠀⣰⣿⣿⣿⣿⣿⠀⠀⠀⠀
⠀⠀⠀⠀⠀⢰⣿⣿⣿⣿⣿⣿⡀⠀⠀⠀
⠀⠀⠀⠀⢠⣿⣿⣿⣿⡿⣿⣿⣧⣀⠀⠀
⠀⠀⠀⠀⢺⣿⣿⣿⣿⣧⣬⣻⢿⣿⣿⡦
⠀⠀⠀⠀⠀⠙⠻⠿⢿⣿⣿⣿⣿⡏⠛⠁
⠀⠀⠀⣀⠀⠀⠀⠀⠀⠀⣽⣿⡿⠁⠀⠀
⠀⢀⡠⣿⣷⣤⡀⠀⠀⢸⣿⣿⠃⠀⠀⠀
⠰⠿⠿⠿⠿⠿⠇⠀⠠⠿⠿⠏⠀⠀⠀⠀
'''

import random
moveset = ["石头", "剪刀" , "布"]
roll = int(random.randint(0,2))
move_CPU = moveset[roll]

# Interface
print("\n【AI】\n看来你是想和我比划比划了……\n出招吧。\n")
move_player = input("（石头，剪刀，还是布？）\n")

# Battle display - user's end
print("\n【你】\n石头……剪刀……布！")
if move_player == "石头":
    print(rock)
elif move_player == "剪刀":
    print(scissors)
elif move_player == "布":
    print(paper)
else:
    print(cheat)
    print("(你试图略施小计，却不慎丢人现眼。)")

# Battle display - CPU
if move_player in moveset:
    print("\n【AI】\n石头……剪刀……布！")
    if move_CPU == "石头":
        print(rock)
    elif move_CPU == "剪刀":
        print(scissors)
    elif move_CPU == "布":
        print(paper)
else:
    print("\n【AI】\n轻松绷住。")

# Result
if move_player == move_CPU:
    print("\n【AI】\n中规中矩。")
elif move_player == moveset[roll - 1]:
    print("\n【AI】\n算你牛逼。")
elif move_player == moveset[roll + 1]:
    print("\n【AI】\n废物一个。")