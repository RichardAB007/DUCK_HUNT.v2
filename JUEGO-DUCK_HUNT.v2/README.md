
# DUCK HUNT: LA ULTIMA CACERIA

## Informacion del Proyecto

| Aspecto | Descripcion |
|---------|-------------|
| **Nombre** | Duck Hunt: La Ultima Caceria |
| **Paradigma** | Programacion Orientada a Objetos (POO) |
| **Lenguaje** | Python 3.12 |
| **Libreria Grafica** | Pygame |

---
## Capturas del juego en funcionamiento
![App Screenshot](assets/menu.png)
![App Screenshot](assets/historia.png)
![App Screenshot](assets/controles.png)
![App Screenshot](assets/juego.png)

## Estructura del Codigo (POO)

El juego esta desarrollado utilizando **Programacion Orientada a Objetos**, organizando la logica en las siguientes clases:

### Clases Principales

| Clase | Responsabilidad |
|-------|-----------------|
| `Game` | Controlador principal del juego. Maneja estados, bucle principal y coordinacion entre objetos |
| `Duck` | Representa a los patos/aves mecanicas. Controla movimiento, animacion, tipos y colisiones |
| `Dog` | Representa al perro FANG. Maneja estados (idle, celebrar, reir) y sistema berserker |
| `Crosshair` | Mira del jugador. Controla posicion, movimiento y deteccion de colisiones |
| `Background` | Renderiza los escenarios (cielo, montanas, arboles, lago) segun el nivel |
| `HUD` | Interfaz de usuario. Muestra puntaje, vidas, municion y progreso |

### Clases de Soporte

| Clase | Responsabilidad |
|-------|-----------------|
| `MusicManager` | Gestiona la reproduccion de musica (menu, juego, victoria, derrota) |
| `Particle` | Sistema de particulas para efectos visuales (disparos, impactos) |
| `MainMenu` | Pantalla del menu principal con opciones de navegacion |
| `StoryScreen` | Pantalla que muestra la narrativa del juego |
| `ControlsScreen` | Pantalla de ayuda con los controles |
| `LevelIntro` | Animacion de introduccion entre niveles |
| `GameState` | Enumeracion de los estados posibles del juego |

---

## Logica Principal del Juego

### 1. Bucle Principal (`Game.run`)

```
mientras el juego este corriendo:
    1. Procesar eventos (teclado, cierre de ventana)
    2. Actualizar estado segun GameState actual
    3. Renderizar graficos
    4. Controlar FPS (60 frames por segundo)
```

### 2. Sistema de Estados (`GameState`)

El juego utiliza una maquina de estados finitos para controlar el flujo:

```
MENU -> PLAYING -> LEVEL_COMPLETE -> PLAYING (siguiente nivel) -> VICTORY
                -> GAME_OVER (si pierde todas las vidas)
                -> PAUSED (ESC)
```

Estados disponibles:
- `MENU`: Pantalla principal
- `STORY`: Historia del juego
- `CONTROLS`: Pantalla de controles
- `PLAYING`: Jugando nivel normal
- `PAUSED`: Juego pausado
- `LEVEL_COMPLETE`: Nivel completado
- `GAME_OVER`: Fin del juego (derrota)
- `VICTORY`: Juego completado (victoria)
- `SECRET_LEVEL`: Nivel secreto activo
- `SECRET_VICTORY`: Nivel secreto completado
- `BOSS_FIGHT`: Combate contra jefe final

### 3. Generacion de Patos (`spawn_duck`)

```python
def spawn_duck(self):
    si cantidad_patos_en_pantalla < maximo_permitido Y patos_generados < total_nivel:
        crear nuevo Duck(nivel_actual, es_secreto)
        agregar a lista de patos
        incrementar contador de generados
```

### 4. Sistema de Disparo (`shoot`)

```python
def shoot(self):
    si municion > 0:
        reducir municion
        crear particulas de disparo
        
        para cada pato en pantalla:
            si mira colisiona con pato Y pato no esta golpeado:
                marcar pato como golpeado
                sumar puntos al score
                incrementar patos cazados
                perro celebra
                cargar barra berserker
                crear particulas de impacto
                salir del bucle
```

### 5. Deteccion de Colisiones (`Crosshair.check_collision`)

```python
def check_collision(self, duck, berserker_active):
    si pato no es visible:
        retornar False
    
    bonus_hitbox = 15 si berserker_active sino 0
    distancia = calcular_distancia(mira, pato)
    retornar distancia < (ancho_pato/2 + 10 + bonus_hitbox)
```

### 6. Movimiento de Patos (`Duck.update`)

Los patos tienen comportamiento dinamico:

```python
def update(self):
    si esta_golpeado:
        activar caida con gravedad
        retornar si llego al suelo
    
    incrementar tiempo_vivo
    si tiempo_vivo > tiempo_maximo:
        marcar como escapado (jugador pierde vida)
    
    # Cambio de direccion aleatorio
    si temporizador_direccion <= 0:
        calcular nuevo angulo aleatorio
        aplicar nueva velocidad
        reiniciar temporizador
    
    # Aplicar movimiento
    x += velocidad_x
    y += velocidad_y
    
    # Rebotes en bordes de pantalla
    si fuera_de_limites:
        invertir direccion correspondiente
```

### 7. Sistema Berserker (`Dog`)

```python
# Cargar energia al cazar patos
def add_berserker_charge(self, amount):
    si no esta activo:
        carga = min(carga_maxima, carga + amount)

# Activar modo berserker
def activate_berserker(self):
    si carga >= carga_maxima Y no esta activo:
        activar modo
        iniciar temporizador (5 segundos)
        resetear carga
```

Beneficios del modo berserker:
- Mira 50% mas rapida
- Hitbox 15px mas grande
- Aura visual roja

### 8. Configuracion de Niveles (`_setup_level`)

Cada nivel tiene parametros diferentes:

| Nivel | Patos Necesarios | Velocidad Spawn | Max en Pantalla | Total Patos |
|-------|------------------|-----------------|-----------------|-------------|
| 1 | 5 | 90 frames | 2 | 8 |
| 2 | 7 | 70 frames | 3 | 12 |
| 3 | 10 | 55 frames | 3 | 15 |
| 4 | 8 + Jefe | 60 frames | 3 | 12 |
| Secreto | 20 | 25 frames | 5 | 25 |

### 9. Sistema de Jefe Final (`Duck` con `is_boss=True`)

El jefe ALPHA NEXUS tiene comportamiento especial:

```python
# Atributos del jefe
health = 10
visible = True/False (alterna)
visibility_duration = 120 frames (2 seg visible)
invisibility_duration = 60 frames (1 seg invisible)

# Comportamiento
- Se teletransporta al volverse invisible
- Movimiento erratico cuando es visible
- No escapa por tiempo
- Requiere multiples impactos para derrotar
```

---

## Controles

| Tecla | Accion |
|-------|--------|
| Flechas / WASD | Mover la mira |
| ESPACIO | Disparar |
| G | Activar Modo Berserker |
| ENTER | Confirmar / Continuar |
| ESC | Pausar el juego |

---

## Archivos de Audio

Colocar los archivos de musica en la misma carpeta del juego:

| Archivo | Uso |
|---------|-----|
| `menu_music.mp3` | Musica del menu principal |
| `game_music.mp3` | Musica durante el juego |
| `victory_music.mp3` | Musica al ganar |
| `gameover_music.mp3` | Musica al perder |
| `secret_music.mp3` | Musica del nivel secreto |

---

## Ejecucion

```bash
# Instalar dependencias
pip install pygame

# Ejecutar el juego
python duck_hunt.py
```

---


## Notas Tecnicas

- **FPS**: El juego corre a 60 frames por segundo
- **Resolucion**: 900x650 pixeles
- **Colisiones**: Basadas en distancia euclidiana (circular)
- **Particulas**: Sistema independiente para efectos visuales
- **Fuentes**: Utiliza fuentes del sistema (Arial, Helvetica, Verdana)

