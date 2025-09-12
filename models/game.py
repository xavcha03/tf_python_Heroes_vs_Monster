from models import character
from models.characters_types.dwarf import Dwarf
from models.characters_types.human import Human
from models.characters_types.wolf import Wolf

HUMAN_START_NUMBER = 5

class Game:
    """_summary_
    """
    
    def __init__(self):
        self.__is_game_over = False
        humans = self.create_humans(3)
        dwarfs = self.create_dwarfs(3)
        
        wolfs = self.create_wolfs(3)
        
    #region Méthode
    def start_game(self):
        while not self.__is_game_over:
            pass
        
    def create_character(self, type:str) -> Human | Dwarf | Wolf:
        """Crée un personnage de type "humain", "dwarf", "loup"
            ex : create_character("human")
        Returns:
            Human | Dwarf | Wolf: 
        """
        if type == "human":
            return Human()
        elif type == "dwarf":
            return Dwarf()
        elif type == "wolf":
            return Wolf()
        else:
            raise ValueError(f"Type de personnage invalide: {type}. Types supportés: 'human', 'dwarf', 'wolf'")
        
    def create_characters(self, character_type: str, qty: int) -> list:
        """Crée une liste de personnages du type spécifié"""
        characters: list = []
        for i in range(qty):
            characters.append(self.create_character(character_type))
        
        return characters 
        
    def create_humans(self, qty) -> list[Human]:
        humans: list[Human] = []
        for i in range(qty):
            new_human = Human()
            humans.append(self.create_character("human"))
        print(new_human)
        return humans
    
    def create_dwarfs(self, qty) -> list[Dwarf]:
        dwarfs:list[Dwarf] = []
        for i in range(qty):
            new_dwarf = Dwarf()
            print(new_dwarf)
            dwarfs.append(new_dwarf)
        return dwarfs
    
    def create_wolfs(self, qty) -> list[Wolf]:
        wolfs:list[Wolf] = []
        for i in range(qty):
            new_wolf = Wolf()
            print(new_wolf)
            wolfs.append(new_wolf)
        return wolfs
    
    
            
    
    #endregion Méthode  
    
    
        