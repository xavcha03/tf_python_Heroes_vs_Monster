from models.character import Character


class Human(Character):
    def __init__(self):
        super().__init__()
        print("Human created")