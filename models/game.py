import os
from models.characters_types.dragonnet import Dragonnet
from models.characters_types.dwarf import Dwarf
from models.characters_types.human import Human
from models.characters_types.orc import Orc
from models.characters_types.wolf import Wolf
from models.map import Map
from models.teams import Teams
from models.ui import Ui

HUMAN_START_NUMBER = 5

class Game:
    """_summary_
    """
    
    def __init__(self):
        self.__is_game_over = False
        self.__heroes = Teams()
        self.__heroes.add_characters(self.create_humans(3))
        self.__heroes.add_characters(self.create_dwarfs(3))
        
        self.__monsters = Teams()
        self.__monsters.add_characters(self.create_wolfs(3))
        self.__monsters.add_characters(self.create_orcs(3))
        self.__monsters.add_characters(self.create_dragonnets(3))
        
        self.__map = Map(9,9) # Initialisation de la taille de la map

        self.__map.add_heroes(self.__heroes)
        self.__map.add_monsters(self.__monsters)
        
    #region Méthode
    def start_game(self):
        while not self.__is_game_over:
            os.system("clear")
            # Boucle de jeu
            choice = Ui.display_menu()
            self.handle_menu_choice(choice)
            print(self.__map)
            pass
        
    def handle_menu_choice(self, choice: int):
        """Execute la bonne méthode game en fonction du choix de l'utilisateur dans le MENU

        Args:
            choice (int): un entier représentant le choix de l'utilisateur dans le menu
        """
        match choice:
            case 1:
                Ui.display_team(self.__heroes)
                input("Appuyez sur une touche pour revenir au menu ...")
            case 2:
                Ui.display_map(self.__map.matrix, self.__map.player_position)
                input("Appuyez sur une touche pour revenir au menu ...")
            case _:
                print("Choix Invalide")
            
        
    def add_monsters(self):
        """Ajoute des zone de monstres sur la map
        """
        pos_monster = [1,1]
        print(pos_monster)
        
        self.__map.add_monster(pos_monster)
        
            
    def create_character(self, type:str) :
        """Crée un personnage de type "human", "dwarf", "wolf", "orc", "dragonnet"
            ex : create_character("human")
        Returns:
            Human | Dwarf | Wolf: 
        """
        match type:
            case "human": return Human()
            case "dwarf": return Dwarf()
            case "wolf": return Wolf()
            case "orc": return Orc()
            case "dragonnet": return Dragonnet()
            case _: 
                raise ValueError(f"Type de personnage invalide: {type}. Types supportés: 'human', 'dwarf', 'wolf'")
            
        
    def create_characters(self, character_type: str, qty: int) -> list:
        """Crée une liste de personnages du type spécifié"""
        characters: list = []
        for i in range(qty):
            characters.append(self.create_character(character_type))
        
        return characters 
        
    def create_humans(self, qty) -> list[Human]:
        return self.create_characters("human", qty)
    
    def create_dwarfs(self, qty) -> list[Dwarf]:
        return self.create_characters("dwarf", qty)

    def create_wolfs(self, qty) -> list[Wolf]:
        return self.create_characters("wolf", qty)
    
    def create_orcs(self, qty) -> list[Orc]:
        return self.create_characters("orc", qty)
        
    def create_dragonnets(self, qty) -> list[Dragonnet]:
        return self.create_characters("dragonnet", qty)
    #endregion Méthode