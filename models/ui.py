import os
from rich import print
from rich.panel import Panel
import time
from rich.progress import track
from rich.table import Table

from .teams import Teams

class Ui:
    def display_team(teams:Teams):
        os.system("clear")
        table = Table(title="Membres de l'équipe")
        
        table.add_column("Type", justify="right", style="cyan", no_wrap=True)
        table.add_column("💪", justify="right", style="cyan", no_wrap=True)
        table.add_column("🏃", justify="right", style="cyan", no_wrap=True)
        table.add_column("❤️", justify="right", style="cyan", no_wrap=True)
        
        
        for c in teams.characters:
            table.add_row(c.name, str(c.strength), str(c.endurance), str(c.health))      
            
        print(table)
    
    @staticmethod
    def display_menu() -> str:
        menu_items = [
            "[bold cyan]1.[/bold cyan] Afficher mon équipe",
            "[bold cyan]2.[/bold cyan] Avancer",
            "[bold cyan]3.[/bold cyan] Inventaire",
            "[bold cyan]4.[/bold cyan] Boutique",
            "[bold cyan]5.[/bold cyan] Quitter"
        ]
        menu_str = "\n".join(menu_items)
        print(Panel(menu_str, title="[bold magenta]=== MENU PRINCIPAL ===", subtitle="[green]Faites votre choix", border_style="bright_blue"))

        #Choix de l'utilisateur
        choice_not_valid = True
        while choice_not_valid:
            choice = input("Votre choix : ")
            if choice in ["1", "2", "3", "4", "5"]:
                choice_not_valid = False
            else:
                print("Choix invalide")
        
        return int(choice)
            
    @staticmethod 
    def display_map(matrix: [[]], player_position ):
        player_x, player_y = player_position
        width = len(matrix)
        height = len(matrix[0])
        print(f"hauteur map : {height}, largeur = {width}")
        print(f"Le joueur est en  : {player_x}, {player_y}")
        
        map_table = Table(title="🗺️ Shorewood")
        
        #colonnes
        map_table.add_column("Y\\X", justify="center", style="cyan")
        for x in range(width):
            map_table.add_column(str(x), justify="center", style="cyan")
        
        #row
        for y in range (height):
            row = [str(y)]
            
            for x in range(width):
                match matrix[y][x]:
                    case 0:
                        row.append("🌲")
                    case 1:
                        row.append("👹")
                
            map_table.add_row(*row)
            
        print(map_table)
        
        
        
    
    def display_test_1(self):
        print("[bold blue]=== MENU PRINCIPAL ===")
        print("[green]1. Nouvelle partie")
        print("[green]2. Charger une partie")
        print("[green]3. Quitter")
        print("[bold blue]=====================")
        
        
        #Panel
        print(Panel("Hello, [red]World!"))
        #Panel Fir
        print(Panel.fit("Hello, [red]World!"))
        #Panel with title and Subtitle
        print(Panel("Pannel content", title="The main panel title", subtitle="The subtitle"))
        
        #Table
        
        table = Table(title="Star Wars Movies", caption="En bas")
        table.add_column("Released", justify="right", style="cyan", no_wrap=True)
        
        table.add_column("Released", justify="right", style="cyan", no_wrap=True)
        table.add_column("Title", style="magenta")
        table.add_column("Box Office", justify="right", style="green")
        
        table.add_row("Dec 20, 2019", "Star Wars: The Rise of Skywalker", "$952,110,690")
        table.add_row("May 25, 2018", "Solo: A Star Wars Story", "$393,151,347")
        table.add_row("Dec 15, 2017", "Star Wars Ep. V111: The Last Jedi", "$1,332,539,889")
        table.add_row("Dec 16, 2016", "Rogue One: A Star Wars Story", "$1,332,439,889")
        
        print(table)
        
        #Prograss display
        for i in track(range(3), description="Processing..."):
            time.sleep(1)
        from rich.progress import Progress
        
        

        with Progress() as progress:

            task1 = progress.add_task("[red]Downloading...", total=1000)
            task2 = progress.add_task("[green]Processing...", total=1000)
            task3 = progress.add_task("[cyan]Cooking...", total=1000)

            while not progress.finished:
                progress.update(task1, advance=1)
                progress.update(task2, advance=0.3)
                progress.update(task3, advance=0.9)
                time.sleep(0.02)
        
        
    

if __name__ == "__main__":
    # Test de la classe Ui
    ui = Ui()
    ui.display_menu()