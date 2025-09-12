from models.character import Character


class Wolf(Character):
    def __init__(self):
        super().__init__()
        print("Wolf created")