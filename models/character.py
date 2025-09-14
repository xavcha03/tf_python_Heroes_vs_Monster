from .dices import Dice

class Character:
    """_summary_
    Classe personnage
    """
    
    def __init__(self):
        """
        Génération d'un personnage
        """
        self.__strength = self.__calcul_strength()
        self.__endurance = self.__calcul_endu()
        self.__health = self.__calcul_health()
        
    def __str__(self) -> str:
        return f"""{self.__class__.__name__}
    💪\t  Force : {self.__strength}
    🏃\t  Endurance : {self.__endurance}
    ❤️\t  Santé : {self.__health}
    """
    #region Getters
    @property
    def damage(self) -> int:
        damage = Dice.roll(4)
        return self.__strength + damage
    
    @property
    def strength(self) -> int:
        return self.__strength
    
    @property
    def endurance(self) -> int:
        return self.__endurance
    
    @property
    def health(self) -> int:
        return self.__health
    
    @property
    def name(self) -> str:
        return self.__class__.__name__
    
    
    #endregion Getters
    
    
    #region Setters
    
    #endregion Setters
    
    #region Methods
    def __calcul_strength(self) -> int:
        """Calcule la force du personnage en lançant 4 dés à 6 faces et en gardant les 3 meilleurs résultats.

        Returns:
            int: La somme des 3 meilleurs dés lancés pour déterminer la force du personnage
        """
        rolls = Dice.roll_dices_max(4, 6, 3)
        return sum(rolls)
    
    def __calcul_endu(self) -> int:
        """Calcule l'endurance du personnage en lançant 4 dés à 6 faces et en gardant les 3 meilleurs résultats.

        Returns:
            int: La somme des 3 meilleurs dés lancés pour déterminer la force du personnage
        """
        rolls = Dice.roll_dices_max(4, 6, 3)
        return sum(rolls)
        
    
    def __calcul_health(self) -> int:
        if self.__endurance < 5:
            modifier = -1
        elif self.__endurance < 10:
            modifier = 0
        elif self.__endurance < 15:
            modifier = 1
        else:
            modifier = 2
        return self.__endurance + modifier
    
    def hit(self, opponent):
        opponent.receive_hit(self)
        pass
    
    def receive_hit(self, opponent):
        
        self.__health -= opponent.damage
    
    
    #endregion Methods
    
        