import pygame
import sys

# Configuración básica
WIDTH, HEIGHT = 800, 850
CELL_SIZE = 50
OFFSET_X, OFFSET_Y = 200, 200
FPS = 60

# Colores
WHITE = (255, 255, 255)
BLACK = (0, 0, 0)
GRAY = (200, 200, 200)
DARK_GRAY = (100, 100, 100)
BLUE = (50, 150, 255)
RED = (255, 50, 50)
GREEN = (50, 200, 50)

# Niveles
LEVELS = [
    {"nombre": "Corazon", "size": 5, "grid": [[0,1,0,1,0],[1,1,1,1,1],[1,1,1,1,1],[0,1,1,1,0],[0,0,1,0,0]]},
    {"nombre": "Cara Feliz", "size": 5, "grid": [[0,0,0,0,0],[0,1,0,1,0],[0,0,0,0,0],[1,0,0,0,1],[0,1,1,1,0]]},
    {"nombre": "Espada", "size": 5, "grid": [[0,0,1,0,0],[0,0,1,0,0],[0,1,1,1,0],[0,0,1,0,0],[0,0,1,0,0]]},
    {"nombre": "Casita", "size": 6, "grid": [[0,0,1,1,0,0],[0,1,1,1,1,0],[1,1,1,1,1,1],[0,1,1,1,1,0],[0,1,0,0,1,0],[0,1,1,1,1,0]]},
    {"nombre": "Arbol", "size": 6, "grid": [[0,0,1,1,0,0],[0,1,1,1,1,0],[1,1,1,1,1,1],[0,1,1,1,1,0],[0,0,1,1,0,0],[0,0,1,1,0,0]]},
    {"nombre": "Patito", "size": 7, "grid": [[0,0,1,1,1,0,0],[0,1,1,1,1,1,0],[1,1,1,1,1,1,1],[0,0,1,1,1,0,0],[0,0,1,1,1,1,1],[0,0,1,1,1,1,1],[0,0,0,1,1,1,0]]},
    {"nombre": "Pez", "size": 7, "grid": [[0,0,0,1,0,0,0],[0,0,1,1,1,0,0],[0,1,1,1,1,1,0],[1,1,1,1,1,1,1],[0,1,1,1,1,1,0],[0,0,1,1,1,0,0],[0,0,0,1,0,0,0]]},
    {"nombre": "Ave", "size": 8, "grid": [[0,0,0,0,1,1,0,0],[0,0,0,1,1,1,1,0],[0,0,1,1,1,1,1,1],[0,1,1,1,1,1,0,0],[1,1,1,1,1,0,0,0],[0,1,1,1,0,0,0,0],[0,0,1,0,0,0,0,0],[0,1,0,0,0,0,0,0]]},
    {"nombre": "Perrito", "size": 9, "grid": [[0,0,0,1,1,1,0,0,0],[0,1,1,1,1,1,1,1,0],[0,1,0,1,1,1,0,1,0],[0,1,1,1,1,1,1,1,0],[0,0,1,1,1,1,1,0,0],[0,0,1,0,0,0,1,0,0],[0,1,1,1,1,1,1,1,0],[0,1,0,1,1,1,0,1,0],[0,0,0,1,1,1,0,0,0]]},
    {"nombre": "Elefante", "size": 10, "grid": [[0,0,1,1,1,1,1,0,0,0],[0,1,1,1,1,1,1,1,0,0],[0,1,0,1,1,1,1,1,1,0],[1,1,1,1,1,1,1,1,1,1],[1,1,1,1,1,1,1,1,0,0],[0,0,1,1,1,1,1,1,0,0],[0,0,1,1,0,0,1,1,0,0],[0,0,1,1,0,0,1,1,0,0],[0,0,1,1,0,0,1,1,0,0],[0,1,1,0,0,0,1,1,0,0]]}
]

def obtener_pistas(secuencia):
    pistas = []
    contador = 0
    for celda in secuencia:
        if celda == 1:
            contador += 1
        elif contador > 0:
            pistas.append(contador)
            contador = 0
    if contador > 0:
        pistas.append(contador)
    return pistas if pistas else [0]

class NonogramGame:
    def __init__(self):
        pygame.init()
        self.screen = pygame.display.set_mode((WIDTH, HEIGHT))
        pygame.display.set_caption("Nonogram Pygame")
        self.clock = pygame.time.Clock()
        self.font = pygame.font.SysFont("Arial", 24)
        self.small_font = pygame.font.SysFont("Arial", 18)
        self.nivel_idx = 0
        self.reset_nivel()

    def reset_nivel(self):
        self.nivel = LEVELS[self.nivel_idx]
        self.size = self.nivel["size"]
        self.player_grid = [[0 for _ in range(self.size)] for _ in range(self.size)]
        self.row_clues = [obtener_pistas(row) for row in self.nivel["grid"]]
        self.col_clues = [obtener_pistas([self.nivel["grid"][r][c] for r in range(self.size)]) for c in range(self.size)]
        self.victoria = False
        # Ajustar tamaño de celda según el nivel
        self.cell_size = min(50, (WIDTH - OFFSET_X - 50) // self.size)

    def draw(self):
        self.screen.fill(WHITE)
        
        # Dibujar título y nivel
        titulo = self.font.render(f"Nivel {self.nivel_idx + 1}: {self.nivel['nombre']}", True, BLACK)
        self.screen.blit(titulo, (WIDTH // 2 - titulo.get_width() // 2, 20))
        
        inst = self.small_font.render("Click Izquierdo: Pintar | Click Derecho: Marcar X", True, DARK_GRAY)
        self.screen.blit(inst, (WIDTH // 2 - inst.get_width() // 2, 60))

        # Dibujar pistas de filas
        for r, clues in enumerate(self.row_clues):
            txt = " ".join(map(str, clues))
            img = self.small_font.render(txt, True, BLACK)
            self.screen.blit(img, (OFFSET_X - img.get_width() - 10, OFFSET_Y + r * self.cell_size + self.cell_size // 4))

        # Dibujar pistas de columnas
        for c, clues in enumerate(self.col_clues):
            for i, val in enumerate(reversed(clues)):
                img = self.small_font.render(str(val), True, BLACK)
                self.screen.blit(img, (OFFSET_X + c * self.cell_size + self.cell_size // 3, OFFSET_Y - (i + 1) * 20 - 5))

        # Dibujar cuadrícula y celdas
        for r in range(self.size):
            for c in range(self.size):
                rect = pygame.Rect(OFFSET_X + c * self.cell_size, OFFSET_Y + r * self.cell_size, self.cell_size, self.cell_size)
                pygame.draw.rect(self.screen, GRAY, rect, 1)
                
                if self.player_grid[r][c] == 1:
                    pygame.draw.rect(self.screen, BLACK, rect.inflate(-4, -4))
                elif self.player_grid[r][c] == 2:
                    pygame.draw.line(self.screen, RED, (rect.left+4, rect.top+4), (rect.right-4, rect.bottom-4), 2)
                    pygame.draw.line(self.screen, RED, (rect.right-4, rect.top+4), (rect.left+4, rect.bottom-4), 2)

        if self.victoria:
            txt = "¡NIVEL COMPLETADO! Haz click para continuar"
            overlay = self.font.render(txt, True, GREEN)
            self.screen.blit(overlay, (WIDTH // 2 - overlay.get_width() // 2, HEIGHT - 80))

        pygame.display.flip()

    def check_victoria(self):
        for r in range(self.size):
            for c in range(self.size):
                meta = self.nivel["grid"][r][c]
                actual = 1 if self.player_grid[r][c] == 1 else 0
                if meta != actual:
                    return False
        return True

    def run(self):
        running = True
        while running:
            for event in pygame.event.get():
                if event.type == pygame.QUIT:
                    running = False
                
                if event.type == pygame.MOUSEBUTTONDOWN and not self.victoria:
                    x, y = event.pos
                    if OFFSET_X <= x < OFFSET_X + self.size * self.cell_size and \
                       OFFSET_Y <= y < OFFSET_Y + self.size * self.cell_size:
                        c = (x - OFFSET_X) // self.cell_size
                        r = (y - OFFSET_Y) // self.cell_size
                        
                        if event.button == 1: # Izquierdo
                            if self.player_grid[r][c] == 1: self.player_grid[r][c] = 0
                            else: self.player_grid[r][c] = 1
                        elif event.button == 3: # Derecho
                            if self.player_grid[r][c] == 2: self.player_grid[r][c] = 0
                            else: self.player_grid[r][c] = 2
                        
                        if self.check_victoria():
                            self.victoria = True
                            
                elif event.type == pygame.MOUSEBUTTONDOWN and self.victoria:
                    self.nivel_idx += 1
                    if self.nivel_idx < len(LEVELS):
                        self.reset_nivel()
                    else:
                        print("¡Ganaste todos los niveles!")
                        running = False

            self.draw()
            self.clock.tick(FPS)

        pygame.quit()
        sys.exit()

if __name__ == "__main__":
    game = NonogramGame()
    game.run()
