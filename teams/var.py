import random
from teams.helper_function import Troops, Utils
class module_player:
    def __init__(self):

        self.team_name = "Tejesh"
        self.troops = [
            Troops.wizard,Troops.minion,Troops.archer,Troops.giant,
            Troops.dragon,Troops.knight,Troops.skeleton,Troops.prince
        ]
        self.deploy_list = Troops([])
        self.team_signal = ""

    # def random_x(self, min_val=-25, max_val=25):
    #     return random.randint(min_val, max_val)

    def deploy(self, arena_data: dict):
        """
        DON'T TEMPER DEPLOY FUNCTION
        """
        self.deploy_list.list_ = []
        self.logic(arena_data)
        return self.deploy_list.list_, ""

    def logic(self, arena_data: dict):
        global team_signal
        deployable = arena_data["MyTower"].deployable_troops

        if arena_data["OppTower"].health>arena_data["MyTower"].health:
            mode=1
        elif arena_data["OppTower"].health<=arena_data["MyTower"].health:
            mode=2

        data_1=[troop for troop in arena_data["OppTroops"] if troop.position[0] >= 0 and troop.position[1] < 25]
        data_2=[troop for troop in arena_data["OppTroops"] if troop.position[0] >= 0 and troop.position[1] < 50 and troop.position[1] > 25]
        data_3=[troop for troop in arena_data["OppTroops"] if troop.position[0] >= 0 and troop.position[1] < 75 and troop.position[1] > 50]
        data_4=[troop for troop in arena_data["OppTroops"] if troop.position[0] >= 0 and troop.position[1] > 75]
        data_5=[troop for troop in arena_data["OppTroops"] if troop.position[0] < 0 and troop.position[1] > 75]
        data_6=[troop for troop in arena_data["OppTroops"] if troop.position[0] < 0 and troop.position[1] < 75 and troop.position[1] > 50]
        data_7=[troop for troop in arena_data["OppTroops"] if troop.position[0] < 0 and troop.position[1] < 50 and troop.position[1] > 25]
        data_8=[troop for troop in arena_data["OppTroops"] if troop.position[0] < 0 and troop.position[1] < 25]

        our_data_1=[troop for troop in arena_data["MyTroops"] if troop.position[0] >= 0 and troop.position[1] < 25]
        our_data_2=[troop for troop in arena_data["MyTroops"] if troop.position[0] >= 0 and troop.position[1] < 50 and troop.position[1] > 25]
        our_data_3=[troop for troop in arena_data["MyTroops"] if troop.position[0] >= 0 and troop.position[1] < 75 and troop.position[1] > 50]
        our_data_4=[troop for troop in arena_data["MyTroops"] if troop.position[0] >= 0 and troop.position[1] > 75]
        our_data_5=[troop for troop in arena_data["MyTroops"] if troop.position[0] < 0 and troop.position[1] > 75]
        our_data_6=[troop for troop in arena_data["MyTroops"] if troop.position[0] < 0 and troop.position[1] < 75 and troop.position[1] > 50]
        our_data_7=[troop for troop in arena_data["MyTroops"] if troop.position[0] < 0 and troop.position[1] < 50 and troop.position[1] > 25]
        our_data_8=[troop for troop in arena_data["MyTroops"] if troop.position[0] < 0 and troop.position[1] < 25]

        if mode==1:
            DEFENCE = {"Wizard", "Minion", "Dragon", "Barbarian", "Archer"}
            ATTACK = {"Wizard", "Prince", "Dragon", "Giant", "Minion"}
            if len(data_2 + data_7 + data_1 + data_8) > 0:
                for x in data_2+data_7:
                    if x.name == "Wizard":
                        if "Knight" in deployable:
                            self.deploy_list.list_.append(("Knight", x.position))
                            break
                    elif x.name == "Dragon":
                        if "Minion" in deployable:
                            self.deploy_list.list_.append(("Minion", x.position))
                            break
                deploy_position = (0, 10)
                for troop in deployable:
                    if troop in DEFENCE and len(our_data_1 + our_data_7) < 3:
                        self.deploy_list.list_.append((troop, deploy_position))

            elif arena_data["MyTower"].total_elixir > 6:
                deploy_position = (-25, 50)
                if "Giant" in deployable:
                    self.deploy_list.list_.append(("Giant", deploy_position))
                elif "Prince" in deployable:
                    self.deploy_list.list_.append(("Prince", deploy_position))
                else:
                    for trp in deployable:
                        if trp in ATTACK:
                            self.deploy_list.list_.append((trp, deploy_position))
                            break

        elif mode==2:
            DEFENCE = {"Wizard", "Minion", "Dragon", "Barbarian", "Archer"}
            if len(data_2 + data_7 + data_1 + data_8) > 0:
                for x in data_2+data_7:
                    if x.name == "Wizard":
                        if "Knight" in deployable:
                            self.deploy_list.list_.append(("Knight", x.position))
                            break
                    elif x.name == "Dragon":
                        if "Minion" in deployable:
                            self.deploy_list.list_.append(("Minion", x.position))
                            break
                deploy_position = (0, 10)
                for troop in deployable:
                    if troop in DEFENCE and len(our_data_1 + our_data_7) < 3:
                        self.deploy_list.list_.append((troop, deploy_position))
            elif arena_data["MyTower"].total_elixir > 8:
                if len(data_3 + data_4) == 0:
                    deploy_position = (25, 50)
                    if "Prince" in deployable:
                        self.deploy_list.list_.append(("Prince", deploy_position))
                elif len(data_5 + data_6) == 0:
                    deploy_position = (-25, 50)
                    if "Prince" in deployable:
                        self.deploy_list.list_.append(("Prince", deploy_position))
                deploy_position = (0, 0)
                self.deploy_list.list_.append((deployable[0] if deployable[0] != "Knight" else deployable[1], deploy_position))
