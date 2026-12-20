import math
import pygame
from pygame.math import Vector2
from formula import Formula

pygame.init()

width,height = 800,600

# ---- game screen ----
screen = pygame.display.set_mode((width,height))
pygame.display.set_caption('Gravity Slingshot')
bgcolor = (251, 84, 43)

clock = pygame.time.Clock()

# importing classes....
physics = Formula()

# importing images

earth = pygame.image.load('assets/earth.png').convert_alpha()
moon_img = pygame.image.load('assets/moon.png').convert_alpha()

# image transform 
earth = pygame.transform.scale(earth,(350,350))
moon_img = pygame.transform.scale(moon_img,(150,150))

# image rect

earth_rect = earth.get_rect()
earth_rect.center = (width/2,height/2)

moon_rect = moon_img.get_rect()
moon_rect.center = (width/4,height/2)

# ----scientific var----
moon_mass = 10
earth_mass = 50
black_hole_mass = 200
moon_radius = 75
black_hole_radius = 40

# starting positions
moon_start = Vector2(width / 4, height / 2)
bh_start = Vector2(4 * width / 5, height / 2)

angle = 1

# center of rotation

earth_center = (width/2,height/2)
moon_center = (width/4,height/2)

black_hole_rect = (4*width/5,height/2)
touch_dist = moon_radius + black_hole_radius

# launch speed relative to the circular-orbit speed
speed_factor = 0.8
SPEED_STEP = 0.05
SPEED_MIN, SPEED_MAX = 0.1,0.6

angle = 0   # moon spin

def reset(factor):
    """Create the starting state: both bodies get a velocity so they orbit their shared centre of mass instead of falling straight together."""
    moon_pos = Vector2(width / 4,height /2)
    bh_pos = Vector2(4 * width/5, height / 2)

    r = physics.distance(moon_pos, bh_pos)
    v_circ = math.sqrt(physics.G * (moon_mass + black_hole_mass) / r)
    v_rel = v_circ * factor
    # split the speed by mass so total momentum is zero (centre of mass stays put)
    total = moon_mass + black_hole_mass
    moon_vel = Vector2(0, 0)
    bh_vel = Vector2(0, v_rel * moon_mass / total)
    return moon_pos, bh_pos, moon_vel, bh_vel

def predict(speed_factor):
    r0 = physics.distance(moon_start, bh_start)
    k = speed_factor ** 2

    if k >= 2:
        return "ESCAPE: fast enough to leave for good", (255,255,120)
    if abs(speed_factor - 1.0) < 1e-9:
        return "CIRCULAR ORBIT", (170,255,170)
    if k > 1:
        return "ELLIPITICAL ORBIT: swings outward", (170,255,170)

    # too slow: this is the far point, so find the near point
    closest = r0 * k / (2 - k)
    if closest < touch_dist:
        return "COLLISION: falls in and hits the black hole", (255,255,255)
    return "ELLIPITICAL ORBIT: swings inward", (170,255,170)

def restart():
    state = reset(speed_factor)
    return (*state, False, [])


moon_pos, bh_pos, moon_vel, bh_vel,collided,trail = restart()
collided = False
trail = []

font = pygame.font.SysFont(None, 28)
    
running = True
while running:
    
    dt = clock.tick(60) / 1000
    dt = min(dt, 0.05)

    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            running = False
        if event.type == pygame.KEYDOWN:
            if event.key == pygame.K_q:
                running = False
            if event.key == pygame.K_r:
                moon_pos, bh_pos, moon_vel, bh_vel, collided, trail = restart()
            if event.key in (pygame.K_UP, pygame.K_DOWN):
                delta = SPEED_STEP if event.key == pygame.K_UP else - SPEED_STEP
                speed_factor = round(min(SPEED_MAX, max(SPEED_MIN,speed_factor + delta)), 2)
                moon_pos, bh_pos, moon_vel, collided, trail = restart()

    # ----physics----
    if not collided:
        steps = 8
        h = dt / steps
        for _ in range(steps):
            force_on_moon = physics.attraction(moon_pos,bh_pos,moon_mass,black_hole_mass)
            force_on_bh = -force_on_moon # equal and opposite

            moon_vel += (force_on_moon / moon_mass) * h
            bh_vel += (force_on_bh / black_hole_mass) * h

            moon_pos += moon_vel * h
            bh_pos += bh_vel * h

            if physics.distance(moon_pos, bh_pos) < moon_radius + black_hole_radius:
                collided = True
                break

        trail.append((int(moon_pos.x), int(moon_pos.y)))
        trail = trail[-300:]
        angle = (angle + 1) % 360

    screen.fill(bgcolor)

    if len(trail) > 1:
        pygame.draw.lines(screen, (255,200,170), False,trail,2)

    

    # rotating earth
    # earth_rotated = pygame.transform.rotate(earth, angle)
    moon_rotated = pygame.transform.rotate(moon_img, angle)

    # screen.blit(earth_rotated, earth_rotated_rect)
    screen.blit(moon_img, moon_img.get_rect(center=moon_pos))

    pygame.draw.circle(screen,(0,0,0),black_hole_rect,40)
    # pygame.draw.line(screen,(0,0,0),moon_pos,bh_pos,width=2)

    # ----HID----
    radius = physics.distance(moon_center,black_hole_rect)
    # radius = radius/100
    force = physics.gravitation(moon_mass,black_hole_mass,max(radius, 1.0))
  
    info = font.render(f"distance: {radius:.0f}   force: {force:.1f}  [R] reset  [Q] quit",True,(255,255,255))
    screen.blit(info,(10,10))

    text, colour = predict(speed_factor)
    pred = font.render(f"Prediction: {text}", True, colour)

    if collided:
        msg = font.render("Collision! Press R to restart", True, (255,255,255))
        screen.blit(msg, msg.get_rect(center=(width/2,height-30)))

    pygame.display.update()

pygame.quit()