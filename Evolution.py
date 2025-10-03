import multiprocessing as mp
from joblib import Parallel, delayed
import numpy as np
import GNN as GNN
from game import Game
import teams.a as a
import teams.b as b
import pickle
import matplotlib.pyplot as plt

Opponent = a.module_player()
opp_b = b.module_player()
number_of_players = 100
ELITE = 10
n_cores = 10
num_simulation = 5

def save(id_iteration):
     with open("weights/player_{}.obj".format(id_iteration),'wb') as file_save:
         #We create a dict of the snake parameters
         to_save = {"father layers":population[id_iteration].father_dna._layers,
                      "mother layers":population[id_iteration].mother_dna._layers,
                      "father biases":population[id_iteration].father_dna._biases,
                      "mother biases":population[id_iteration].mother_dna._biases,
                      "reward":population[id_iteration]._reward}
         #And save it using picke
         pickle.dump(to_save,file_save, protocol=pickle.HIGHEST_PROTOCOL)

def load(id_iteration):
     with open("weights/player_{}.obj".format(id_iteration),'rb') as file_save:
        player_params = pickle.load(file_save)
        snake = GNN.player()
        snake.father_dna._layers = player_params["father layers"]
        snake.father_dna._biases = player_params["father biases"]
        snake.mother_dna._layers = player_params["mother layers"]
        snake.mother_dna._biases = player_params["mother biases"]
        snake._reward = player_params["reward"]
         
        return snake

#pool of all players
population = []
for _ in range(number_of_players):
    S = GNN.player()
    population.append(S)

rewards = []

def Recombination(father, mother):
    child = GNN.NeuralNetwork()
    # for i in range(len(child._layers)):
    #     for j in range(len(child._layers[i])):
    #         if np.random.rand() > 0.5:
    #             child._layers[i][j] = father._layers[i][j]
    #             child._biases[i][j] = father._biases[i][j]
    #         else:
    #             child._layers[i][j] = mother._layers[i][j]
    #             child._biases[i][j] = mother._biases[i][j]
    # child.father_dna._layer = father.father_dna._layers
    # child.father_dna._biases = father.father_dna._biases
    # child.mother_dna._layer = mother.mother_dna._layers
    # child.mother_dna._biases = mother.mother_dna._biases
    return father

# training loop
top_10_rewards = np.zeros(10)
for epoch in range(10):

    task = [delayed(S.run_simulation)(Opponent, num_simulation) for S in population]
    result = Parallel(n_jobs=n_cores)(task)

    for i, p in enumerate(population):
        p._reward = result[i]

    population.sort(key=lambda player: player._reward, reverse=True)
    
    print(f"Epoch:{epoch} Top 5 ", [S._reward for S in population[:5]])
    avg_reward = sum([S._reward for S in population])/number_of_players
    top_10_rewards[epoch] = avg_reward

    new_population = [None]*number_of_players

    #retaining top 10
    for i in range(ELITE):
        new_population[i] = population[i]

    #making other 90 players
    for i in range(ELITE, number_of_players):
        father = np.random.choice(population[-ELITE:])
        mother = np.random.choice(population[-ELITE:])
        S = GNN.player()
        S.father_dna = Recombination(father.father_dna, father.mother_dna)
        S.mother_dna = Recombination(mother.father_dna, mother.mother_dna)
        S.father_dna.mutate()
        S.mother_dna.mutate()
        new_population[i] = S

    population = new_population

    #plotting rewards of whole generation
    plt.plot([p._reward for p in population])
    plt.xlabel('Player Index')
    plt.ylabel('Reward')
    plt.title('Rewards of Players in Current Generation')
    plt.show()

for i, player in enumerate(population):
    save(i)


#plotting the progess
plt.plot(top_10_rewards)

# print(Game(opp_b, Opponent).run())

#######################################################


# for _ in range(100):
#     # for S in population:
#     #     print("player ", i)
#     #     print(S.run_simulation(Opponent))



    # population.sort(key=lambda player: player._reward, reverse=True)
    # new_population = [None]*number_of_players
    # for i in range(ELITE):
    #     new_population[i] = population[-i]
    # for i in range(ELITE, number_of_players):
    #     father = np.random.choice(population[-ELITE:])
    #     mother = np.random.choice(population[-ELITE:])
    #     S = GNN.player()
    #     S.father_dna = Recombination(father.father_dna, father.mother_dna)
    #     S.mother_dna = Recombination(mother.father_dna, mother.mother_dna)
    #     S.father_dna.mutate()
    #     S.mother_dna.mutate()
    #     new_population[i] = S
    # population = new_population