import os
from rich import print
from rich import table
from rich.table import Table

from models.teams import Teams



class Map:
    def __init__(self, width:int = 9, height:int = 9):
        #Initialisation de la matrice de la map 
        self.__width = width
        self.__height = height
        self.__player_x = 5
        self.__player_y = 5
        self.__matrix = [[0 for _ in range(width)] for _ in range(height)]
        self.__teams = {
            "heroes": [],
            "monsters": []
            #"npcs": [] TODO
        }
        
        
    def __str__(self) -> str:
        return f"La map fait {self.__width} de large et {self.__height}\nEt le joueur se trouve en x = {self.__player_x}, y = {self.__player_y}"
    
    #region getters
    @property
    def player_x(self) :
        return self.__player_x 
    
    @property
    def player_y(self) :
        return self.__player_y
    
    @property
    def player_position(self):
        return (self.__player_x, self.__player_y)
    
    @property
    def matrix(self):
        return self.__matrix
    
    #endregion getters
    
    #region setters
    
    #endregion getters
    
    #region méthodes
    def move_player(self, direction: str, case:int = 1):
        """Déplace le joueur dans une direction voulut du nombre de case voulue (1 par def)

        Args:
            direction (str): NOTRH | SOUTH | WEST | EAST
            case (int, optional): Nombre de case à bouger. Defaults to 1.
        """
        match direction:
            case "EAST":
                self.go_east(case)
            case "WEST":
                self.go_west(case)
            case "NORTH":
                self.go_north(case)
            case "SOUTH":
                self.go_south(case)
        
    def go_east(self, nbr_case:int = 1) :
        """Essaye d'aller une case à l'est
        """
        future_position_x = self.__player_x + nbr_case
        
        if future_position_x > map.__width - 1:
            future_position_x = map.__width - 1
        
        self.__player_x = future_position_x 
        
    def go_west(self, nbr_case:int = 1) :
        """Essaye d'aller une case à l'ouest
        """
        future_position_x = self.__player_x - nbr_case
        
        if future_position_x < 0:
            future_position_x = 0
        
        self.__player_x = future_position_x 
        
    def go_north(self, nbr_case:int = 1) :
        """Essaye d'aller une case au nord
        """
        future_position_y = self.__player_y - nbr_case
        
        if future_position_y < 0:
            future_position_y = 0
        
        self.__player_y = future_position_y 
        
    def go_south(self, nbr_case:int = 1) :
        """Essaye d'aller une case à l'ouest
        """
        future_position_y = self.__player_y + nbr_case
        
        if future_position_y > self.__height - 1:
            future_position_y = self.__height - 1
        
        self.__player_y = future_position_y
        
    # def add_monster(self, pos_monster):
    #     x, y = pos_monster
    #     self.__matrix[y][x] = 1
        
        
    def add_heroes(self, heroes:Teams):
        self.__teams["heroes"] = heroes
        
    def add_monsters(self, monsters:Teams):
        self.__teams["monsters"] = monsters

      
        
    
    #endregion méthode
        
if __name__ == "__main__":
    os.system("clear")
    map = Map()
    
    # __str__
    #print(f"Le joueur est en position (x, y) : {map.player_x} , {map.player_y}")
    
    # Test déplacement dans map
    
    # Avance d'une case par défaut
    map.go_east()
    print(map)
    
    map.go_east(50) # test de sortie de la map
    print(map)
    
    map.go_west(4)
    print(map)
    
    # utilisation de la méthode move
    map2 = Map(100, 100)
    map2.move_player("SOUTH", 10)
    print(map2)