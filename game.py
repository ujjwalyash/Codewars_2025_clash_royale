import os
os.environ['PYGAME_HIDE_SUPPORT_PROMPT'] = "hide"
import pygame
import sys
from scripts.utils import *
from scripts.statics import *
from scripts.assets import load_assets
from scripts.Troops.tower import Tower
from scripts.decoration import Decoration, Decoration_Left, Decoration_Right
from scripts.dataflow import DataFlow
import random
from scripts.game_config import *

class Game:
    def __init__(self, player1, player2):
        # pygame.init()
        # pygame.font.init()
        # pygame.display.set_caption('Code Royale')
        self.player1 = player1
        self.player2 = player2
        self.arena_display_size = (ARENA_WIDTH,ARENA_HEIGHT)
        # self.side_display_size = ((FULL_WIDTH-MIDDLE_WIDTH)//2, FULL_HEIGHT)
        self.tile_size = ARENA_WIDTH/12
        # self.middle_screen = pygame.Surface((MIDDLE_WIDTH,MIDDLE_HEIGHT))
        # self.screen = pygame.Surface((MIDDLE_WIDTH,MIDDLE_HEIGHT),pygame.SRCALPHA)
        # self.shadow_screen = pygame.Surface((MIDDLE_WIDTH,MIDDLE_HEIGHT),pygame.SRCALPHA)
        # self.left_screen = pygame.Surface(self.side_display_size)
        # self.right_screen = pygame.Surface(self.side_display_size)
        # self.main_screen = pygame.display.set_mode((200,200),pygame.RESIZABLE)
        # self.main_screen = pygame.display.set_mode((FULL_WIDTH,EXTRA_HEIGHT),pygame.RESIZABLE)

        self.GAME_END_TIME = GAME_END_TIME
        self.last_update = "2:25pm"
        self.fps = FPS*800
        self.clock = pygame.time.Clock()
        self.game_counter = 0
        self.winner = None
        self.message = None
        self.tower_size = 2.25*self.tile_size
        towers_position = (ARENA_WIDTH/2,ARENA_HEIGHT)
        # self.assets = load_assets()
        deploy_area = (0,self.arena_display_size[0],self.arena_display_size[1]/2,self.arena_display_size[1])

        # self.middle_map = Middle_Map(self.assets["middle_map"])
        """
        NOTE
        TOWER 1's PERSPECTIVE IS GAME's PERSPECTIVE
        """
        self.team_name1 = player1.team_name
        self.team_name2 = player2.team_name
        deployable_troops1 = player1.troops
        random.shuffle(deployable_troops1)
        deployable_troops2 = player2.troops
        random.shuffle(deployable_troops2)
        self.team1_script_test = True
        self.team2_script_test = True
        self.tower1 = Tower("Tower 1", towers_position,self.tower_size, deploy_area, deployable_troops1)
        self.tower2 = Tower("Tower 2", convert_player2(towers_position,self.arena_display_size),self.tower_size, convert_player2_area(deploy_area,self.arena_display_size), deployable_troops2, troop2=True) # troop2 means you are player 2
        self.tower1.oppTower = self.tower2
        self.tower1.oppTroops = self.tower2.myTroops
        self.tower2.oppTower = self.tower1
        self.tower2.oppTroops = self.tower1.myTroops
        self.data_provided1 = {}
        self.data_provided2 = {}
    
    def render_game_screen(self):
        reward_dam = 0
        reward_use = 0
        reward_wizard = 0
        # var_reward = 0
        # constant_output_reward = 0
        # end_time = self.game_counter
        # self.middle_map.render(self.middle_screen)
        
        # self.screen.fill((0, 0, 0, 0)) # clear screen
        # self.shadow_screen.fill((0, 0, 0, 0)) # clear screen
        player1 = self.player1
        player2 = self.player2
        if GAME_END_TIME > self.game_counter >= GAME_START_TIME:
            reward_use, reward_wizard = DataFlow.provide_data(self)
            old_tower1_health = self.tower1.health
            DataFlow.deployment(self, player1, player2)
            # reward_wizard = DataFlow.deployment(self, player1, player2)
            DataFlow.attack_die(self)
            Decoration.check_game_end(self)
            if self.tower1.health < old_tower1_health:
                reward_dam -= 2

        if self.game_counter < GAME_START_TIME - 2: # 2 -> BUFFER
            Decoration.entry_text(self)
        if self.game_counter >= GAME_END_TIME:
            winning_reward = Decoration.outro_text(self)
            return 0, 0, winning_reward,True, reward_wizard
            # return 0,True

        # self.main_screen.blit(self.middle_screen, ((FULL_WIDTH-MIDDLE_WIDTH)//2, 0))
        # self.main_screen.blit(self.shadow_screen, ((FULL_WIDTH-MIDDLE_WIDTH)//2, 0))
        # self.main_screen.blit(self.screen, ((FULL_WIDTH-MIDDLE_WIDTH)//2, 0))
        return reward_dam, reward_use, 0, False, reward_wizard
    
    def render_left_screen(self):
        Decoration_Left.render_background(self)
        if GAME_END_TIME > self.game_counter >= GAME_START_TIME:
            Decoration_Left.render_screen(self)
        self.main_screen.blit(self.left_screen, (0, 0))
    def render_right_screen(self):
        Decoration_Right.render_background(self)
        if GAME_END_TIME > self.game_counter >= GAME_START_TIME:
            Decoration_Right.render_screen(self)       
        self.main_screen.blit(self.right_screen, ((FULL_WIDTH+MIDDLE_WIDTH)//2, 0))

    def run(self, iterations):
        end = False
        total = 0
        reward_tower_use = 0
        reward_tower_damage = 0
        reward_winning = 0
        wizard_reward = 0

        for i in range(iterations):
            while not end:
                # constant_output_rew, reward_tower_dam, reward_tower_u, reward_v, reward_winning, end, end_time = self.render_game_screen()

                reward_tower_dam, reward_tower_u, reward_winn, end, reward_wizz = self.render_game_screen()

                # constant_output_reward += constant_output_rew
                reward_tower_damage += reward_tower_dam
                reward_tower_use += reward_tower_u
                wizard_reward += reward_wizz
                reward_winning += reward_winn


                self.clock.tick(self.fps)
                # end_time += 1
                self.game_counter += 1
            end=False
            self.game_counter = 0

        # multiplier_const = 8
        # constant_output_reward = min(constant_output_reward*(multiplier)*20000/end_time, 700)
        # constant_output_reward *= multiplier_const

        # multiplier_var = 2
        # print(reward_var/end_time)
        # reward_var = min(500, reward_var*multiplier*50000/end_time)

        reward_tower_damage *= 10
        reward_winning *= 1/7
        reward_tower_use *= 1
        wizard_reward *= 0.2


        # print()
        # print("wizard reward", wizard_reward)
        # print("reward_tower_damage", reward_tower_damage)
        # print("reward_tower_use", reward_tower_use)
        # print("reward_winning", reward_winning)
        # print("tower healths", self.tower1.health, self.tower2.health)
        # print("end time", end_time/10)
        # # print("reward_var", reward_var)
        # # print("constant output reward_dam", constant_output_reward)
        # print("end time", end_time)
        # print()
        total = reward_tower_damage + reward_tower_use + reward_winning + wizard_reward
        return total
            # self.render_left_screen()
            # self.render_right_screen()
            # for event in pygame.event.get():
            #     if event.type == pygame.QUIT:
            #         pygame.quit()
            #         sys.exit()
            #     if event.type == pygame.KEYDOWN:
            #         if event.key == pygame.K_UP:
            #             self.fps = min(700,self.fps+5)
            #         if event.key == pygame.K_DOWN:
            #             self.fps = max(5,self.fps - 5)
            # pygame.display.update()