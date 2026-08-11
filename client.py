import tkinter, socket
from tkinter import messagebox

client = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
port = 4488
ip = socket.gethostbyname(socket.gethostname())
addr = (ip, port)
client.connect(addr)

character_window = tkinter.Tk()
character_window.title("Character")
character_window.geometry("800x400")
character_window['bg'] = "#595959"

headline_lbl = tkinter.Label(text="    Welcome! please submit your settings    ", bg="#1a1a1a", fg="white",
                             borderwidth=8, relief="solid")
headline_lbl.place(x=290, y=40)

username_lbl = tkinter.Label(text="username:", bg="#595959", fg="black")
username_lbl.place(x=310, y=90)

username_ent = tkinter.Entry()
username_ent.place(x=385, y=90)


game_rounds = 1
win = 0
lose = 0


def round_winner(hp_at_the_moment, enemy_hp_at_the_moment, game_rounds, win, lose):
    if hp_at_the_moment == 0:
        lose += 1
        game_rounds += 1
        bar_update_at_end_of_round(game_rounds, win, lose)
        msg_box(game_rounds, win, lose)
    elif enemy_hp_at_the_moment == 0:
        win += 1
        game_rounds += 1
        bar_update_at_end_of_round(game_rounds, win, lose)
        msg_box(game_rounds, win, lose)
    return game_rounds, win, lose

def msg_box(game_rounds, win, lose):
    global options_window
    if (game_rounds == 3 and (lose == 2 or win == 2)) or game_rounds == 4:
        options_window.destroy()
        tkinter.messagebox.showinfo("Game Master", f"round {game_rounds - 1}:\ngame set\n win:{win}   lose:{lose}\n")
        client.close()
    else:
        tkinter.messagebox.showinfo("Game Master", f"round {game_rounds - 1}:\nthis round is over\n win:{win}   lose:{lose}\n")

def hp_mp_moment():
    msg = client.recv(1024).decode("utf-8")
    hp_mp_info = msg.split(",")
    hp_at_the_moment = int(hp_mp_info[0]) // 100
    enemy_hp_at_the_moment = int(hp_mp_info[1]) // 100
    mp_at_the_moment = int(hp_mp_info[2]) // 100
    enemy_mp_at_the_moment = int(hp_mp_info[3]) // 100
    return hp_at_the_moment, enemy_hp_at_the_moment, mp_at_the_moment, enemy_mp_at_the_moment


def action(msg):
    client.send(msg.encode("utf-8"))


def bar_update_in_turn(hp_bar_at_the_moment, enemy_hp_bar_at_the_moment, mp_bar_at_the_moment, enemy_mp_bar_at_the_moment, msg):
    global game_rounds, win, lose
    action(msg)
    value1, value2, value3, value4 = hp_mp_moment()
    hp_bar_at_the_moment.config(width=value1)
    enemy_hp_bar_at_the_moment.config(width=value2)
    mp_bar_at_the_moment.config(width=value3)
    enemy_mp_bar_at_the_moment.config(width=value4)
    game_rounds, win, lose = round_winner(value1, value2, game_rounds, win, lose)


def bar_update_at_end_of_round(game_rounds, win, lose):
    global round_lbl, hp_bar_at_the_moment, enemy_hp_bar_at_the_moment, mp_bar_at_the_moment, enemy_mp_bar_at_the_moment
    value1, value2, value3, value4 = hp_full_bar, enemy_hp_full_bar, mp_full_bar, enemy_mp_full_bar
    hp_bar_at_the_moment.config(width=value1)
    enemy_hp_bar_at_the_moment.config(width=value2)
    mp_bar_at_the_moment.config(width=value3)
    enemy_mp_bar_at_the_moment.config(width=value4)
    round_lbl.config(text=f"round {game_rounds}\n win:{win}    lose:{lose}")

def chose(id, window):
    username = username_ent.get()
    msg = f"id number:{id},{username}"
    client.send(msg.encode("utf-8"))
    window.destroy()



character1_lbl = tkinter.Label(
    text="character 1:\nhp=1500\nmp=1000\nmp limit=1000\ncrit pyshical=50\ncrit magical=30\nmp recovery=100\npyshical atk=100\nmagical atk=200\nDEF=100\ncrit def=40",
    bg="#806000", fg="#ffdf80", borderwidth=10, relief="groove")
character1_lbl.place(x=50, y=150)

tkinter.Button(text="choose", command=lambda: chose("1", character_window), bg="#ffdf80", fg="#806000", borderwidth=6,
               relief="raised").place(x=85, y=350)

character2_lbl = tkinter.Label(
    text="character 2:\nhp=2000\nmp=700\nmp limit=700\ncrit pyshical=70\ncrit magical=10\nmp recovery=50\npyshical atk=150\nmagical atk=150\nDEF=150\ncrit def=60",
    bg="#800033", fg="#ffb3d9", borderwidth=10, relief="groove")
character2_lbl.place(x=250, y=150)

tkinter.Button(text="choose", command=lambda: chose("2", character_window), bg="#ffb3d9", fg="#800033", borderwidth=6,
               relief="raised").place(x=285, y=350)

character3_lbl = tkinter.Label(
    text="character 3:\nhp=1000\nmp=1500\nmp limit=1500\ncrit pyshical=30\ncrit magical=50\nmp recovery=150\npyshical atk=50\nmagical atk=400\nDEF=300\ncrit def=30",
    bg="#145252", fg="#6fdcdc", borderwidth=10, relief="groove")
character3_lbl.place(x=450, y=150)

tkinter.Button(text="choose", command=lambda: chose("3", character_window), bg="#6fdcdc", fg="#145252", borderwidth=6,
               relief="raised").place(x=485, y=350)

character4_lbl = tkinter.Label(
    text="character 4:\nhp=1500\nmp=800\nmp limit=800\ncrit pyshical=60\ncrit magical=20\nmp recovery=100\npyshical atk=150\nmagical atk=100\nDEF=200\ncrit def=50",
    bg="#004d26", fg="#80ffbf", borderwidth=10, relief="groove")
character4_lbl.place(x=650, y=150)

tkinter.Button(text="choose", command=lambda: chose("4", character_window), bg="#80ffbf", fg="#004d26", borderwidth=6,
               relief="raised").place(x=685, y=350)

character_window.mainloop()



msg = client.recv(1024).decode("utf-8")
first_info = msg.split(",")
hp_full_bar = int(first_info[0]) // 100
enemy_hp_full_bar = int(first_info[1]) // 100
mp_full_bar = int(first_info[2]) // 100
enemy_mp_full_bar = int(first_info[3]) // 100
cast = int(first_info[4])
username = first_info[5]
enemy_username = first_info[6]

hp_at_the_moment = hp_full_bar
enemy_hp_at_the_moment = enemy_hp_full_bar
mp_at_the_moment = mp_full_bar
enemy_mp_at_the_moment = enemy_mp_full_bar


options_window = tkinter.Tk()
options_window.title(f"{username}'s window")
options_window.geometry("300x390")



round_lbl = tkinter.Label(text=f"round {game_rounds}\n win:{win}    lose:{lose}", fg="black", bg="#806000")
round_lbl.place(x=115, y=140)
greeting_lbl = tkinter.Label(text="choose your action for this round:", bg="gray")
greeting_lbl.place(x=65, y=180)

hp_lbl = tkinter.Label(text="HP:", fg="black")
hp_lbl.place(x=10, y=20)
hp_full_bar_lbl = tkinter.Label(width=hp_full_bar, height=1, bg="red", borderwidth=3, relief="solid")
hp_full_bar_lbl.place(x=90, y=20)
hp_bar_at_the_moment = tkinter.Label(width=hp_at_the_moment, height=1, bg="black")
hp_bar_at_the_moment.place(x=90, y=20)

mp_lbl = tkinter.Label(text="MP:", fg="black")
mp_lbl.place(x=10, y=50)
mp_full_bar_lbl = tkinter.Label(width=mp_full_bar, height=1, bg="yellow", borderwidth=3, relief="solid")
mp_full_bar_lbl.place(x=90, y=50)
mp_bar_at_the_moment = tkinter.Label(width=mp_at_the_moment, height=1, bg="black")
mp_bar_at_the_moment.place(x=90, y=50)

enemy_hp_lbl = tkinter.Label(text="Enemy's HP:", fg="black")
enemy_hp_lbl.place(x=10, y=80)
enemy_hp_full_bar_lbl = tkinter.Label(width=enemy_hp_full_bar, height=1, bg="red", borderwidth=3, relief="solid")
enemy_hp_full_bar_lbl.place(x=90, y=80)
enemy_hp_bar_at_the_moment = tkinter.Label(width=enemy_hp_at_the_moment, height=1, bg="black")
enemy_hp_bar_at_the_moment.place(x=90, y=80)

enemy_mp_lbl = tkinter.Label(text="Enemy's MP:", fg="black")
enemy_mp_lbl.place(x=10, y=110)
enemy_mp_full_bar_lbl = tkinter.Label(width=enemy_mp_full_bar, height=1, bg="yellow", borderwidth=3, relief="solid")
enemy_mp_full_bar_lbl.place(x=90, y=110)
enemy_mp_bar_at_the_moment = tkinter.Label(width=enemy_mp_at_the_moment, height=1, bg="black")
enemy_mp_bar_at_the_moment.place(x=90, y=110)

tkinter.Button(text="ATK",
               command=lambda: bar_update_in_turn(hp_bar_at_the_moment, enemy_hp_bar_at_the_moment, mp_bar_at_the_moment,
                                          enemy_mp_bar_at_the_moment, "ATK"), bg="black", fg="#806000", borderwidth=6,
               relief="raised").place(x=130, y=230)
tkinter.Button(text="MATK",
               command=lambda: bar_update_in_turn(hp_bar_at_the_moment, enemy_hp_bar_at_the_moment, mp_bar_at_the_moment,
                                          enemy_mp_bar_at_the_moment, "MATK"), bg="black", fg="#806000", borderwidth=6,
               relief="raised").place(x=125, y=280)
tkinter.Label(text=f"Cast={cast}", fg="#806000").place(x=185, y=285)

tkinter.Button(text="DEF",
               command=lambda: bar_update_in_turn(hp_bar_at_the_moment, enemy_hp_bar_at_the_moment, mp_bar_at_the_moment,
                                          enemy_mp_bar_at_the_moment, "DEF"), bg="black", fg="#806000", borderwidth=6,
               relief="raised").place(x=130, y=330)

tkinter.Label(text=f"{username}\n      VS      \n{enemy_username}", fg="black", bg="#806000").place(x=30, y=275)

options_window.mainloop()
