import random

class Dice():
    """Classe représentant un dé à X faces avec ces méthodes.
    """        
    @staticmethod
    def roll(qty_faces: int) -> int:
        return random.randint(1, qty_faces)
    
    @staticmethod
    def roll_dices_max(qty_dice:int, qty_faces:int, qty_to_keep: int) -> list[int] :
        """_summary_
            Lance un nombre de dés (qty_dice) de (qty_faces) faces et ne garde que les (qty_to_keep )
        Args:
            qty_faces (int): (y) Nombre de faces des dés
            qty_to_keep (int): (x) Nombre de dés max à garder

        Returns:
            list[int]: liste de (x) dés de (y) faces
        """
        dice_list = []
        
        for i in range(qty_dice):
            dice_list.append(Dice.roll(qty_faces))
            
        dice_list.sort(reverse=True)
        return dice_list[:qty_to_keep]
            
    
if __name__ == "__main__":
    rolls = Dice.roll_dices_max(12, 6, 3)
    print(rolls)