import pygame
from formula import Formula

pygame.init()

width,height = 800,600

# ---- game screen ----
screen = pygame.display.set_mode((width,height))
pygame.display.set_caption('Gravity Slingshot')
bgcolor = (251, 84, 43)

clock = pygame.time.Clock()

# importing classes....
blackhole = Formula()

# importing images

earth = pygame.image.load('assets/earth.png').convert_alpha()
moon = pygame.image.load('assets/moon.png').convert_alpha()

# image transform 
earth = pygame.transform.scale(earth,(350,350))
moon = pygame.transform.scale(moon,(150,150))

# image rect

earth_rect = earth.get_rect()
earth_rect.center = (width/2,height/2)

moon_rect = moon.get_rect()
moon_rect.center = (width/4,height/2)

# ----scientific var----
moon_mass = 10
earth_mass = 50
black_hole_mass = 200

angle = 1

# center of rotation

earth_center = (width/2,height/2)
moon_center = (width/4,height/2)

black_hole_rect = (4*width/5,height/2)


# testing area


running = True
while running:
    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            running = False
        if event.type == pygame.KEYDOWN:
            if event.key == pygame.K_q:
                running = False

    screen.fill(bgcolor)

    # rotating earth
    # earth_rotated = pygame.transform.rotate(earth, angle)
    moon_rotated = pygame.transform.rotate(moon, angle)

    # earth_rotated_rect = earth_rotated.get_rect(center=earth_center)
    moon_rotated_rect = moon_rotated.get_rect(center=moon_center)

    # screen.blit(earth_rotated, earth_rotated_rect)
    screen.blit(moon_rotated, moon_rotated_rect)

    pygame.draw.circle(screen,(0,0,0),black_hole_rect,40)
    pygame.draw.line(screen,(0,0,0),moon_center,black_hole_rect,width=5)

    angle += 1

    # ----test----
    radius = blackhole.distance(moon_center,black_hole_rect)
    # radius = radius/100
    force = blackhole.gravitation(moon_mass,black_hole_mass,radius)

    print(f"The radius is: {radius}")
    print(f"Exerted force by 2 masses: {force}")

    dt = clock.tick(60) / 1000
    pygame.display.update()

pygame.quit()