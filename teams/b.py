from teams.helper_function import Troops, Utils

class module_player:
    def __init__(self):

        self.team_name = "Priyam"
        self.troops = [Troops.wizard,Troops.minion,Troops.archer,Troops.giant,Troops.dragon,Troops.skeleton,Troops.balloon,Troops.barbarian]
        self.deploy_list = Troops([])
        self.team_signal = ""
    
    def deploy(self, arena_data:dict):
        """
        DON'T TEMPER DEPLOY FUCNTION
        """
        self.deploy_list.list_ = []
        self.logic(arena_data)
        return self.deploy_list.list_, self.team_signal

    def logic(self, arena_data:dict):
        global team_signal
        # self.deploy_list.list_.append((arena_data["MyTower"].deployable_troops[0],(-25,0)))
        # self.deploy_list.list_.append((arena_data["MyTower"].deployable_troops[1],(25,0)))