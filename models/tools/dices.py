

from ..dices import Dice

class Dices():
    """Classe contenant les méthodes pour lancer les dés. 
    """
    
    def __init__(self) -> None:
        pass
    
    #region Mathode Statiques
    @staticmethod
    def roll_dices(qty_dices:int, faces:int = 6) -> list:
        return [Dice(faces).roll() for _ in range(qty_dices)]
    
    
    @staticmethod
    def roll_dices_max(qty_dices:int, qty_max:int):
        rolled_dices = Dices.roll_dices(qty_dices)
        
        
        
if __name__ == "__main__":
    roll = Dices.roll_dices(3)
    print(roll)