# Importation de pygame
import pygame
import random

# Initialisation
pygame.init()

# Taille de la fenêtre
WIDTH = 900
HEIGHT = 600

# Création de la fenêtre
screen = pygame.display.set_mode((WIDTH, HEIGHT))
pygame.display.set_caption("Truth Or Dare")

# Horloge pour les FPS
clock = pygame.time.Clock()

# Couleurs
WHITE = (255, 255, 255)
BLACK = (20, 20, 20)
BLUE = (70, 130, 255)
GREEN = (80, 200, 120)
RED = (220, 80, 80)
GRAY = (40, 40, 40)

# Polices
title_font = pygame.font.SysFont("arial", 50)
text_font = pygame.font.SysFont("arial", 30)
small_font = pygame.font.SysFont("arial", 22)

# Variables du jeu
running = True
page = "menu"
selected_text = ""

# Liste des vérités
truths = [
    "Who was your first crush?",
    "What is your biggest fear?",
    "Have you ever lied to a friend?",
    "What is your most embarrassing moment?",
    "Who do you text the most?"
]

# Liste des actions
dares = [
    "Dance for 10 seconds.",
    "Sing a song loudly.",
    "Do 10 push-ups.",
    "Talk with an accent for 1 minute.",
    "Pretend to be a cat."
]

# Classe bouton
class Button:
    def __init__(self, x, y, w, h, text, color):
        self.rect = pygame.Rect(x, y, w, h)
        self.text = text
        self.color = color

    # Fonction pour afficher le bouton
    def draw(self):
        pygame.draw.rect(screen, self.color, self.rect, border_radius=12)

        txt = text_font.render(self.text, True, WHITE)
        txt_rect = txt.get_rect(center=self.rect.center)

        screen.blit(txt, txt_rect)

    # Vérifie si le bouton est cliqué
    def clicked(self, pos):
        return self.rect.collidepoint(pos)

# ---------------- PAGE 1 ----------------
# Boutons du menu principal
play_button = Button(320, 220, 250, 70, "PLAY", BLUE)
quit_button = Button(320, 330, 250, 70, "QUIT", RED)

# ---------------- PAGE 2 ----------------
# Boutons pour choisir Truth ou Dare
truth_button = Button(180, 420, 220, 70, "TRUTH", GREEN)
dare_button = Button(500, 420, 220, 70, "DARE", BLUE)

# ---------------- PAGE 3 ----------------
# Bouton retour
back_button = Button(320, 500, 250, 70, "BACK", RED)

# Boucle principale du jeu
while running:

    # Fond noir
    screen.fill(BLACK)

    # Gestion des événements
    for event in pygame.event.get():

        # Si le joueur ferme la fenêtre
        if event.type == pygame.QUIT:
            running = False

        # Détection des clics
        if event.type == pygame.MOUSEBUTTONDOWN:

            mouse_pos = pygame.mouse.get_pos()

            # ----------- MENU -----------
            if page == "menu":

                # Si PLAY est cliqué
                if play_button.clicked(mouse_pos):
                    page = "game"

                # Si QUIT est cliqué
                if quit_button.clicked(mouse_pos):
                    running = False

            # ----------- PAGE GAME -----------
            elif page == "game":

                # Choix d'une vérité aléatoire
                if truth_button.clicked(mouse_pos):
                    selected_text = random.choice(truths)
                    page = "result"

                # Choix d'une action aléatoire
                if dare_button.clicked(mouse_pos):
                    selected_text = random.choice(dares)
                    page = "result"

            # ----------- PAGE RESULT -----------
            elif page == "result":

                # Retour à la page précédente
                if back_button.clicked(mouse_pos):
                    page = "game"

    # ======================================================
    # PAGE 1 : MENU
    # Cette page sert d'accueil au joueur
    # ======================================================
    if page == "menu":

        # Titre principal
        title = title_font.render("TRUTH OR DARE", True, WHITE)
        screen.blit(title, (230, 100))

        # Petit texte
        info = small_font.render("Simple Beginner Pygame Game", True, GRAY)
        screen.blit(info, (320, 170))

        # Affichage des boutons
        play_button.draw()
        quit_button.draw()

    # ======================================================
    # PAGE 2 : CHOIX
    # Le joueur choisit Truth ou Dare
    # ======================================================
    elif page == "game":

        # Titre
        title = title_font.render("Choose One", True, WHITE)
        screen.blit(title, (300, 120))

        # Explication
        txt = small_font.render(
            "Click a button to get a random challenge",
            True,
            GRAY
        )
        screen.blit(txt, (250, 200))

        # Boutons
        truth_button.draw()
        dare_button.draw()

    # ======================================================
    # PAGE 3 : RESULTAT
    # Affiche la question ou l'action
    # ======================================================
    elif page == "result":

        # Titre
        title = title_font.render("Your Challenge", True, WHITE)
        screen.blit(title, (250, 100))

        # Rectangle pour le texte
        pygame.draw.rect(screen, GRAY, (120, 220, 660, 140), border_radius=15)

        # Texte choisi
        result = text_font.render(selected_text, True, WHITE)

        # Centre le texte
        result_rect = result.get_rect(center=(WIDTH // 2, 290))

        screen.blit(result, result_rect)

        # Bouton retour
        back_button.draw()

    # Mise à jour de l'écran
    pygame.display.update()

    # 60 FPS
    clock.tick(60)

# Fermeture de pygame
pygame.quit()

