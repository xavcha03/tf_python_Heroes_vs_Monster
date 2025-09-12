from models import character
from models.characters_types.dragonnet import Dragonnet
from models.characters_types.dwarf import Dwarf
from models.characters_types.human import Human
from models.characters_types.orc import Orc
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
        ocrs = self.create_orcs(3)
        dragonnet = self.create_dragonnets(3)
        
    #region Méthode
    def start_game(self):
        while not self.__is_game_over:
            self.__is_game_over = True
            pass
        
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
    
    
        