"""
DUCK HUNT: LA ÚLTIMA CACERÍA
Un juego de caza estilo retro con mecánicas modernas

Historia Original:
En el año 2045, la Reserva Natural "El Refugio" - el último santuario de vida silvestre 
real en un mundo dominado por la tecnología - fue invadida por aves biomecánicas creadas 
por la corporación NEXUS. Estas criaturas fueron diseñadas como drones de vigilancia, 
pero un virus corrupto las transformó en depredadores que amenazan el ecosistema.

Tú eres MAYA, la última guardabosques, una veterana de las Guerras Ecológicas. 
Tu compañero es FANG, un perro de caza cyborg con instintos letales y una personalidad 
feroz. Juntos deben purgar la reserva de la amenaza mecánica antes de que sea demasiado tarde.

Pero hay algo más oscuro acechando... El ALPHA NEXUS, el prototipo original, 
controla a todas las demás aves desde las sombras. Solo destruyéndolo podrás 
liberar verdaderamente El Refugio.

Controles:
- MOUSE: Mover mira
- CLICK IZQUIERDO: Disparar
- G: Activar Modo Berserker (cuando la barra está llena)
- ENTER: Seleccionar/Continuar
- ESC: Pausar

Código Secreto: Mantén SHIFT y presiona D-U-C-K en el menú principal
"""

import pygame
import random
import math
import os
import sys

# Inicializar Pygame
pygame.init()
pygame.mixer.init()

# Configuración de pantalla
SCREEN_WIDTH = 900
SCREEN_HEIGHT = 650
screen = pygame.display.set_mode((SCREEN_WIDTH, SCREEN_HEIGHT))
pygame.display.set_caption("Duck Hunt: La Última Cacería")

# Configurar cursor invisible
pygame.mouse.set_visible(False)

# Paleta de colores estilo NES clásico
COLORS = {
    'sky_blue': (135, 206, 235),
    'sky_orange': (255, 183, 122),
    'sky_pink': (255, 155, 155),
    'sky_night': (25, 25, 60),
    'grass_green': (34, 139, 34),
    'grass_dark': (22, 100, 22),
    'grass_light': (50, 180, 50),
    'tree_brown': (101, 67, 33),
    'tree_dark': (70, 45, 20),
    'leaf_green': (34, 120, 34),
    'leaf_dark': (20, 80, 20),
    'water_blue': (70, 130, 180),
    'water_light': (100, 160, 210),
    'mountain_purple': (80, 60, 100),
    'mountain_light': (120, 100, 140),
    'white': (255, 255, 255),
    'black': (0, 0, 0),
    'red': (220, 50, 50),
    'red_dark': (139, 0, 0),
    'orange': (255, 165, 0),
    'yellow': (255, 215, 0),
    'green': (50, 205, 50),
    'green_dark': (0, 100, 0),
    'blue': (65, 105, 225),
    'blue_dark': (25, 40, 80),
    'brown': (139, 90, 43),
    'brown_dark': (90, 60, 30),
    'tan': (210, 180, 140),
    'gray': (128, 128, 128),
    'gray_light': (180, 180, 180),
    'gray_dark': (80, 80, 80),
    'purple': (128, 0, 128),
    'gold': (255, 215, 0),
    'silver': (192, 192, 192),
    'bronze': (205, 127, 50),
    'cyan': (0, 255, 255),
    'amber': (255, 191, 0),
    'crimson': (220, 20, 60),
}

# Sistema de fuentes
def get_font(size, bold=False):
    """Obtiene una fuente del sistema"""
    font_names = ['Arial', 'Helvetica', 'Verdana', 'Tahoma', 'DejaVu Sans']
    for font_name in font_names:
        try:
            font_path = pygame.font.match_font(font_name, bold=bold)
            if font_path:
                return pygame.font.Font(font_path, size)
        except:
            continue
    return pygame.font.Font(None, size)


class MusicManager:
    """Gestiona la música del juego"""
    def __init__(self):
        self.music_files = {
            'menu': 'menu_music.mp3',
            'game': 'game_music.mp3',
            'victory': 'victory_music.mp3',
            'gameover': 'gameover_music.mp3',
            'secret': 'secret_music.mp3',
            'boss': 'boss_music.mp3'
        }
        self.fallback = 'background_music.mp3'
        self.current = None
        self.volume = 0.5
        
    def play(self, track_name, loops=-1):
        """Reproduce una pista de música"""
        try:
            music_file = self.music_files.get(track_name, self.fallback)
            if os.path.exists(music_file):
                pygame.mixer.music.load(music_file)
                pygame.mixer.music.set_volume(self.volume)
                pygame.mixer.music.play(loops)
                self.current = track_name
            elif os.path.exists(self.fallback):
                pygame.mixer.music.load(self.fallback)
                pygame.mixer.music.set_volume(self.volume)
                pygame.mixer.music.play(loops)
                self.current = 'fallback'
        except Exception as e:
            print(f"No se pudo cargar música: {e}")
            
    def stop(self):
        """Detiene la música"""
        try:
            pygame.mixer.music.stop()
            self.current = None
        except:
            pass
            
    def pause(self):
        """Pausa la música"""
        try:
            pygame.mixer.music.pause()
        except:
            pass
            
    def unpause(self):
        """Reanuda la música"""
        try:
            pygame.mixer.music.unpause()
        except:
            pass

music_manager = MusicManager()


class Particle:
    """Sistema de partículas para efectos visuales"""
    def __init__(self, x, y, color, lifetime=30, size=None, velocity=None):
        self.x = x
        self.y = y
        self.color = color
        self.lifetime = lifetime
        self.max_lifetime = lifetime
        self.size = size if size else random.randint(2, 6)
        if velocity:
            self.vx, self.vy = velocity
        else:
            angle = random.uniform(0, 2 * math.pi)
            speed = random.uniform(2, 6)
            self.vx = math.cos(angle) * speed
            self.vy = math.sin(angle) * speed
        
    def update(self):
        self.x += self.vx
        self.y += self.vy
        self.vy += 0.15
        self.lifetime -= 1
        return self.lifetime > 0
        
    def draw(self, surface):
        alpha = int(255 * (self.lifetime / self.max_lifetime))
        size = max(1, int(self.size * (self.lifetime / self.max_lifetime)))
        
        particle_surface = pygame.Surface((size * 2, size * 2), pygame.SRCALPHA)
        color_with_alpha = (*self.color[:3], alpha)
        pygame.draw.circle(particle_surface, color_with_alpha, (size, size), size)
        surface.blit(particle_surface, (int(self.x - size), int(self.y - size)))


class Duck:
    """Clase para los patos/aves mecánicas"""
    def __init__(self, level, is_secret=False, is_boss=False):
        self.level = level
        self.is_secret = is_secret
        self.is_boss = is_boss
        self.reset()
        
    def reset(self):
        """Reinicia el pato a un estado inicial"""
        self.is_hit = False
        self.escaped = False
        self.animation_frame = 0
        self.animation_timer = 0
        self.falling = False
        self.fall_speed = 0
        
        self.time_alive = 0
        self.max_time_alive = 360  # 6 segundos a 60fps
        self.escape_warning = False
        
        # Configuración según nivel y tipo
        if self.is_boss:
            self.x = SCREEN_WIDTH // 2
            self.y = 150
            self.width = 100
            self.height = 80
            self.speed = 4
            self.duck_type = 'boss'
            self.health = 10
            self.visible = True
            self.visibility_timer = 0
            self.visibility_duration = 120  # 2 segundos visible
            self.invisibility_duration = 60  # 1 segundo invisible
            self.max_time_alive = 9999  # El jefe no escapa por tiempo
        elif self.is_secret:
            self.x = random.randint(100, SCREEN_WIDTH - 100)
            self.y = random.randint(80, 250)
            self.width = 50
            self.height = 40
            # MODIFICACIÓN: Velocidad ajustada para nivel secreto
            base_speed = 5 + random.uniform(0, 3)
            self.speed = base_speed
            self.duck_type = 'golden'
            self.health = 1
            self.visible = True
        else:
            self.x = random.choice([50, SCREEN_WIDTH - 50])
            self.y = random.randint(100, 300)
            self.width = 55
            self.height = 45
            
            # MODIFICACIÓN: Velocidad ajustada para nivel 1
            if self.level == 1:
                base_speed = 1.5 + random.uniform(0, 1.0)  # Más lento en nivel 1
            else:
                base_speed = 2.0 + (self.level * 1.2) + random.uniform(0, 1.5)  # Aumenta desde nivel 2
            
            self.speed = base_speed
            self.duck_type = random.choice(['green', 'blue', 'brown'])
            self.health = 1
            self.visible = True
            
        angle = random.uniform(-0.8, 0.8)
        direction = 1 if self.x < SCREEN_WIDTH // 2 else -1
        self.vx = math.cos(angle) * self.speed * direction
        self.vy = math.sin(angle) * self.speed - 1
        
        self.direction_change_timer = random.randint(30, 90)
        
    def update(self):
        """Actualiza la posición y estado del pato"""
        if self.is_hit:
            if not self.falling:
                self.falling = True
                self.fall_speed = 0
            self.fall_speed += 0.6
            self.y += self.fall_speed
            if self.y > SCREEN_HEIGHT - 80:
                return False
            return True
            
        if self.escaped:
            return False
            
        self.time_alive += 1
        if self.time_alive > self.max_time_alive - 60:  # Último segundo parpadea
            self.escape_warning = True
        if self.time_alive >= self.max_time_alive:
            self.escaped = True
            return False
        
        # Lógica del jefe
        if self.is_boss:
            self.visibility_timer += 1
            if self.visible:
                if self.visibility_timer >= self.visibility_duration:
                    self.visible = False
                    self.visibility_timer = 0
                    # Teletransportarse a nueva posición
                    self.x = random.randint(100, SCREEN_WIDTH - 100)
                    self.y = random.randint(80, 250)
            else:
                if self.visibility_timer >= self.invisibility_duration:
                    self.visible = True
                    self.visibility_timer = 0
                    
            if self.visible:
                # Movimiento errático del jefe
                self.direction_change_timer -= 1
                if self.direction_change_timer <= 0:
                    angle = random.uniform(-math.pi, math.pi)
                    self.vx = math.cos(angle) * self.speed
                    self.vy = math.sin(angle) * self.speed
                    self.direction_change_timer = random.randint(20, 50)
                    
                self.x += self.vx
                self.y += self.vy
                
                # Límites para el jefe
                if self.x < 80:
                    self.x = 80
                    self.vx *= -1
                elif self.x > SCREEN_WIDTH - 80:
                    self.x = SCREEN_WIDTH - 80
                    self.vx *= -1
                if self.y < 60:
                    self.y = 60
                    self.vy *= -1
                elif self.y > 280:
                    self.y = 280
                    self.vy *= -1
            return True
        
        # Movimiento normal de patos
        self.direction_change_timer -= 1
        if self.direction_change_timer <= 0:
            angle = random.uniform(-0.6, 0.6)
            current_speed = math.sqrt(self.vx**2 + self.vy**2)
            direction = 1 if self.vx >= 0 else -1
            if random.random() < 0.3:
                direction *= -1
            self.vx = math.cos(angle) * current_speed * direction
            self.vy = math.sin(angle) * current_speed - random.uniform(0.5, 1.5)
            self.direction_change_timer = random.randint(25, 70)
        
        self.x += self.vx
        self.y += self.vy
        
        if self.y < 30:
            self.escaped = True
            return False
            
        # Rebotes en los lados
        if self.x < 40:
            self.x = 40
            self.vx = abs(self.vx)
        elif self.x > SCREEN_WIDTH - 40:
            self.x = SCREEN_WIDTH - 40
            self.vx = -abs(self.vx)
            
        # Rebote en la parte inferior
        if self.y > SCREEN_HEIGHT - 180:
            self.y = SCREEN_HEIGHT - 180
            self.vy = -abs(self.vy) - random.uniform(1, 3)
            
        # Animación
        self.animation_timer += 1
        if self.animation_timer >= 6:
            self.animation_timer = 0
            self.animation_frame = (self.animation_frame + 1) % 3
            
        return True
        
    def draw(self, surface):
        """Dibuja el pato"""
        # Si es jefe invisible, no dibujar
        if self.is_boss and not self.visible and not self.is_hit:
            # Dibujar efecto de distorsión
            for i in range(3):
                alpha = 30 - i * 10
                ghost = pygame.Surface((self.width + 20, self.height + 20), pygame.SRCALPHA)
                pygame.draw.ellipse(ghost, (100, 0, 150, alpha), (0, 0, self.width + 20, self.height + 20))
                surface.blit(ghost, (int(self.x - self.width//2 - 10), int(self.y - self.height//2 - 10)))
            return
            
        # Efecto de parpadeo cuando está por escapar
        if self.escape_warning and not self.is_hit:
            if (self.time_alive // 5) % 2 == 0:
                return  # No dibujar (efecto parpadeo)
        
        x, y = int(self.x), int(self.y)
        
        if self.is_hit and self.falling:
            self._draw_falling(surface, x, y)
        else:
            self._draw_flying(surface, x, y)
            
    def _draw_falling(self, surface, x, y):
        """Dibuja el pato cayendo"""
        colors = self._get_colors()
        
        # Cuerpo girando
        angle = self.fall_speed * 5
        body_surface = pygame.Surface((self.width + 20, self.height + 20), pygame.SRCALPHA)
        
        pygame.draw.ellipse(body_surface, colors['body'], 
                          (10, 10, self.width - 10, self.height - 15))
        
        # Ojos X (muerto)
        eye_x = self.width // 2
        eye_y = 15
        pygame.draw.line(body_surface, COLORS['black'], (eye_x - 5, eye_y - 3), (eye_x + 1, eye_y + 3), 2)
        pygame.draw.line(body_surface, COLORS['black'], (eye_x - 5, eye_y + 3), (eye_x + 1, eye_y - 3), 2)
        
        rotated = pygame.transform.rotate(body_surface, angle)
        rect = rotated.get_rect(center=(x, y))
        surface.blit(rotated, rect)
        
    def _draw_flying(self, surface, x, y):
        """Dibuja el pato volando"""
        colors = self._get_colors()
        facing_right = self.vx >= 0
        
        # Sombra
        shadow_surface = pygame.Surface((self.width, 15), pygame.SRCALPHA)
        pygame.draw.ellipse(shadow_surface, (0, 0, 0, 40), (0, 0, self.width, 15))
        surface.blit(shadow_surface, (x - self.width // 2, y + self.height // 2 + 5))
        
        # Alas animadas
        wing_offset = [0, -8, -4][self.animation_frame]
        wing_y = y + wing_offset
        
        if facing_right:
            wing_points = [(x - 15, wing_y), (x - 35, wing_y - 15), (x - 30, wing_y + 5)]
        else:
            wing_points = [(x + 15, wing_y), (x + 35, wing_y - 15), (x + 30, wing_y + 5)]
        pygame.draw.polygon(surface, colors['wing'], wing_points)
        pygame.draw.polygon(surface, colors['wing_dark'], wing_points, 2)
        
        # Cuerpo principal
        body_rect = pygame.Rect(x - self.width // 3, y - self.height // 3, 
                               self.width * 2 // 3, self.height * 2 // 3)
        pygame.draw.ellipse(surface, colors['body'], body_rect)
        pygame.draw.ellipse(surface, colors['body_dark'], body_rect, 2)
        
        # Cabeza
        head_x = x + (18 if facing_right else -18)
        head_y = y - 8
        head_radius = 14 if not self.is_boss else 22
        pygame.draw.circle(surface, colors['head'], (head_x, head_y), head_radius)
        pygame.draw.circle(surface, colors['head_dark'], (head_x, head_y), head_radius, 2)
        
        # Ojo
        eye_x = head_x + (5 if facing_right else -5)
        eye_y = head_y - 3
        pygame.draw.circle(surface, COLORS['white'], (eye_x, eye_y), 5)
        pygame.draw.circle(surface, COLORS['black'], (eye_x + (2 if facing_right else -2), eye_y), 3)
        
        # Brillo en el ojo
        pygame.draw.circle(surface, COLORS['white'], (eye_x + (3 if facing_right else -1), eye_y - 2), 1)
        
        # Pico
        if facing_right:
            beak_points = [(head_x + 10, head_y + 2), (head_x + 22, head_y + 4), (head_x + 10, head_y + 8)]
        else:
            beak_points = [(head_x - 10, head_y + 2), (head_x - 22, head_y + 4), (head_x - 10, head_y + 8)]
        pygame.draw.polygon(surface, colors['beak'], beak_points)
        
        # Cola
        if facing_right:
            tail_points = [(x - 20, y - 5), (x - 35, y - 15), (x - 32, y), (x - 38, y + 8), (x - 20, y + 5)]
        else:
            tail_points = [(x + 20, y - 5), (x + 35, y - 15), (x + 32, y), (x + 38, y + 8), (x + 20, y + 5)]
        pygame.draw.polygon(surface, colors['tail'], tail_points)
        
        # Efectos especiales para jefe
        if self.is_boss:
            # Aura púrpura
            for i in range(3):
                aura_size = 60 + i * 15 + math.sin(pygame.time.get_ticks() / 100) * 5
                aura_alpha = 50 - i * 15
                aura_surface = pygame.Surface((aura_size * 2, aura_size * 2), pygame.SRCALPHA)
                pygame.draw.circle(aura_surface, (150, 0, 200, aura_alpha), 
                                 (int(aura_size), int(aura_size)), int(aura_size))
                surface.blit(aura_surface, (x - aura_size, y - aura_size))
                
            # Barra de vida del jefe
            bar_width = 80
            bar_height = 8
            bar_x = x - bar_width // 2
            bar_y = y - 55
            pygame.draw.rect(surface, COLORS['gray_dark'], (bar_x - 2, bar_y - 2, bar_width + 4, bar_height + 4))
            pygame.draw.rect(surface, COLORS['red_dark'], (bar_x, bar_y, bar_width, bar_height))
            health_width = int(bar_width * (self.health / 10))
            pygame.draw.rect(surface, COLORS['red'], (bar_x, bar_y, health_width, bar_height))
            
            # Nombre del jefe
            font = get_font(14, bold=True)
            name_text = font.render("ALPHA NEXUS", True, COLORS['purple'])
            surface.blit(name_text, (x - name_text.get_width() // 2, bar_y - 20))
            
    def _get_colors(self):
        """Retorna los colores según el tipo de pato"""
        color_schemes = {
            'green': {
                'body': (76, 153, 76), 'body_dark': (50, 100, 50),
                'head': (34, 139, 34), 'head_dark': (20, 90, 20),
                'wing': (60, 130, 60), 'wing_dark': (40, 90, 40),
                'beak': (255, 165, 0), 'tail': (50, 110, 50)
            },
            'blue': {
                'body': (70, 130, 180), 'body_dark': (50, 100, 150),
                'head': (65, 105, 160), 'head_dark': (45, 75, 130),
                'wing': (100, 150, 200), 'wing_dark': (70, 120, 170),
                'beak': (255, 140, 0), 'tail': (80, 120, 160)
            },
            'brown': {
                'body': (160, 120, 80), 'body_dark': (120, 85, 55),
                'head': (139, 90, 43), 'head_dark': (100, 65, 30),
                'wing': (180, 140, 100), 'wing_dark': (140, 100, 60),
                'beak': (255, 180, 0), 'tail': (130, 95, 60)
            },
            'golden': {
                'body': (255, 215, 0), 'body_dark': (218, 165, 32),
                'head': (255, 200, 0), 'head_dark': (200, 150, 0),
                'wing': (255, 230, 100), 'wing_dark': (220, 180, 50),
                'beak': (255, 100, 0), 'tail': (230, 190, 50)
            },
            'boss': {
                'body': (100, 50, 150), 'body_dark': (70, 30, 110),
                'head': (120, 60, 180), 'head_dark': (80, 40, 130),
                'wing': (140, 80, 200), 'wing_dark': (100, 50, 160),
                'beak': (255, 50, 50), 'tail': (90, 45, 140)
            }
        }
        return color_schemes.get(self.duck_type, color_schemes['green'])


class Dog:
    """Clase para el perro cazador FANG - Diseño agresivo"""
    def __init__(self):
        self.x = SCREEN_WIDTH // 2
        self.y = SCREEN_HEIGHT - 100
        self.state = 'idle'
        self.timer = 0
        self.held_duck_type = None
        
        self.berserker_charge = 0
        self.berserker_max = 100
        self.berserker_active = False
        self.berserker_timer = 0
        self.berserker_duration = 300  # 5 segundos
        
    def add_berserker_charge(self, amount=15):
        """Agrega carga al modo berserker"""
        if not self.berserker_active:
            self.berserker_charge = min(self.berserker_max, self.berserker_charge + amount)
            
    def activate_berserker(self):
        """Activa el modo berserker si está cargado"""
        if self.berserker_charge >= self.berserker_max and not self.berserker_active:
            self.berserker_active = True
            self.berserker_timer = self.berserker_duration
            self.berserker_charge = 0
            return True
        return False
        
    def celebrate(self, duck_x, duck_type='green'):
        """El perro celebra mostrando el pato cazado"""
        self.state = 'celebrate'
        self.timer = 90
        self.x = duck_x
        self.held_duck_type = duck_type
        
    def laugh(self):
        """El perro se ríe cuando un pato escapa"""
        self.state = 'laugh'
        self.timer = 70
        
    def update(self):
        """Actualiza el estado del perro"""
        if self.timer > 0:
            self.timer -= 1
            if self.timer <= 0:
                self.state = 'idle'
                self.held_duck_type = None
                
        # Actualizar berserker
        if self.berserker_active:
            self.berserker_timer -= 1
            if self.berserker_timer <= 0:
                self.berserker_active = False
                
    def draw(self, surface):
        """Dibuja al perro FANG con diseño agresivo"""
        x, y = int(self.x), int(self.y)
        
        # Efecto berserker (aura roja)
        if self.berserker_active:
            pulse = math.sin(pygame.time.get_ticks() / 50) * 0.3 + 0.7
            for i in range(3):
                aura_size = 70 + i * 20
                aura_alpha = int((40 - i * 12) * pulse)
                aura_surface = pygame.Surface((aura_size * 2, aura_size * 2), pygame.SRCALPHA)
                pygame.draw.ellipse(aura_surface, (255, 0, 0, aura_alpha), 
                                   (0, 0, aura_size * 2, aura_size))
                surface.blit(aura_surface, (x - aura_size, y - aura_size // 2 - 20))
        
        if self.state == 'idle':
            self._draw_idle(surface, x, y)
        elif self.state == 'celebrate':
            self._draw_celebrate(surface, x, y)
        elif self.state == 'laugh':
            self._draw_laugh(surface, x, y)
            
        # Dibujar barra de berserker
        self._draw_berserker_bar(surface)
            
    def _draw_berserker_bar(self, surface):
        """Dibuja la barra de carga del modo berserker"""
        bar_width = 150
        bar_height = 12
        bar_x = 20
        bar_y = SCREEN_HEIGHT - 50
        
        # Fondo de la barra
        pygame.draw.rect(surface, COLORS['gray_dark'], (bar_x - 2, bar_y - 2, bar_width + 4, bar_height + 4))
        pygame.draw.rect(surface, COLORS['black'], (bar_x, bar_y, bar_width, bar_height))
        
        # Carga actual
        if self.berserker_active:
            # Barra parpadeante cuando está activo
            pulse = (pygame.time.get_ticks() // 100) % 2
            color = COLORS['red'] if pulse else COLORS['orange']
            charge_width = int(bar_width * (self.berserker_timer / self.berserker_duration))
        else:
            color = COLORS['crimson'] if self.berserker_charge >= self.berserker_max else COLORS['orange']
            charge_width = int(bar_width * (self.berserker_charge / self.berserker_max))
            
        pygame.draw.rect(surface, color, (bar_x, bar_y, charge_width, bar_height))
        
        # Borde
        pygame.draw.rect(surface, COLORS['white'], (bar_x - 2, bar_y - 2, bar_width + 4, bar_height + 4), 2)
        
        # Texto
        font = get_font(14, bold=True)
        if self.berserker_active:
            text = font.render("BERSERKER!", True, COLORS['red'])
        elif self.berserker_charge >= self.berserker_max:
            text = font.render("[G] ACTIVAR", True, COLORS['yellow'])
        else:
            text = font.render("FURIA", True, COLORS['white'])
        surface.blit(text, (bar_x + bar_width + 10, bar_y - 2))
            
    def _draw_idle(self, surface, x, y):
        """Dibuja al perro en estado de espera - agresivo"""
        # Cuerpo musculoso
        body_color = COLORS['brown'] if not self.berserker_active else (180, 80, 60)
        pygame.draw.ellipse(surface, body_color, (x - 35, y - 15, 70, 50))
        pygame.draw.ellipse(surface, COLORS['brown_dark'], (x - 35, y - 15, 70, 50), 3)
        
        # Collar con pinchos
        pygame.draw.rect(surface, COLORS['black'], (x - 20, y - 25, 40, 12))
        for i in range(5):
            spike_x = x - 16 + i * 8
            pygame.draw.polygon(surface, COLORS['silver'], 
                              [(spike_x, y - 25), (spike_x + 4, y - 35), (spike_x + 8, y - 25)])
        
        # Cabeza angular/agresiva
        head_points = [(x - 25, y - 20), (x, y - 55), (x + 25, y - 20), (x + 15, y), (x - 15, y)]
        pygame.draw.polygon(surface, body_color, head_points)
        pygame.draw.polygon(surface, COLORS['brown_dark'], head_points, 2)
        
        # Orejas puntiagudas erectas
        pygame.draw.polygon(surface, body_color, [(x - 22, y - 45), (x - 30, y - 75), (x - 10, y - 50)])
        pygame.draw.polygon(surface, (255, 180, 180), [(x - 20, y - 50), (x - 26, y - 68), (x - 13, y - 50)])
        pygame.draw.polygon(surface, body_color, [(x + 22, y - 45), (x + 30, y - 75), (x + 10, y - 50)])
        pygame.draw.polygon(surface, (255, 180, 180), [(x + 20, y - 50), (x + 26, y - 68), (x + 13, y - 50)])
        
        # Cejas fruncidas (enojado)
        pygame.draw.line(surface, COLORS['black'], (x - 18, y - 42), (x - 8, y - 38), 4)
        pygame.draw.line(surface, COLORS['black'], (x + 18, y - 42), (x + 8, y - 38), 4)
        
        # Ojos amenazantes
        eye_color = COLORS['red'] if self.berserker_active else COLORS['amber']
        pygame.draw.ellipse(surface, eye_color, (x - 16, y - 38, 10, 8))
        pygame.draw.ellipse(surface, eye_color, (x + 6, y - 38, 10, 8))
        pygame.draw.ellipse(surface, COLORS['black'], (x - 13, y - 37, 5, 6))
        pygame.draw.ellipse(surface, COLORS['black'], (x + 9, y - 37, 5, 6))
        
        # Cicatriz
        pygame.draw.line(surface, (200, 150, 150), (x - 5, y - 45), (x + 3, y - 30), 2)
        
        # Hocico con expresión gruñona
        pygame.draw.ellipse(surface, COLORS['tan'], (x - 12, y - 25, 24, 18))
        # Nariz
        pygame.draw.ellipse(surface, COLORS['black'], (x - 5, y - 22, 10, 8))
        # Boca gruñona
        pygame.draw.arc(surface, COLORS['black'], (x - 10, y - 18, 20, 10), 0, math.pi, 2)
        
        # Colmillos visibles
        pygame.draw.polygon(surface, COLORS['white'], [(x - 6, y - 12), (x - 4, y - 5), (x - 2, y - 12)])
        pygame.draw.polygon(surface, COLORS['white'], [(x + 6, y - 12), (x + 4, y - 5), (x + 2, y - 12)])
        
        # Patas delanteras musculosas
        pygame.draw.rect(surface, body_color, (x - 28, y + 20, 16, 35))
        pygame.draw.rect(surface, body_color, (x + 12, y + 20, 16, 35))
        pygame.draw.ellipse(surface, COLORS['brown_dark'], (x - 30, y + 50, 20, 12))
        pygame.draw.ellipse(surface, COLORS['brown_dark'], (x + 10, y + 50, 20, 12))
        
    def _draw_celebrate(self, surface, x, y):
        """Dibuja al perro celebrando con el pato - expresión satisfecha maliciosa"""
        body_color = COLORS['brown'] if not self.berserker_active else (180, 80, 60)
        
        # Cuerpo erguido
        pygame.draw.ellipse(surface, body_color, (x - 30, y - 25, 60, 55))
        
        # Collar con pinchos
        pygame.draw.rect(surface, COLORS['black'], (x - 18, y - 35, 36, 10))
        for i in range(4):
            spike_x = x - 14 + i * 8
            pygame.draw.polygon(surface, COLORS['silver'], 
                              [(spike_x, y - 35), (spike_x + 4, y - 43), (spike_x + 8, y - 35)])
        
        # Cabeza levantada
        head_points = [(x - 22, y - 35), (x, y - 70), (x + 22, y - 35)]
        pygame.draw.polygon(surface, body_color, head_points)
        
        # Orejas
        pygame.draw.polygon(surface, body_color, [(x - 20, y - 60), (x - 28, y - 88), (x - 8, y - 62)])
        pygame.draw.polygon(surface, body_color, [(x + 20, y - 60), (x + 28, y - 88), (x + 8, y - 62)])
        
        # Ojos entrecerrados (satisfacción maliciosa)
        eye_color = COLORS['red'] if self.berserker_active else COLORS['amber']
        pygame.draw.line(surface, COLORS['black'], (x - 15, y - 55), (x - 5, y - 53), 3)
        pygame.draw.line(surface, COLORS['black'], (x + 15, y - 55), (x + 5, y - 53), 3)
        pygame.draw.circle(surface, eye_color, (x - 10, y - 54), 3)
        pygame.draw.circle(surface, eye_color, (x + 10, y - 54), 3)
        
        # Hocico con sonrisa depredadora
        pygame.draw.ellipse(surface, COLORS['tan'], (x - 10, y - 45, 20, 15))
        pygame.draw.ellipse(surface, COLORS['black'], (x - 4, y - 42, 8, 6))
        
        # Sonrisa con colmillos
        pygame.draw.arc(surface, COLORS['black'], (x - 12, y - 38, 24, 12), math.pi, 2 * math.pi, 2)
        pygame.draw.polygon(surface, COLORS['white'], [(x - 8, y - 32), (x - 6, y - 26), (x - 4, y - 32)])
        pygame.draw.polygon(surface, COLORS['white'], [(x + 8, y - 32), (x + 6, y - 26), (x + 4, y - 32)])
        
        # Brazos sosteniendo pato
        pygame.draw.ellipse(surface, body_color, (x - 40, y - 10, 25, 18))
        pygame.draw.ellipse(surface, body_color, (x + 15, y - 10, 25, 18))
        
        # Mini pato muerto
        duck_y = y - 5
        duck_colors = {
            'green': (76, 153, 76), 'blue': (70, 130, 180),
            'brown': (160, 120, 80), 'golden': (255, 215, 0), 'boss': (100, 50, 150)
        }
        duck_color = duck_colors.get(self.held_duck_type, (76, 153, 76))
        pygame.draw.ellipse(surface, duck_color, (x - 18, duck_y - 8, 36, 22))
        pygame.draw.circle(surface, duck_color, (x + 12, duck_y - 8), 10)
        # Ojos X
        pygame.draw.line(surface, COLORS['black'], (x + 9, duck_y - 11), (x + 15, duck_y - 5), 2)
        pygame.draw.line(surface, COLORS['black'], (x + 9, duck_y - 5), (x + 15, duck_y - 11), 2)
        
        # Patas
        pygame.draw.rect(surface, body_color, (x - 22, y + 18, 14, 30))
        pygame.draw.rect(surface, body_color, (x + 8, y + 18, 14, 30))
        
    def _draw_laugh(self, surface, x, y):
        """Dibuja al perro riéndose burlonamente"""
        body_color = COLORS['brown'] if not self.berserker_active else (180, 80, 60)
        
        # Efecto de sacudida
        shake = math.sin(self.timer * 0.8) * 4
        x = int(x + shake)
        
        # Cuerpo
        pygame.draw.ellipse(surface, body_color, (x - 32, y - 18, 64, 50))
        
        # Collar con pinchos
        pygame.draw.rect(surface, COLORS['black'], (x - 18, y - 28, 36, 10))
        for i in range(4):
            spike_x = x - 14 + i * 8
            pygame.draw.polygon(surface, COLORS['silver'], 
                              [(spike_x, y - 28), (spike_x + 4, y - 36), (spike_x + 8, y - 28)])
        
        # Cabeza echada hacia atrás riendo
        head_points = [(x - 23, y - 25), (x, y - 58), (x + 23, y - 25)]
        pygame.draw.polygon(surface, body_color, head_points)
        
        # Orejas hacia atrás (relajadas pero aún puntiagudas)
        pygame.draw.polygon(surface, body_color, [(x - 18, y - 48), (x - 35, y - 60), (x - 10, y - 45)])
        pygame.draw.polygon(surface, body_color, [(x + 18, y - 48), (x + 35, y - 60), (x + 10, y - 45)])
        
        # Ojos cerrados de risa (pero con cejas agresivas)
        pygame.draw.arc(surface, COLORS['black'], (x - 18, y - 50, 14, 10), 0, math.pi, 3)
        pygame.draw.arc(surface, COLORS['black'], (x + 4, y - 50, 14, 10), 0, math.pi, 3)
        
        # Lágrimas de risa
        pygame.draw.circle(surface, COLORS['cyan'], (x - 20, y - 42), 3)
        pygame.draw.circle(surface, COLORS['cyan'], (x + 20, y - 42), 3)
        
        # Hocico
        pygame.draw.ellipse(surface, COLORS['tan'], (x - 10, y - 38, 20, 16))
        pygame.draw.ellipse(surface, COLORS['black'], (x - 4, y - 36, 8, 6))
        
        # Boca abierta riendo con colmillos
        pygame.draw.ellipse(surface, COLORS['red_dark'], (x - 14, y - 30, 28, 18))
        pygame.draw.ellipse(surface, (150, 50, 50), (x - 10, y - 26, 20, 10))
        # Colmillos grandes
        pygame.draw.polygon(surface, COLORS['white'], [(x - 10, y - 30), (x - 7, y - 20), (x - 4, y - 30)])
        pygame.draw.polygon(surface, COLORS['white'], [(x + 10, y - 30), (x + 7, y - 20), (x + 4, y - 30)])
        
        # Texto de risa agresivo
        font = get_font(20, bold=True)
        laugh_text = font.render("JA JA JA!", True, COLORS['crimson'])
        surface.blit(laugh_text, (x - laugh_text.get_width() // 2, y - 90))
        
        # Patas golpeando el suelo
        leg_offset = abs(math.sin(self.timer * 0.5)) * 5
        pygame.draw.rect(surface, body_color, (x - 26, y + 18 - leg_offset, 14, 32 + leg_offset))
        pygame.draw.rect(surface, body_color, (x + 12, y + 18, 14, 32))


class Crosshair:
    """Mira del jugador - Ahora controlada por mouse"""
    def __init__(self):
        self.x = SCREEN_WIDTH // 2
        self.y = SCREEN_HEIGHT // 2
        self.size = 25
        self.shooting = False
        self.shoot_animation = 0
        
    def update(self):
        """Actualiza la posición de la mira basándose en el mouse"""
        self.x, self.y = pygame.mouse.get_pos()
        
        # Limitar la mira dentro de la pantalla
        self.x = max(20, min(SCREEN_WIDTH - 20, self.x))
        self.y = max(20, min(SCREEN_HEIGHT - 100, self.y))
        
        # Animación de disparo
        if self.shooting:
            self.shoot_animation += 1
            if self.shoot_animation >= 5:
                self.shooting = False
                self.shoot_animation = 0
                
    def shoot(self):
        """Activa la animación de disparo"""
        self.shooting = True
        self.shoot_animation = 0
        
    def draw(self, surface, berserker_active=False):
        """Dibuja la mira con efecto de disparo"""
        x, y = int(self.x), int(self.y)
        color = COLORS['red'] if berserker_active else COLORS['red']
        size = self.size + 5 if berserker_active else self.size
        
        # Efecto de retroceso del disparo
        recoil = 0
        if self.shooting:
            recoil = 8
        
        # Círculo exterior
        pygame.draw.circle(surface, color, (x, y + recoil), size, 3)
        
        # Cruz central con efecto de disparo
        line_len = size + 10
        pygame.draw.line(surface, color, (x - line_len, y + recoil), (x - 8, y + recoil), 3)
        pygame.draw.line(surface, color, (x + 8, y + recoil), (x + line_len, y + recoil), 3)
        pygame.draw.line(surface, color, (x, y + recoil - line_len), (x, y + recoil - 8), 3)
        pygame.draw.line(surface, color, (x, y + recoil + 8), (x, y + recoil + line_len), 3)
        
        # Punto central
        pygame.draw.circle(surface, color, (x, y + recoil), 4)
        
        # Efecto berserker
        if berserker_active:
            pulse = math.sin(pygame.time.get_ticks() / 50) * 5
            pygame.draw.circle(surface, COLORS['orange'], (x, y + recoil), int(size + pulse), 2)
            
        # Efecto de destello cuando dispara
        if self.shooting:
            flash_size = self.shoot_animation * 4
            flash_surface = pygame.Surface((flash_size * 2, flash_size * 2), pygame.SRCALPHA)
            flash_alpha = 150 - self.shoot_animation * 30
            pygame.draw.circle(flash_surface, (255, 255, 200, flash_alpha), 
                             (flash_size, flash_size), flash_size)
            surface.blit(flash_surface, (x - flash_size, y - flash_size + recoil))
        
    def check_collision(self, duck, berserker_active=False):
        """Verifica colisión con un pato"""
        if not duck.visible:
            return False
        hitbox_bonus = 15 if berserker_active else 0
        dx = self.x - duck.x
        dy = self.y - duck.y
        distance = math.sqrt(dx * dx + dy * dy)
        return distance < (duck.width // 2 + 10 + hitbox_bonus)


class Background:
    """Fondo del escenario"""
    def __init__(self, level, is_secret=False):
        self.level = level
        self.is_secret = is_secret
        self.clouds = [(random.randint(0, SCREEN_WIDTH), random.randint(30, 120)) for _ in range(6)]
        self.trees = self._generate_trees()
        self.grass_offset = 0
        
        # Estrellas para nivel secreto/nocturno
        self.stars = [(random.randint(0, SCREEN_WIDTH), random.randint(0, 200)) for _ in range(50)]
        
    def _generate_trees(self):
        """Genera árboles para el escenario"""
        trees = []
        for i in range(8):
            x = i * 120 + random.randint(-20, 20)
            tree_type = random.choice(['pine', 'oak', 'bush'])
            size = random.uniform(0.8, 1.3)
            trees.append({'x': x, 'type': tree_type, 'size': size})
        return trees
        
    def draw(self, surface):
        """Dibuja el fondo completo"""
        if self.is_secret:
            self._draw_night_sky(surface)
        else:
            self._draw_day_sky(surface)
            
        self._draw_mountains(surface)
        self._draw_lake(surface)
        self._draw_grass_base(surface)
        self._draw_trees(surface)
        self._draw_grass_foreground(surface)
        
    def _draw_night_sky(self, surface):
        """Dibuja cielo nocturno"""
        for y in range(SCREEN_HEIGHT // 2):
            ratio = y / (SCREEN_HEIGHT // 2)
            r = int(15 + ratio * 10)
            g = int(15 + ratio * 15)
            b = int(40 + ratio * 20)
            pygame.draw.line(surface, (r, g, b), (0, y), (SCREEN_WIDTH, y))
            
        # Estrellas
        for star_x, star_y in self.stars:
            brightness = random.randint(150, 255)
            size = random.choice([1, 1, 1, 2])
            pygame.draw.circle(surface, (brightness, brightness, brightness), (star_x, star_y), size)
            
        # Luna
        pygame.draw.circle(surface, (240, 240, 220), (750, 80), 45)
        pygame.draw.circle(surface, (200, 200, 180), (760, 75), 38)
        
    def _draw_day_sky(self, surface):
        """Dibuja cielo diurno según el nivel"""
        sky_colors = {
            1: [(135, 206, 235), (176, 226, 255)],  # Azul claro
            2: [(255, 200, 150), (255, 230, 180)],  # Atardecer
            3: [(255, 150, 100), (255, 180, 130)],  # Crepúsculo
            4: [(80, 60, 100), (140, 100, 140)]     # Anochecer
        }
        colors = sky_colors.get(self.level, sky_colors[1])
        
        for y in range(SCREEN_HEIGHT // 2):
            ratio = y / (SCREEN_HEIGHT // 2)
            r = int(colors[0][0] + (colors[1][0] - colors[0][0]) * ratio)
            g = int(colors[0][1] + (colors[1][1] - colors[0][1]) * ratio)
            b = int(colors[0][2] + (colors[1][2] - colors[0][2]) * ratio)
            pygame.draw.line(surface, (r, g, b), (0, y), (SCREEN_WIDTH, y))
            
        # Sol o luna según nivel
        if self.level <= 2:
            sun_y = 80 + self.level * 30
            pygame.draw.circle(surface, (255, 220, 100), (SCREEN_WIDTH - 150, sun_y), 50)
            pygame.draw.circle(surface, (255, 240, 150), (SCREEN_WIDTH - 150, sun_y), 40)
        else:
            pygame.draw.circle(surface, (220, 220, 200), (750, 70), 35)
            
        # Nubes
        for cloud_x, cloud_y in self.clouds:
            cloud_color = (255, 255, 255) if self.level <= 2 else (200, 180, 180)
            pygame.draw.ellipse(surface, cloud_color, (cloud_x, cloud_y, 80, 35))
            pygame.draw.ellipse(surface, cloud_color, (cloud_x + 25, cloud_y - 15, 60, 35))
            pygame.draw.ellipse(surface, cloud_color, (cloud_x + 50, cloud_y, 70, 30))
            
    def _draw_mountains(self, surface):
        """Dibuja montañas de fondo"""
        mountain_color = COLORS['mountain_purple'] if not self.is_secret else (40, 30, 60)
        mountain_light = COLORS['mountain_light'] if not self.is_secret else (60, 50, 80)
        
        # Montañas lejanas
        points1 = [(0, 320), (150, 180), (300, 280), (450, 150), (600, 250), (750, 190), (SCREEN_WIDTH, 300), (SCREEN_WIDTH, 320)]
        pygame.draw.polygon(surface, mountain_color, points1)
        
        # Montañas cercanas
        points2 = [(0, 350), (200, 250), (400, 320), (550, 220), (700, 290), (SCREEN_WIDTH, 280), (SCREEN_WIDTH, 350)]
        pygame.draw.polygon(surface, mountain_light, points2)
        
    def _draw_lake(self, surface):
        """Dibuja un lago"""
        lake_color = COLORS['water_blue'] if not self.is_secret else (30, 50, 80)
        pygame.draw.ellipse(surface, lake_color, (100, 340, 700, 100))
        
        # Reflejos
        for i in range(5):
            ref_x = 150 + i * 120
            ref_y = 370 + random.randint(-5, 5)
            ref_color = COLORS['water_light'] if not self.is_secret else (50, 70, 100)
            pygame.draw.ellipse(surface, ref_color, (ref_x, ref_y, 60, 15))
            
    def _draw_grass_base(self, surface):
        """Dibuja la base de hierba"""
        grass_color = COLORS['grass_green'] if not self.is_secret else (20, 60, 30)
        pygame.draw.rect(surface, grass_color, (0, 420, SCREEN_WIDTH, SCREEN_HEIGHT - 420))
        
    def _draw_trees(self, surface):
        """Dibuja los árboles"""
        for tree in self.trees:
            if tree['type'] == 'pine':
                self._draw_pine(surface, tree['x'], 400, tree['size'])
            elif tree['type'] == 'oak':
                self._draw_oak(surface, tree['x'], 410, tree['size'])
            else:
                self._draw_bush(surface, tree['x'], 440, tree['size'])
                
    def _draw_pine(self, surface, x, y, size):
        """Dibuja un pino"""
        trunk_color = COLORS['tree_brown'] if not self.is_secret else (60, 40, 25)
        leaf_color = COLORS['leaf_dark'] if not self.is_secret else (15, 50, 20)
        
        h = int(80 * size)
        w = int(50 * size)
        
        pygame.draw.rect(surface, trunk_color, (x - 8, y, 16, 40))
        pygame.draw.polygon(surface, leaf_color, [(x, y - h), (x - w, y + 10), (x + w, y + 10)])
        pygame.draw.polygon(surface, leaf_color, [(x, y - h + 25), (x - w + 10, y + 25), (x + w - 10, y + 25)])
        
    def _draw_oak(self, surface, x, y, size):
        """Dibuja un roble"""
        trunk_color = COLORS['tree_brown'] if not self.is_secret else (50, 35, 20)
        leaf_color = COLORS['leaf_green'] if not self.is_secret else (20, 70, 25)
        
        pygame.draw.rect(surface, trunk_color, (x - 10, y, 20, 50))
        pygame.draw.circle(surface, leaf_color, (x, int(y - 30 * size)), int(45 * size))
        pygame.draw.circle(surface, leaf_color, (x - 25, int(y - 15 * size)), int(30 * size))
        pygame.draw.circle(surface, leaf_color, (x + 25, int(y - 15 * size)), int(30 * size))
        
    def _draw_bush(self, surface, x, y, size):
        """Dibuja un arbusto"""
        color = COLORS['grass_dark'] if not self.is_secret else (15, 45, 18)
        r = int(25 * size)
        pygame.draw.circle(surface, color, (x, y), r)
        pygame.draw.circle(surface, color, (x - 15, y + 5), int(r * 0.7))
        pygame.draw.circle(surface, color, (x + 15, y + 5), int(r * 0.7))
        
    def _draw_grass_foreground(self, surface):
        """Dibuja hierba en primer plano"""
        grass_colors = [COLORS['grass_green'], COLORS['grass_light'], COLORS['grass_dark']]
        if self.is_secret:
            grass_colors = [(25, 70, 30), (35, 90, 40), (18, 55, 22)]
            
        for i in range(0, SCREEN_WIDTH, 8):
            height = random.randint(15, 35)
            color = random.choice(grass_colors)
            sway = math.sin((i + pygame.time.get_ticks() / 500) * 0.1) * 3
            points = [
                (i, SCREEN_HEIGHT),
                (i + sway, SCREEN_HEIGHT - height),
                (i + 6, SCREEN_HEIGHT)
            ]
            pygame.draw.polygon(surface, color, points)


class HUD:
    """Interfaz de usuario durante el juego"""
    def __init__(self):
        self.score = 0
        self.lives = 3
        self.ammo = 3
        self.level = 1
        self.ducks_hit = 0
        self.ducks_needed = 10
        self.is_secret = False
        
    def draw(self, surface):
        """Dibuja el HUD"""
        # Panel superior
        panel = pygame.Surface((SCREEN_WIDTH, 55), pygame.SRCALPHA)
        panel.fill((0, 0, 0, 150))
        surface.blit(panel, (0, 0))
        
        font = get_font(24, bold=True)
        small_font = get_font(18)
        
        # Puntuación
        score_text = font.render(f"PUNTOS: {self.score}", True, COLORS['yellow'])
        surface.blit(score_text, (20, 15))
        
        # Nivel
        level_text = font.render(f"{'SECRETO' if self.is_secret else f'NIVEL {self.level}'}", True, 
                                COLORS['purple'] if self.is_secret else COLORS['cyan'])
        surface.blit(level_text, (SCREEN_WIDTH // 2 - level_text.get_width() // 2, 15))
        
        # Patos cazados
        ducks_text = small_font.render(f"Patos: {self.ducks_hit}/{self.ducks_needed}", True, COLORS['white'])
        surface.blit(ducks_text, (SCREEN_WIDTH // 2 - ducks_text.get_width() // 2, 38))
        
        # Vidas (corazones)
        for i in range(self.lives):
            heart_x = SCREEN_WIDTH - 40 - i * 35
            pygame.draw.polygon(surface, COLORS['red'], [
                (heart_x, 25), (heart_x - 10, 15), (heart_x - 10, 22),
                (heart_x, 35), (heart_x + 10, 22), (heart_x + 10, 15)
            ])
            
        # MODIFICACIÓN: Eliminado el conteo de balas, ahora son infinitas
        # Solo se muestra un indicador de munición infinita
        ammo_font = get_font(20)
        ammo_text = ammo_font.render("Munición: ∞", True, COLORS['green'])
        surface.blit(ammo_text, (SCREEN_WIDTH - 150, 38))


class MainMenu:
    """Menú principal del juego"""
    def __init__(self):
        self.options = ['INICIAR JUEGO', 'HISTORIA', 'CONTROLES', 'SALIR']
        self.selected = 0
        self.has_secret_badge = False
        self.title_offset = 0
        
    def update(self):
        self.title_offset = math.sin(pygame.time.get_ticks() / 500) * 5
        
    def draw(self, surface):
        """Dibuja el menú principal"""
        # Fondo con degradado
        for y in range(SCREEN_HEIGHT):
            ratio = y / SCREEN_HEIGHT
            r = int(25 + ratio * 15)
            g = int(35 + ratio * 20)
            b = int(60 + ratio * 30)
            pygame.draw.line(surface, (r, g, b), (0, y), (SCREEN_WIDTH, y))
            
        # Siluetas de árboles
        tree_color = (15, 25, 40)
        for i in range(12):
            x = i * 80
            h = 200 + random.Random(i).randint(-50, 50)
            pygame.draw.polygon(surface, tree_color, [(x, SCREEN_HEIGHT), (x + 40, SCREEN_HEIGHT - h), (x + 80, SCREEN_HEIGHT)])
            
        # Título
        title_font = get_font(72, bold=True)
        title_shadow = title_font.render("DUCK HUNT", True, (0, 0, 0))
        title_text = title_font.render("DUCK HUNT", True, COLORS['orange'])
        
        title_x = SCREEN_WIDTH // 2 - title_text.get_width() // 2
        title_y = 80 + self.title_offset
        
        surface.blit(title_shadow, (title_x + 4, title_y + 4))
        surface.blit(title_text, (title_x, title_y))
        
        # Subtítulo
        subtitle_font = get_font(28)
        subtitle = subtitle_font.render("LA ÚLTIMA CACERÍA", True, COLORS['cyan'])
        surface.blit(subtitle, (SCREEN_WIDTH // 2 - subtitle.get_width() // 2, 160))
        
        # Opciones del menú
        menu_y = 260
        for i, option in enumerate(self.options):
            is_selected = i == self.selected
            
            # Caja del botón
            btn_width = 300
            btn_height = 50
            btn_x = SCREEN_WIDTH // 2 - btn_width // 2
            btn_y = menu_y + i * 70
            
            btn_color = COLORS['blue'] if is_selected else COLORS['blue_dark']
            border_color = COLORS['cyan'] if is_selected else COLORS['gray']
            
            pygame.draw.rect(surface, btn_color, (btn_x, btn_y, btn_width, btn_height), border_radius=10)
            pygame.draw.rect(surface, border_color, (btn_x, btn_y, btn_width, btn_height), 3, border_radius=10)
            
            # Texto de la opción
            opt_font = get_font(26, bold=is_selected)
            text_color = COLORS['white'] if is_selected else COLORS['gray_light']
            opt_text = opt_font.render(option, True, text_color)
            surface.blit(opt_text, (SCREEN_WIDTH // 2 - opt_text.get_width() // 2, btn_y + 12))
            
            # Flecha indicadora
            if is_selected:
                arrow_x = btn_x - 30
                pygame.draw.polygon(surface, COLORS['yellow'], [
                    (arrow_x, btn_y + btn_height // 2),
                    (arrow_x - 15, btn_y + btn_height // 2 - 10),
                    (arrow_x - 15, btn_y + btn_height // 2 + 10)
                ])
                
        # Insignia de nivel secreto
        if self.has_secret_badge:
            badge_x = SCREEN_WIDTH - 100
            badge_y = 80
            
            # Estrella dorada
            points = []
            for i in range(5):
                angle = i * 72 - 90
                outer_x = badge_x + 35 * math.cos(math.radians(angle))
                outer_y = badge_y + 35 * math.sin(math.radians(angle))
                points.append((outer_x, outer_y))
                
                inner_angle = angle + 36
                inner_x = badge_x + 15 * math.cos(math.radians(inner_angle))
                inner_y = badge_y + 15 * math.sin(math.radians(inner_angle))
                points.append((inner_x, inner_y))
                
            pygame.draw.polygon(surface, COLORS['gold'], points)
            pygame.draw.polygon(surface, COLORS['orange'], points, 2)
            
            badge_font = get_font(12, bold=True)
            badge_text = badge_font.render("MAESTRO", True, COLORS['gold'])
            surface.blit(badge_text, (badge_x - badge_text.get_width() // 2, badge_y + 45))
            
        # Instrucciones
        hint_font = get_font(16)
        hint = hint_font.render("Usa las flechas y ENTER para seleccionar", True, COLORS['gray'])
        surface.blit(hint, (SCREEN_WIDTH // 2 - hint.get_width() // 2, SCREEN_HEIGHT - 40))
        
        # Perro decorativo
        self._draw_menu_dog(surface)
        
    def _draw_menu_dog(self, surface):
        """Dibuja al perro en el menú"""
        x, y = 120, SCREEN_HEIGHT - 150
        
        # Cuerpo
        pygame.draw.ellipse(surface, COLORS['brown'], (x - 30, y, 60, 45))
        
        # Cabeza
        pygame.draw.polygon(surface, COLORS['brown'], [(x - 20, y - 5), (x, y - 40), (x + 20, y - 5)])
        
        # Orejas puntiagudas
        pygame.draw.polygon(surface, COLORS['brown'], [(x - 15, y - 35), (x - 25, y - 60), (x - 5, y - 38)])
        pygame.draw.polygon(surface, COLORS['brown'], [(x + 15, y - 35), (x + 25, y - 60), (x + 5, y - 38)])
        
        # Ojos ámbar
        pygame.draw.circle(surface, COLORS['amber'], (x - 8, y - 22), 5)
        pygame.draw.circle(surface, COLORS['amber'], (x + 8, y - 22), 5)
        pygame.draw.circle(surface, COLORS['black'], (x - 7, y - 22), 2)
        pygame.draw.circle(surface, COLORS['black'], (x + 9, y - 22), 2)
        
        # Hocico
        pygame.draw.ellipse(surface, COLORS['tan'], (x - 8, y - 15, 16, 12))
        pygame.draw.ellipse(surface, COLORS['black'], (x - 3, y - 13, 6, 5))
        
        # Collar con pinchos
        pygame.draw.rect(surface, COLORS['black'], (x - 12, y - 5, 24, 8))
        for i in range(3):
            spike_x = x - 8 + i * 8
            pygame.draw.polygon(surface, COLORS['silver'], [(spike_x, y - 5), (spike_x + 4, y - 12), (spike_x + 8, y - 5)])


class StoryScreen:
    """Pantalla de historia"""
    def __init__(self):
        self.scroll = 0
        self.max_scroll = 400
        
    def draw(self, surface):
        """Dibuja la pantalla de historia"""
        # Fondo oscuro
        surface.fill((20, 25, 40))
        
        # Título
        title_font = get_font(36, bold=True)
        title = title_font.render("LA ÚLTIMA CACERÍA", True, COLORS['orange'])
        surface.blit(title, (SCREEN_WIDTH // 2 - title.get_width() // 2, 30))
        
        # Historia
        story_lines = [
            "",
            "AÑO 2045",
            "",
            "La Reserva Natural 'El Refugio' era el último",
            "santuario de vida silvestre en un mundo",
            "dominado por megacorporaciones tecnológicas.",
            "",
            "La corporación NEXUS, en su ambición por",
            "controlarlo todo, liberó aves biomecánicas",
            "diseñadas como drones de vigilancia.",
            "",
            "Pero algo salió mal...",
            "",
            "Un virus corrupto transformó a estas criaturas",
            "en depredadores letales que amenazan con",
            "destruir el delicado ecosistema del refugio.",
            "",
            "Tú eres MAYA, la última guardabosques,",
            "una veterana de las Guerras Ecológicas.",
            "",
            "Tu compañero es FANG, un perro de caza cyborg",
            "con instintos letales y sed de batalla.",
            "",
            "Juntos deben eliminar la amenaza mecánica",
            "y enfrentar al ALPHA NEXUS, el prototipo",
            "original que controla a todas las aves.",
            "",
            "El destino del último refugio natural",
            "está en tus manos...",
        ]
        
        story_font = get_font(20)
        y_offset = 100 - self.scroll
        
        for line in story_lines:
            if 70 < y_offset < SCREEN_HEIGHT - 80:
                text = story_font.render(line, True, COLORS['white'])
                surface.blit(text, (SCREEN_WIDTH // 2 - text.get_width() // 2, y_offset))
            y_offset += 28
            
        # Instrucciones
        hint_font = get_font(18)
        hint = hint_font.render("Usa flechas ARRIBA/ABAJO para scroll | ENTER para volver", True, COLORS['gray'])
        surface.blit(hint, (SCREEN_WIDTH // 2 - hint.get_width() // 2, SCREEN_HEIGHT - 35))


class ControlsScreen:
    """Pantalla de controles"""
    def draw(self, surface):
        """Dibuja la pantalla de controles"""
        surface.fill((20, 25, 40))
        
        title_font = get_font(36, bold=True)
        title = title_font.render("CONTROLES", True, COLORS['cyan'])
        surface.blit(title, (SCREEN_WIDTH // 2 - title.get_width() // 2, 40))
        
        controls = [
            ("MOUSE", "Mover la mira"),
            ("CLICK IZQUIERDO", "Disparar"),
            ("G", "Activar Modo Berserker"),
            ("ENTER", "Confirmar / Continuar"),
            ("ESC", "Pausar el juego"),
        ]
        
        font = get_font(24)
        y = 140
        
        for key, action in controls:
            # Tecla
            key_text = font.render(key, True, COLORS['yellow'])
            surface.blit(key_text, (200, y))
            
            # Acción
            action_text = font.render(action, True, COLORS['white'])
            surface.blit(action_text, (450, y))
            
            y += 50
            
        # Sección de modo berserker
        berserker_font = get_font(20)
        pygame.draw.rect(surface, COLORS['red_dark'], (100, y + 30, SCREEN_WIDTH - 200, 100), border_radius=10)
        pygame.draw.rect(surface, COLORS['red'], (100, y + 30, SCREEN_WIDTH - 200, 100), 3, border_radius=10)
        
        b_title = font.render("MODO BERSERKER", True, COLORS['red'])
        surface.blit(b_title, (SCREEN_WIDTH // 2 - b_title.get_width() // 2, y + 45))
        
        b_desc = berserker_font.render("Elimina patos para cargar la barra. Cuando esté llena,", True, COLORS['white'])
        surface.blit(b_desc, (SCREEN_WIDTH // 2 - b_desc.get_width() // 2, y + 80))
        b_desc2 = berserker_font.render("presiona G para mira más grande y movimiento más rápido!", True, COLORS['white'])
        surface.blit(b_desc2, (SCREEN_WIDTH // 2 - b_desc2.get_width() // 2, y + 105))
        
        # Instrucciones
        hint_font = get_font(18)
        hint = hint_font.render("Presiona ENTER para volver", True, COLORS['gray'])
        surface.blit(hint, (SCREEN_WIDTH // 2 - hint.get_width() // 2, SCREEN_HEIGHT - 40))


class LevelIntro:
    """Introducción de nivel"""
    def __init__(self, level, is_boss=False):
        self.level = level
        self.is_boss = is_boss
        self.timer = 150
        self.alpha = 255
        
        self.level_names = {
            1: "El Pantano del Amanecer",
            2: "El Bosque Crepuscular", 
            3: "Las Montañas del Ocaso",
            4: "El Núcleo Corrupto"
        }
        
        self.level_descriptions = {
            1: "Las primeras aves infectadas merodean aquí...",
            2: "La infección se propaga. Las aves son más agresivas.",
            3: "El corazón de la corrupción está cerca...",
            4: "Enfrenta al ALPHA NEXUS. El fin está aquí."
        }
        
    def update(self):
        self.timer -= 1
        if self.timer < 30:
            self.alpha = int(255 * (self.timer / 30))
            
    def draw(self, surface):
        if self.timer <= 0:
            return
            
        overlay = pygame.Surface((SCREEN_WIDTH, SCREEN_HEIGHT), pygame.SRCALPHA)
        overlay.fill((0, 0, 0, min(180, self.alpha)))
        surface.blit(overlay, (0, 0))
        
        font = get_font(48, bold=True)
        small_font = get_font(24)
        
        level_text = font.render(f"NIVEL {self.level}", True, COLORS['orange'])
        name = self.level_names.get(self.level, "???")
        name_text = small_font.render(name, True, COLORS['white'])
        
        desc = self.level_descriptions.get(self.level, "")
        desc_text = small_font.render(desc, True, COLORS['gray_light'])
        
        # Aplicar alpha
        level_surface = pygame.Surface(level_text.get_size(), pygame.SRCALPHA)
        level_surface.blit(level_text, (0, 0))
        level_surface.set_alpha(self.alpha)
        
        name_surface = pygame.Surface(name_text.get_size(), pygame.SRCALPHA)
        name_surface.blit(name_text, (0, 0))
        name_surface.set_alpha(self.alpha)
        
        desc_surface = pygame.Surface(desc_text.get_size(), pygame.SRCALPHA)
        desc_surface.blit(desc_text, (0, 0))
        desc_surface.set_alpha(self.alpha)
        
        surface.blit(level_surface, (SCREEN_WIDTH // 2 - level_text.get_width() // 2, SCREEN_HEIGHT // 2 - 80))
        surface.blit(name_surface, (SCREEN_WIDTH // 2 - name_text.get_width() // 2, SCREEN_HEIGHT // 2 - 10))
        surface.blit(desc_surface, (SCREEN_WIDTH // 2 - desc_text.get_width() // 2, SCREEN_HEIGHT // 2 + 40))
        
        # Aviso de jefe en nivel 4
        if self.level == 4:
            warning_font = get_font(20, bold=True)
            warning = warning_font.render("¡ALERTA: JEFE FINAL!", True, COLORS['red'])
            warning_surface = pygame.Surface(warning.get_size(), pygame.SRCALPHA)
            warning_surface.blit(warning, (0, 0))
            warning_surface.set_alpha(self.alpha)
            surface.blit(warning_surface, (SCREEN_WIDTH // 2 - warning.get_width() // 2, SCREEN_HEIGHT // 2 + 90))


class GameState:
    """Estados del juego"""
    MENU = 'menu'
    STORY = 'story'
    CONTROLS = 'controls'
    PLAYING = 'playing'
    PAUSED = 'paused'
    LEVEL_COMPLETE = 'level_complete'
    GAME_OVER = 'game_over'
    VICTORY = 'victory'
    SECRET_LEVEL = 'secret_level'
    SECRET_VICTORY = 'secret_victory'
    BOSS_FIGHT = 'boss_fight'


class Game:
    """Clase principal del juego"""
    def __init__(self):
        self.clock = pygame.time.Clock()
        self.running = True
        
        self.menu = MainMenu()
        self.story_screen = StoryScreen()
        self.controls_screen = ControlsScreen()
        self.level_intro = None
        
        self.state = GameState.MENU
        
        self.level = 1
        self.max_level = 4
        self.reset_game()
        
        music_manager.play('menu')
        
        self.particles = []
        
        self.secret_code = ['d', 'u', 'c', 'k']
        self.secret_input = []
        self.secret_unlocked = False
        self.has_secret_badge = False
        
        # Tiempo entre disparos (para evitar disparos demasiado rápidos)
        self.shoot_cooldown = 0
        
    def reset_game(self, is_secret=False):
        """Reinicia el juego"""
        self.is_secret_level = is_secret
        self.level = 1
        self.crosshair = Crosshair()
        self.dog = Dog()
        self.hud = HUD()
        self.hud.is_secret = is_secret
        self.background = Background(self.level, is_secret)
        self.ducks = []
        self.boss = None
        self.spawn_timer = 0
        self.total_ducks_spawned = 0
        self.particles = []
        self.level_complete_timer = 0
        self.shoot_cooldown = 0
        
        # MODIFICACIÓN: En nivel secreto, activar berserker automáticamente
        if is_secret:
            self.dog.berserker_active = True
            self.dog.berserker_timer = self.dog.berserker_duration
        
        self._setup_level(is_secret)
        
    def _setup_level(self, is_secret=False):
        """Configura los parámetros del nivel actual"""
        if is_secret:
            config = {'ducks_needed': 20, 'spawn_rate': 25, 'max_ducks': 5, 'total_ducks': 25}
        else:
            level_config = {
                1: {'ducks_needed': 5, 'spawn_rate': 90, 'max_ducks': 2, 'total_ducks': 8},
                2: {'ducks_needed': 7, 'spawn_rate': 70, 'max_ducks': 3, 'total_ducks': 12},
                3: {'ducks_needed': 10, 'spawn_rate': 55, 'max_ducks': 3, 'total_ducks': 15},
                4: {'ducks_needed': 8, 'spawn_rate': 60, 'max_ducks': 3, 'total_ducks': 12, 'has_boss': True},
            }
            config = level_config.get(self.level, level_config[1])
        
        self.hud.level = self.level
        self.hud.ducks_needed = config['ducks_needed']
        self.hud.ducks_hit = 0
        # MODIFICACIÓN: Balas infinitas
        self.hud.ammo = float('inf')
        self.hud.is_secret = is_secret
        self.spawn_rate = config['spawn_rate']
        self.max_ducks_on_screen = config['max_ducks']
        self.total_ducks_to_spawn = config['total_ducks']
        self.total_ducks_spawned = 0
        self.background = Background(self.level, is_secret)
        self.ducks = []
        self.boss = None
        self.level_intro = LevelIntro(self.level)
        
        # Crear jefe en nivel 4
        if config.get('has_boss', False):
            self.boss = Duck(self.level, is_boss=True)
            self.hud.ducks_needed += 1  # +1 por el jefe
            
    def spawn_duck(self):
        """Genera un nuevo pato"""
        if len(self.ducks) < self.max_ducks_on_screen and self.total_ducks_spawned < self.total_ducks_to_spawn:
            self.ducks.append(Duck(self.level, self.is_secret_level))
            self.total_ducks_spawned += 1
            
    def shoot(self):
        """Dispara en la posición actual de la mira"""
        if self.shoot_cooldown > 0:
            return
            
        # MODIFICACIÓN: No se reduce la munición (balas infinitas)
        self.crosshair.shoot()  # Activar animación de disparo
        self.shoot_cooldown = 10  # Pequeño cooldown entre disparos
        
        berserker = self.dog.berserker_active
        
        # Partículas de disparo
        for _ in range(12):
            self.particles.append(Particle(
                self.crosshair.x, self.crosshair.y,
                COLORS['yellow'], lifetime=15
            ))
        
        # Verificar impacto en patos normales
        for duck in self.ducks:
            if not duck.is_hit and self.crosshair.check_collision(duck, berserker):
                duck.is_hit = True
                points = 200 if self.is_secret_level else 100 * self.level
                self.hud.score += points
                self.hud.ducks_hit += 1
                self.dog.celebrate(duck.x, duck.duck_type)
                self.dog.add_berserker_charge(15)
                
                # Partículas de impacto
                for _ in range(15):
                    self.particles.append(Particle(
                        duck.x, duck.y,
                        random.choice([COLORS['white'], COLORS['red'], COLORS['yellow']]),
                        lifetime=35
                    ))
                break
                
        # Verificar impacto en jefe
        if self.boss and self.boss.visible and not self.boss.is_hit:
            if self.crosshair.check_collision(self.boss, berserker):
                self.boss.health -= (2 if berserker else 1)
                self.hud.score += 50
                self.dog.add_berserker_charge(10)
                
                # Partículas
                for _ in range(20):
                    self.particles.append(Particle(
                        self.boss.x, self.boss.y,
                        random.choice([COLORS['purple'], COLORS['red'], COLORS['orange']]),
                        lifetime=40
                    ))
                    
                if self.boss.health <= 0:
                    self.boss.is_hit = True
                    self.hud.score += 500
                    self.hud.ducks_hit += 1
                    self.dog.celebrate(self.boss.x, 'boss')
                    
    def check_secret_code(self, key_name):
        """Verifica si se está ingresando el código secreto"""
        try:
            keys = pygame.key.get_pressed()
            if keys[pygame.K_LSHIFT] or keys[pygame.K_RSHIFT]:
                if key_name in ['d', 'u', 'c', 'k']:
                    self.secret_input.append(key_name)
                    if len(self.secret_input) > 4:
                        self.secret_input.pop(0)
                        
                    if self.secret_input == self.secret_code:
                        self.secret_unlocked = True
                        self.reset_game(is_secret=True)
                        self.state = GameState.SECRET_LEVEL
                        self.level_intro = LevelIntro(0)
                        music_manager.play('secret')
                        self.secret_input = []
                        return True
            else:
                self.secret_input = []
        except Exception as e:
            print(f"Error en código secreto: {e}")
            self.secret_input = []
        return False
    
        
    def update(self):
        """Actualiza el estado del juego"""
        # Actualizar cooldown de disparo
        if self.shoot_cooldown > 0:
            self.shoot_cooldown -= 1
            
        if self.state == GameState.MENU:
            self.menu.update()
            
        elif self.state == GameState.STORY:
            pass
            
        elif self.state in [GameState.PLAYING, GameState.SECRET_LEVEL]:
            if self.level_intro and self.level_intro.timer > 0:
                self.level_intro.update()
                return
                
            # Actualizar mira con mouse
            self.crosshair.update()
            self.dog.update()
            
            # Actualizar patos
            for duck in self.ducks[:]:
                if not duck.update():
                    self.ducks.remove(duck)
                    if duck.escaped and not duck.is_hit:
                        self.dog.laugh()
                        self.hud.lives -= 1
                        if self.hud.lives <= 0:
                            self.state = GameState.GAME_OVER
                            music_manager.play('gameover', loops=0)
                            return
                            
            # Actualizar jefe
            if self.boss:
                if not self.boss.update():
                    if self.boss.is_hit:
                        self.boss = None  # Jefe derrotado
                        
            # Spawn de patos
            self.spawn_timer += 1
            if self.spawn_timer >= self.spawn_rate:
                self.spawn_timer = 0
                self.spawn_duck()
                
            # MODIFICACIÓN: No hay recarga de munición ya que es infinita
            # Solo verificamos victoria cuando se cumplen condiciones
            
            # Verificar victoria
            if self.hud.ducks_hit >= self.hud.ducks_needed:
                if not self.boss or self.boss.is_hit:
                    self._handle_level_complete()
                    
            # Actualizar partículas
            for particle in self.particles[:]:
                if not particle.update():
                    self.particles.remove(particle)
                    
    def _handle_level_complete(self):
        """Maneja la completación de nivel"""
        if self.is_secret_level:
            self.state = GameState.SECRET_VICTORY
            self.has_secret_badge = True
            self.menu.has_secret_badge = True
            music_manager.play('victory', loops=0)
        elif self.level >= self.max_level:
            self.state = GameState.VICTORY
            music_manager.play('victory', loops=0)
        else:
            self.state = GameState.LEVEL_COMPLETE
            music_manager.stop()
            
    def handle_events(self):
        """Maneja los eventos de entrada"""
        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                return False
                
            if self.state == GameState.MENU and event.type == pygame.KEYDOWN:
                try:
                    key_name = pygame.key.name(event.key)
                    if self.check_secret_code(key_name):
                        continue
                except:
                    pass
                    
                if event.key == pygame.K_UP:
                    self.menu.selected = (self.menu.selected - 1) % len(self.menu.options)
                elif event.key == pygame.K_DOWN:
                    self.menu.selected = (self.menu.selected + 1) % len(self.menu.options)
                elif event.key == pygame.K_RETURN:
                    selected = self.menu.options[self.menu.selected]
                    if selected == 'INICIAR JUEGO':
                        self.reset_game()
                        self.state = GameState.PLAYING
                        self.level_intro = LevelIntro(1)
                        music_manager.play('game')
                    elif selected == 'HISTORIA':
                        self.state = GameState.STORY
                        self.story_screen.scroll = 0
                    elif selected == 'CONTROLES':
                        self.state = GameState.CONTROLS
                    elif selected == 'SALIR':
                        return False
                        
            elif self.state == GameState.STORY:
                if event.type == pygame.KEYDOWN:
                    if event.key == pygame.K_RETURN or event.key == pygame.K_ESCAPE:
                        self.state = GameState.MENU
                    elif event.key == pygame.K_UP:
                        self.story_screen.scroll = max(0, self.story_screen.scroll - 30)
                    elif event.key == pygame.K_DOWN:
                        self.story_screen.scroll = min(self.story_screen.max_scroll, self.story_screen.scroll + 30)
                        
            elif self.state == GameState.CONTROLS:
                if event.type == pygame.KEYDOWN:
                    if event.key == pygame.K_RETURN or event.key == pygame.K_ESCAPE:
                        self.state = GameState.MENU
                        
            elif self.state in [GameState.PLAYING, GameState.SECRET_LEVEL]:
                if event.type == pygame.MOUSEBUTTONDOWN:
                    if event.button == 1:  # Clic izquierdo
                        self.shoot()
                elif event.type == pygame.KEYDOWN:
                    if event.key == pygame.K_g:
                        if self.dog.activate_berserker():
                            # Efectos de activación
                            for _ in range(30):
                                self.particles.append(Particle(
                                    self.dog.x, self.dog.y - 30,
                                    COLORS['red'], lifetime=45
                                ))
                    elif event.key == pygame.K_ESCAPE:
                        self.state = GameState.PAUSED
                        music_manager.pause()
                        
            elif self.state == GameState.PAUSED:
                if event.type == pygame.KEYDOWN:
                    if event.key == pygame.K_ESCAPE or event.key == pygame.K_RETURN:
                        self.state = GameState.PLAYING if not self.is_secret_level else GameState.SECRET_LEVEL
                        music_manager.unpause()
                    elif event.key == pygame.K_q:
                        self.state = GameState.MENU
                        music_manager.play('menu')
                        
            elif self.state == GameState.LEVEL_COMPLETE:
                if event.type == pygame.KEYDOWN:
                    if event.key == pygame.K_RETURN or event.key == pygame.K_SPACE:
                        self.level += 1
                        self._setup_level()
                        self.state = GameState.PLAYING
                        if self.level == 4:
                            music_manager.play('boss')
                        else:
                            music_manager.play('game')
                            
            elif self.state in [GameState.GAME_OVER, GameState.VICTORY, GameState.SECRET_VICTORY]:
                if event.type == pygame.KEYDOWN:
                    if event.key == pygame.K_RETURN or event.key == pygame.K_SPACE:
                        self.state = GameState.MENU
                        music_manager.play('menu')
                    elif event.key == pygame.K_r:
                        self.reset_game(self.is_secret_level)
                        self.state = GameState.SECRET_LEVEL if self.is_secret_level else GameState.PLAYING
                        music_manager.play('secret' if self.is_secret_level else 'game')
                        
        return True
        
    def draw(self):
        """Dibuja el estado actual del juego"""
        if self.state == GameState.MENU:
            self.menu.draw(screen)
            
        elif self.state == GameState.STORY:
            self.story_screen.draw(screen)
            
        elif self.state == GameState.CONTROLS:
            self.controls_screen.draw(screen)
            
        elif self.state == GameState.LEVEL_COMPLETE:
            self.background.draw(screen)
            
            overlay = pygame.Surface((SCREEN_WIDTH, SCREEN_HEIGHT), pygame.SRCALPHA)
            overlay.fill((0, 0, 0, 150))
            screen.blit(overlay, (0, 0))
            
            panel_rect = pygame.Rect(SCREEN_WIDTH // 2 - 250, SCREEN_HEIGHT // 2 - 150, 500, 300)
            pygame.draw.rect(screen, COLORS['blue_dark'], panel_rect, border_radius=20)
            pygame.draw.rect(screen, COLORS['green'], panel_rect, 4, border_radius=20)
            
            font = get_font(48, bold=True)
            complete_text = font.render("NIVEL COMPLETADO!", True, COLORS['green'])
            screen.blit(complete_text, (SCREEN_WIDTH // 2 - complete_text.get_width() // 2, 
                                       SCREEN_HEIGHT // 2 - 120))
            
            score_font = get_font(32)
            score_text = score_font.render(f"Puntuacion: {self.hud.score}", True, COLORS['yellow'])
            screen.blit(score_text, (SCREEN_WIDTH // 2 - score_text.get_width() // 2, 
                                    SCREEN_HEIGHT // 2 - 30))
            
            small_font = get_font(24)
            next_text = small_font.render("Presiona ENTER para continuar", True, COLORS['white'])
            screen.blit(next_text, (SCREEN_WIDTH // 2 - next_text.get_width() // 2, 
                                   SCREEN_HEIGHT // 2 + 80))
            
        elif self.state in [GameState.PLAYING, GameState.SECRET_LEVEL]:
            self.background.draw(screen)
            
            if self.level_intro and self.level_intro.timer > 0:
                self.level_intro.draw(screen)
            else:
                for duck in self.ducks:
                    duck.draw(screen)
                    
                if self.boss:
                    self.boss.draw(screen)
                
                for particle in self.particles:
                    particle.draw(screen)
                    
                self.dog.draw(screen)
                self.crosshair.draw(screen, self.dog.berserker_active)
                self.hud.draw(screen)
            
        elif self.state == GameState.PAUSED:
            self.background.draw(screen)
            for duck in self.ducks:
                duck.draw(screen)
            if self.boss:
                self.boss.draw(screen)
            self.dog.draw(screen)
            self.crosshair.draw(screen)
            self.hud.draw(screen)
            
            overlay = pygame.Surface((SCREEN_WIDTH, SCREEN_HEIGHT), pygame.SRCALPHA)
            overlay.fill((0, 0, 0, 150))
            screen.blit(overlay, (0, 0))
            
            panel_rect = pygame.Rect(SCREEN_WIDTH // 2 - 200, SCREEN_HEIGHT // 2 - 100, 400, 200)
            pygame.draw.rect(screen, COLORS['blue_dark'], panel_rect, border_radius=20)
            pygame.draw.rect(screen, COLORS['white'], panel_rect, 3, border_radius=20)
            
            font = get_font(48, bold=True)
            pause_text = font.render("PAUSA", True, COLORS['orange'])
            screen.blit(pause_text, (SCREEN_WIDTH // 2 - pause_text.get_width() // 2, 
                                    SCREEN_HEIGHT // 2 - 80))
            
            small_font = get_font(22)
            resume_text = small_font.render("ENTER - Continuar", True, COLORS['white'])
            screen.blit(resume_text, (SCREEN_WIDTH // 2 - resume_text.get_width() // 2, 
                                     SCREEN_HEIGHT // 2))
            quit_text = small_font.render("Q - Volver al menu", True, COLORS['white'])
            screen.blit(quit_text, (SCREEN_WIDTH // 2 - quit_text.get_width() // 2, 
                                   SCREEN_HEIGHT // 2 + 35))
            
        elif self.state == GameState.GAME_OVER:
            self.background.draw(screen)
            
            overlay = pygame.Surface((SCREEN_WIDTH, SCREEN_HEIGHT), pygame.SRCALPHA)
            overlay.fill((0, 0, 0, 180))
            screen.blit(overlay, (0, 0))
            
            panel_rect = pygame.Rect(SCREEN_WIDTH // 2 - 250, SCREEN_HEIGHT // 2 - 150, 500, 300)
            pygame.draw.rect(screen, COLORS['red_dark'], panel_rect, border_radius=20)
            pygame.draw.rect(screen, COLORS['red'], panel_rect, 4, border_radius=20)
            
            font = get_font(56, bold=True)
            game_over_text = font.render("GAME OVER", True, COLORS['red'])
            screen.blit(game_over_text, (SCREEN_WIDTH // 2 - game_over_text.get_width() // 2, 
                                        SCREEN_HEIGHT // 2 - 120))
            
            score_font = get_font(32)
            score_text = score_font.render(f"Puntuacion Final: {self.hud.score}", True, COLORS['yellow'])
            screen.blit(score_text, (SCREEN_WIDTH // 2 - score_text.get_width() // 2, 
                                    SCREEN_HEIGHT // 2 - 30))
            
            small_font = get_font(22)
            menu_text = small_font.render("ENTER - Menu Principal", True, COLORS['white'])
            screen.blit(menu_text, (SCREEN_WIDTH // 2 - menu_text.get_width() // 2, 
                                   SCREEN_HEIGHT // 2 + 50))
            retry_text = small_font.render("R - Reintentar", True, COLORS['white'])
            screen.blit(retry_text, (SCREEN_WIDTH // 2 - retry_text.get_width() // 2, 
                                    SCREEN_HEIGHT // 2 + 85))
            
        elif self.state == GameState.VICTORY:
            self._draw_victory_screen(screen, "VICTORIA!", "Has salvado El Refugio!")
            
        elif self.state == GameState.SECRET_VICTORY:
            self._draw_victory_screen(screen, "MAESTRO CAZADOR!", "Has completado el nivel secreto!", is_secret=True)
            
        pygame.display.flip()
        
    def _draw_victory_screen(self, surface, title, subtitle, is_secret=False):
        """Dibuja pantalla de victoria"""
        self.background.draw(surface)
        
        overlay = pygame.Surface((SCREEN_WIDTH, SCREEN_HEIGHT), pygame.SRCALPHA)
        overlay.fill((0, 0, 0, 150))
        surface.blit(overlay, (0, 0))
        
        panel_color = COLORS['purple'] if is_secret else COLORS['green_dark']
        border_color = COLORS['gold'] if is_secret else COLORS['green']
        
        panel_rect = pygame.Rect(SCREEN_WIDTH // 2 - 280, SCREEN_HEIGHT // 2 - 180, 560, 360)
        pygame.draw.rect(surface, panel_color, panel_rect, border_radius=20)
        pygame.draw.rect(surface, border_color, panel_rect, 4, border_radius=20)
        
        font = get_font(52, bold=True)
        title_text = font.render(title, True, COLORS['gold'] if is_secret else COLORS['yellow'])
        surface.blit(title_text, (SCREEN_WIDTH // 2 - title_text.get_width() // 2, 
                                 SCREEN_HEIGHT // 2 - 150))
        
        sub_font = get_font(28)
        sub_text = sub_font.render(subtitle, True, COLORS['white'])
        surface.blit(sub_text, (SCREEN_WIDTH // 2 - sub_text.get_width() // 2, 
                               SCREEN_HEIGHT // 2 - 80))
        
        score_font = get_font(36)
        score_text = score_font.render(f"Puntuacion: {self.hud.score}", True, COLORS['yellow'])
        surface.blit(score_text, (SCREEN_WIDTH // 2 - score_text.get_width() // 2, 
                                 SCREEN_HEIGHT // 2 - 20))
        
        # Estrella decorativa
        if is_secret:
            star_x = SCREEN_WIDTH // 2
            star_y = SCREEN_HEIGHT // 2 + 60
            points = []
            for i in range(5):
                angle = i * 72 - 90
                outer_x = star_x + 40 * math.cos(math.radians(angle))
                outer_y = star_y + 40 * math.sin(math.radians(angle))
                points.append((outer_x, outer_y))
                inner_angle = angle + 36
                inner_x = star_x + 18 * math.cos(math.radians(inner_angle))
                inner_y = star_y + 18 * math.sin(math.radians(inner_angle))
                points.append((inner_x, inner_y))
            pygame.draw.polygon(surface, COLORS['gold'], points)
        
        small_font = get_font(22)
        menu_text = small_font.render("ENTER - Menu Principal", True, COLORS['white'])
        surface.blit(menu_text, (SCREEN_WIDTH // 2 - menu_text.get_width() // 2, 
                                SCREEN_HEIGHT // 2 + 120))
        retry_text = small_font.render("R - Jugar de nuevo", True, COLORS['white'])
        surface.blit(retry_text, (SCREEN_WIDTH // 2 - retry_text.get_width() // 2, 
                                 SCREEN_HEIGHT // 2 + 155))
        
    def run(self):
        """Bucle principal del juego"""
        while self.running:
            if not self.handle_events():
                self.running = False
                break
                
            self.update()
            self.draw()
            self.clock.tick(60)
            
        pygame.quit()
        sys.exit()


# Punto de entrada
if __name__ == "__main__":
    game = Game()
    game.run()
