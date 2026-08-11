import random, socket, select

ip = socket.gethostbyname(socket.gethostname())
port = 4488
server = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
addr = (ip, port)
server.bind(addr)
server.listen()
connection1, client_address1 = server.accept()
print("client1 is connected")
connection2, client_address2 = server.accept()
print("client2 is connected")
player_one_wins_count = 0
player_two_wins_count = 0
game_rounds = 1
file = open("game.txt", "w")


class Character:

    def __init__(self, username, hp, mp, mp_limit, crit_physical, crit_magical, mp_recovery, physical_atk,
                 magical_atk,
                 mp_cast, DEF, crit_def):

        global file
        self.username = username
        self.hp = hp
        self.total_hp = hp
        self.mp = mp
        self.mp_limit = mp_limit
        self.crit_physical = crit_physical
        self.crit_magical = crit_magical
        self.mp_recovery = mp_recovery
        self.physical_atk = physical_atk
        self.magical_atk = magical_atk
        self.crit_def = crit_def
        self.mp_cast = mp_cast
        self.DEF = DEF
        self.success_of_atk = False
        self.success_of_matk = False
        self.success_of_def = False

    def first_massage(self, other):
        msg = ""
        msg = f"{self.total_hp}, {other.total_hp}, {self.mp_limit}, {other.mp_limit} ,{self.mp_cast},{self.username},{other.username}"
        return msg

    def __repr__(self):
        return f" user: {self.username}\n hp:{self.hp}\n mp={self.mp}\n mp limit: {self.mp_limit}\n crit physical: {self.crit_physical}\n crit magical: {self.crit_magical}\n crit_defence:{self.crit_def}\n mp recovery:{self.mp_recovery}\n physical atk: {self.physical_atk}\n magical atk: {self.magical_atk}\n mp cast:{self.mp_cast}\n DEF:{self.DEF}\n crit def:{self.crit_def}"

    @staticmethod
    def crit_maker():
        return random.randint(0, 100)

    def physical_atk_activision(self):
        crit_dmg = self.crit_maker()
        if crit_dmg <= self.crit_physical:
            return True

    def magical_atk_activision(self):
        crit_dmg = self.crit_maker()
        if crit_dmg <= self.crit_magical and self.mp >= self.mp_cast:
            self.mp -= self.mp_cast
            return True

    def def_activision(self):
        crit_def = self.crit_maker()
        if crit_def <= self.crit_def:
            return True

    def physical_atk_reader(self, other):
        if self.success_of_atk == True and other.success_of_def == False:
            file.write(
                f" physical attack was occurred by {self.username} and it was completely successful and {other.username} lost {self.physical_atk} hp\n")
        elif self.success_of_atk == True and other.success_of_def == True:
            file.write(
                f" physical attack from {self.username} was occurred and it was defended by {other.username} and {other.username} lost {other.DEF - self.physical_atk} hp\n")
        else:
            file.write(f" physical attack couldn't be  occurred by {self.username}\n")

    def physical_atk_choice(self, other):
        self.physical_atk_reader(other)
        if self.success_of_atk == True and other.success_of_def == False and other.hp > self.physical_atk:
            other.hp -= self.physical_atk
        elif self.success_of_atk == True and other.success_of_def == True and self.physical_atk > other.DEF and other.hp > (self.physical_atk - other.DEF):
            other.hp -= (self.physical_atk - other.DEF)
        elif self.success_of_atk == True and ((other.success_of_def == False and other.hp <= self.physical_atk) or (other.success_of_def == True and self.physical_atk > other.DEF and other.hp <= (self.physical_atk - other.DEF))):
            other.hp = 0

    def mp_recovery_system(self):
        if self.mp + self.mp_recovery <= self.mp_limit:
            self.mp += self.mp_recovery
            file.write(f" {self.username} due to player effective mp gain {self.mp_recovery} mp\n")
        else:
            self.mp = self.mp_limit
            file.write(f" {self.username} mp is full \n")

    def magical_atk_reader(self, other):
        if self.success_of_matk == True and other.success_of_def == False and other.hp > self.magical_atk:
            file.write(f" magical attack was occurred by {self.username} and it was completely successful.and {other.username} lost {self.magical_atk} hp\n")
        elif self.success_of_matk == True and other.success_of_def == True and self.magical_atk > other.DEF and other.hp > (self.magical_atk - other.DEF):
            file.write(f" magical attack was occurred by {self.username} and {other.username} lost {self.magical_atk - other.DEF} hp\n")
        elif self.success_of_matk == True and other.success_of_def == True and self.magical_atk > other.DEF and other.hp <= (self.magical_atk - other.DEF):
            file.write(f" magical attack was occurred by {self.username} and {other.username} lost all hp\n")
        else:
            file.write(f" magical attack couldn't be  occurred by {self.username}\n")

    def magical_atk_choice(self, other):
        self.magical_atk_reader(other)
        if self.success_of_matk == True and other.success_of_def == False and other.hp > self.magical_atk:
            other.hp -= self.magical_atk
            self.mp_recovery_system()
        elif self.success_of_matk == True and other.success_of_def == True and self.magical_atk > other.DEF and other.hp > (self.magical_atk - other.DEF):
            other.hp -= (self.magical_atk - other.DEF)
            self.mp_recovery_system()
        elif self.success_of_matk == True and ((other.success_of_def == True and self.magical_atk > other.DEF and other.hp <= (self.magical_atk - other.DEF)) or (other.success_of_def == False and other.hp <= self.magical_atk)):
            other.hp = 0
            self.mp_recovery_system()

    def round_winner(self, other):
        global player_one_wins_count, player_two_wins_count, game_rounds
        if self.hp <= 0:
            player_two_wins_count += 1
            self.hp = self.total_hp
            self.mp = self.mp_limit
            other.hp = other.total_hp
            other.mp = other.mp_limit
            file.write(f" round {game_rounds} is over;Score: {self.username} :{player_one_wins_count}  {other.username}: {player_two_wins_count}\n")
            game_rounds += 1
        elif other.hp <= 0:
            player_one_wins_count += 1
            self.hp = self.total_hp
            self.mp = self.mp_limit
            other.hp = other.total_hp
            other.mp = other.mp_limit
            file.write(f" round {game_rounds} is over ;Score: {self.username} :{player_one_wins_count}  {other.username}: {player_two_wins_count}\n")
            game_rounds += 1
        return game_rounds, player_one_wins_count, player_two_wins_count

    def hp_mp_bar(self, other):
        msg = ""
        msg = f"{self.hp},{other.hp},{self.mp},{other.mp}"
        return msg


def chose(id, username):
    character = None
    if id == "1":
        character = Character(username, 1500, 1000, 1000, 50, 30, 100, 100, 200, 200, 100, 40)
    elif id == "2":
        character = Character(username, 2000, 700, 700, 70, 10, 50, 150, 150, 100, 150, 60)
    elif id == "3":
        character = Character(username, 1000, 1500, 1500, 30, 50, 150, 50, 400, 300, 300, 30)
    elif id == "4":
        character = Character(username, 1500, 800, 800, 60, 20, 100, 150, 100, 100, 200, 50)
    return character


characters = []
connected = []
connection_to_characters = {}
ready_clients = []
connections = [connection1, connection2]

while len(connected) < len(connections):
    ready_connections, _, _ = select.select(connections, [], [])
    for connection in ready_connections:
        if connection not in connected:
            connected.append(connection)
while len(ready_clients) < len(connections):
    ready_connections, _, _ = select.select(connections, [], [])
    for connection in ready_connections:
        data = connection.recv(1024).decode("utf-8")
        if connection not in ready_clients:
            if data.startswith("id number:"):
                idnumber, username = data.split(":")[1].split(",")
                player_info = {idnumber: username}
                player_selected_character = chose(idnumber, username)
                characters.append(player_selected_character)
                connection_to_characters[connection] = player_selected_character
            ready_clients.append(connection)

connection1.send(connection_to_characters[connection1].first_massage(connection_to_characters[connection2]).encode("utf-8"))
connection2.send(connection_to_characters[connection2].first_massage(connection_to_characters[connection1]).encode("utf-8"))

file.write(connection_to_characters[connection1].__repr__() + "\n")
file.write(connection_to_characters[connection2].__repr__() + "\n")

while game_rounds <= 3:
    if player_one_wins_count == 2 or player_two_wins_count == 2:
        break
    else:
        datas = []
        connected = []
        ready_clients = []

        while len(connected) < len(connections):
            ready_connections, _, _ = select.select(connections, [], [])
            for connection in ready_connections:
                if connection not in connected:
                    connected.append(connection)
        while len(ready_clients) < len(connections):
            ready_connections, _, _ = select.select(connections, [], [])
            for connection in ready_connections:
                data = connection.recv(1024).decode("utf-8")
                if connection not in ready_clients:
                    datas.append(data)
                    ready_clients.append(connection)

            if "DEF" in datas:
                if datas[0] == "DEF":
                    characters[0].success_of_def = characters[0].def_activision()
                    characters[0].success_of_def = characters[1].def_activision()

            for index in range(2):
                if datas[index] == "ATK":
                    characters[index].success_of_atk = characters[index].physical_atk_activision()
                    characters[index].physical_atk_choice(characters[1 - index])
                elif datas[index] == "MATK":
                    characters[index].success_of_matk = characters[index].magical_atk_activision()
                    characters[index].magical_atk_choice(characters[1 - index])

        connection1.send(connection_to_characters[connection1].hp_mp_bar(connection_to_characters[connection2]).encode("utf-8"))
        connection2.send(connection_to_characters[connection2].hp_mp_bar(connection_to_characters[connection1]).encode("utf-8"))

        game_rounds, player_one_wins_count, player_two_wins_count = connection_to_characters[connection1].round_winner(connection_to_characters[connection2])

        for index in range(2):
            characters[index].success_of_atk = False
            characters[index].success_of_matk = False
            characters[index].success_of_def = False


server.close()
file.write(" server is closed")
file.close()
print("server is closed")
