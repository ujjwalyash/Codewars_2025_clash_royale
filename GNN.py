import numpy as np
from teams.helper_function import Troops, Utils
from game import Game
import pickle #used to store the different generations

def sigmoid_activate(layer): #Sigmoid function
    return 1/(1+np.exp(-0.2*layer))


def softmax_activate(layer): #Softmax function
    m = np.exp(layer)
    return m/np.sum(m)

def relu_activate(layer):
    return np.max(layer*[[1, 0.1]], axis=1)
    # return np.array([max(x, 0.1*x) for x in layer])
    # return np.max(,axis=1)

class NeuralNetwork():
    def __init__(self):
        self._layers = []
        self._biases = []
        self.MUTATION_RATE = 1

        self.input_size = 40
        output_size = 24
        neurons=16 #remove later


        # low = -np.sqrt(6/(self.input_size+output_size))*2
        # high = np.sqrt(6/(self.input_size+output_size))*2
        low = -0.8
        high = 0.8

        # self._outputs = np.random.uniform(low, high, (output_size,neurons))
        # self._outputs_bias = np.random.uniform(low, high, (output_size,1))    
       
        #making layers
        self._layers.append(np.random.uniform(low, high, (32 ,self.input_size))) #we initialize random values
        self._biases.append(np.random.uniform(low/40, high/40, (32, 1))) #we ini)tialize random values.

        self._layers.append(np.random.uniform(low, high, (16 ,32))) #)we initialize random values
        self._biases.append(np.random.uniform(low/40, high/40, (16, 1))) #we ini)tialize random values.
   
        self._layers.append(np.random.uniform(low, high, (16 ,16))) #)we initialize random values
        self._biases.append(np.random.uniform(low/40, high/40, (16, 1))) #we ini)tialize random values.

        self._layers.append(np.random.uniform(low, high, (16 ,16))) #)we initialize random values
        self._biases.append(np.random.uniform(low/40, high/40, (16, 1))) #we ini)tialize random values.

        self._layers.append(np.random.uniform(low, high, (output_size ,16))) #)we initialize random values
        self._biases.append(np.random.uniform(low/40, high/40, (output_size, 1))) #we ini)tialize random values.

    def forward(self, inputs):
        inputs = np.reshape(inputs, (self.input_size, 1))
        # print("got", inputs)
       
        for i in range(4): #we zip the biases to the layer
            inputs = np.matmul(self._layers[i],inputs)+self._biases[i]
            # print("iputs", inputs)
            # print("inputs+bais", inputs)
            inputs = np.max(inputs*[[1, 0.1]], axis=1)[:, np.newaxis]
       
        output_layer = np.matmul(self._layers[-1], inputs) + self._biases[-1]
        # print(output_layer)
        # print(sigmoid_activate(output_layer))
       
        return sigmoid_activate(output_layer)
    
    # def mutate(self):
    #     for i in range(len(self._layers)):
    #         if np.random.rand() < self.MUTATION_RATE:
    #             # print("np.random.normal", np.random.normal(0, 0.1, self._layers[i].shape))
    #             # print("self_layer", self._layers[i])
    #             # print(np.random.normal(0, 0.1, self._layers[i].shape)*self._layers[i]*np.random.randint(0,2, self._layers[i].shape))
    #             self._layers[i] = self._layers[i] + np.random.normal(0, 1, self._layers[i].shape)*self._layers[i]*np.random.randint(0,2, self._layers[i].shape)
    #     for i in range(len(self._biases)):
    #         if np.random.rand() < self.MUTATION_RATE:
    #             # print(np.random.normal(0, 0.1, self._biases[i].shape)*self._biases[i])
    #             self._biases[i] = self._biases[i] + np.random.normal(0, 1, self._biases[i].shape)*self._biases[i]*np.random.randint(0,2, self._biases[i].shape)


class player():
    def __init__(self):
        self.team_name = "GNN"
        self.troops = [
            Troops.wizard, Troops.minion, Troops.archer, Troops.prince,
            Troops.dragon, Troops.skeleton, Troops.knight, Troops.barbarian
        ]
        self.troop_id = {
            Troops.wizard: 0, Troops.knight: 3, Troops.giant: 6, Troops.musketeer: 9,
            Troops.dragon: 12, Troops.balloon: 15, Troops.valkyrie: 18, Troops.barbarian: 21,
            Troops.archer: 24, Troops.skeleton: 27, Troops.minion: 30, Troops.prince: 33
            }
    
        # Weights for each troop_health
        self.troop_maxhealth = {
            Troops.wizard: 1100/2, Troops.knight: 1938, Troops.giant: 5423, Troops.musketeer: 792*1.5,
            Troops.dragon: 1267/2, Troops.balloon: 2226, Troops.valkyrie: 2097, Troops.barbarian: 736*1.5,
            Troops.archer: 334, Troops.skeleton: 89*1.5*1.5, Troops.minion: 252*1.25, Troops.prince: 1920
        }
        self.troops_constant =  self.troops.copy()
        self.deploy_list = Troops([])
        self.father_dna = NeuralNetwork()
        self.mother_dna = NeuralNetwork()
        self._reward = 0
        self.output_father_memory = np.zeros(24)
        self.output_mother_memory = np.zeros(24)

    def deploy(self, arena_data: dict):
        """
        DON'T TEMPER DEPLOY FUNCTION
        """
        self.deploy_list.list_ = []
        var_reward, mem_reward = self.logic(arena_data)
        return self.deploy_list.list_, ""
    
    def play(self, observation):
        out_father = self.father_dna.forward(observation)
        out_mother = self.mother_dna.forward(observation)
        # print(np.max(out_father[:8]), np.max(out_mother[:8]))
        # print("time", 90*observation[36])

        # varience_father = np.var(out_father[0:8])
        # varience_mother = np.var(out_mother[0:8])

        # if observation[36]*900 == 1:
        #     self.output_father_memory = out_father
        #     self.output_mother_memory = out_mother

        # reward_memory = 0
        # if observation[36]*900 % 100 == 99:
        #     reward_memory = np.sqrt(np.sum((out_father-self.output_father_memory)**2)) + np.sqrt(np.sum((out_mother-self.output_mother_memory)**2))
        #     # print("memory", self.output_father_memory)
        #     # print("output", out_father)
        #     self.output_father_memory = out_father
        #     self.output_mother_memory = out_mother
        # father_card_index = np.argmax(out_father[0:8], axis=0)
        # father_card_val = out_father[father_card_index]

        # mother_card_index = np.argmax(out_mother[0:8], axis=0)
        # mother_card_val = out_mother[mother_card_index]

        # if max(mother_card_val, father_card_val) > 0.4 :
        #     if mother_card_val >= father_card_val:
        #         return mother_card_index, out_mother[2*mother_card_index+8],  out_mother[2*mother_card_index+9]   
        #     elif father_card_val >= father_card_val:
        #         return father_card_index, out_father[2*father_card_index+8],  out_father[2*father_card_index+9]
        return out_father, out_mother, 0, 0
        # return out_father, out_mother, (varience_father**2+varience_mother**2), reward_memory
    
    def run_simulation(self, Opponent, Opponent_2):
        total_reward = 0
        # reward_against_tejesh = 0
        # for _ in range(7):
        #     reward = Game(self, Opponent).run(multiplier)
        #     total_reward += reward
        #     # print(reward)
        # for _ in range(3):
        #     reward = Game(self, Opponent_2).run(multiplier)
        #     total_reward += reward
        # for _ in range(4):
        #     reward = Game(self, Opponent_3).run(multiplier)
        #     total_reward += reward
        # for _ in range(2):
        #     reward = Game(self, Opponent_4).run(multiplier)
        #     total_reward += reward
    
        # if self._reward == best_player._reward:
        #     pass
        # else:
        total_reward += Game(self, Opponent).run(7)
        total_reward += Game(self, Opponent_2).run(7)
        # for i in range(3):
        #     reward = Game(self, Opponent).run(multiplier)
        #     total_reward += reward
        #     sims += 1
        #     reward_against_tejesh += reward

        # self._reward = total_reward
        # print("self_reward", self._reward)
        return total_reward/14
        # return (total_reward, reward_against_tejesh/3)

    
    def logic(self, arena_data: dict):
        GAME_TIME = 1800
    
        # prepare data to feed to NN    
        my_tower = arena_data["MyTower"]
        my_troops = arena_data["MyTroops"]
        opp_tower = arena_data["OppTower"]
        opp_troops = arena_data["OppTroops"]
    
    
    
        opp_importance = [None]*len(opp_troops)
        i=0
        for troop in opp_troops:
                dist = np.sqrt((troop.position[0])**2 + (troop.position[1])**2)
                # print("troop in arena dist", dist)
                opp_importance[i] = ((self.troop_id[troop.name], 8*np.sqrt(max(troop.health,0))/(np.sqrt(max(dist,15))*np.sqrt(self.troop_maxhealth[troop.name]))
                                       ,troop.position[0], troop.position[1]))
                i += 1
               
        # opp_importance.sort(key=lambda x: x[1], reverse=True)
        # if len(opp_importance) > 6:
        #     threshold = opp_importance[6][1]
        # else:
        #     threshold = 0
        threshold = 0
        opp_importance = np.array(opp_importance)
    
        # format (imp, x, y)*12, elixir, tower health diff, tower health , time
        input_NN=np.zeros(40)
    
        for troop_id, importance, x, y in opp_importance:
        
            # count = np.sum([1 for id in opp_importance[:,0] if id == troop_id])
            count = np.count_nonzero((opp_importance[:,0] - troop_id)==0)
    
            new_imp = importance
            if count != 1:
                new_imp = importance*np.sqrt(count/2)
    
            if new_imp > threshold:
            
                input_NN[int(troop_id)] = new_imp
                input_NN[int(troop_id+1)] = x/25 + 1
                input_NN[int(troop_id+2)] = y/50
    
        input_NN[36] = my_tower.game_timer*2/GAME_TIME
        input_NN[37] = 1 if opp_tower.health == my_tower.health else 2 if (opp_tower.health - my_tower.health) > -500 else 0

        for troop in my_troops:
            if troop.name == Troops.wizard:
                input_NN[38] = troop.position[0]/25 + 1
                input_NN[39] = troop.position[1]/50
    
        ##########################################################################################

        # print("feeding", input_NN)
        out_father, out_mother, var_reward, memory_reward = self.play(input_NN)

        ##########################################################################################
   
        #for boosting deployable troops
        dep_troops = np.zeros(24)
        for i, troop in enumerate(self.troops_constant):
            if troop in my_tower.deployable_troops:
                dep_troops[i] = 1
        dep_troops = np.reshape(dep_troops, (24,1))
        out_mother += dep_troops*0.3
        out_father += dep_troops*0.3

        #dim are (24,1)
        father_card_val = np.max(out_father[:8], axis=0)
        mother_card_val = np.max(out_mother[:8], axis=0)


        if mother_card_val >= father_card_val:

            # print("mother's choice")
            mother_card_index = np.argmax(out_mother[0:8], axis=0)
            
            if np.max(out_mother[0:8]) > 0.6:
                card_index, pos_x, pos_y = mother_card_index[0], out_mother[2*mother_card_index+8][0][0],  out_mother[2*mother_card_index+9][0][0]
                self.deploy_list.list_.append((self.troops_constant[card_index],(50*pos_x-25, pos_y*50)))

        elif father_card_val >= father_card_val:
        
            # print("father's choice")
            father_card_index = np.argmax(out_father[0:8], axis=0)

            if np.max(out_father[0:8]) > 0.6:
                card_index, pos_x, pos_y = father_card_index[0], out_father[2*father_card_index+8][0][0],  out_father[2*father_card_index+9][0][0]
                self.deploy_list.list_.append((self.troops_constant[card_index],(50*pos_x-25, pos_y*50)))

        return var_reward, memory_reward

        # for id, importance in opp_importance[:7]:
        #     input_NN[id] += importance

        # for i in range(opp_importance.__len__()):
        #     print(f"({opp_importance[i][0]}, {opp_importance[i][1]:.2f})", end = " ")
        # print()

    
    
        # move = agent.play(input_NN)

        # print("move", move)

        # deploy_list.list_.append((arena_data["MyTower"].deployable_troops[1],(50*move[1][0]-25,move[2][0]*50)))
        # deploy_list.list_.append((arena_data["MyTower"].deployable_troops[1],(25,0)))