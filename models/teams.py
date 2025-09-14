from models import character


class Teams:
    def __init__(self):
        """Prépare une list de personnages vide
        """
        self.__characters = []
        
    def __str__(self):
        cpt_characters = len(self.__characters)
        if cpt_characters == 0:
            return "Aucun personnage dans la team"
        else:
            return f"Il y a {cpt_characters} dans la Team"
            
        
        
    #region getters
    @property
    def characters(self) -> list : 
        return self.__characters
    
    #endregion getters
    
    #region setters
    
    #endregion setters
    
    #region Méthodes
    def add_characters(self, characters:list):
        for c in characters:
            self.__characters.append(c)
    
    #endregion Méthodes
        
    