import asyncio
import math
import pygame
import sys
from pygame.math import Vector2
from formula import Formula

WEB = sys.platform == "emscriptien"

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
bh_img = pygame.image.load('assets/bh.png').convert_alpha()
jupiter_img = pygame.image.load('assets/jupiter.png').convert_alpha()

# image transform 
earth = pygame.transform.scale(earth,(250,250))
moon_img = pygame.transform.scale(moon_img,(150,150))
bh_img = pygame.transform.scale(bh_img, (300,150))
jupiter_img = pygame.transform.scale(jupiter_img,(500,260))

# if the black hole's centre is not the centre of bh.png, nudge it here (pixels)
BH_IMG_OFFSET = Vector2(0,0)

# ----scientific var----
moon_mass = 10

moon_radius = 75


# starting positions
moon_start = Vector2(width / 4, height / 2)


# ---- TARGET ZONE ----

TARGET_RADIUS = 55
TARGET_HOLD = 0.5   # seconds the moon must stay inside to win

#--- SLING SETTINGS ---
MAX_PULL = 150   # furthest you can drag the moon back 
MIN_PULL = 8    # shorter pulls are treated as "cancelled"
POWER = 1.5
GRAB_RADIUS = moon_radius

PREVIEW_STEPS = 1200
PREVIEW_H = 0.006
PREVIEW_EVERY = 12

# ---LEVELS---
LEVELS = [
    {"name": "Level 1 - Earth",      "img": earth,       "mass": 50,  "radius": 100,
    "pos": Vector2(4 * width / 5, height / 2),  "target": Vector2(width / 2, 110)},
    {"name": "Level 2 - Jupiter",    "img": jupiter_img, "mass": 120, "radius": 105,
    "pos": Vector2(3 * width / 4, height / 2),  "target": Vector2(width / 2, 520)},
    {"name": "Level 3 - Black Hole", "img": bh_img,      "mass": 200, "radius": 40,
    "pos": Vector2(4 * width / 5, height / 2),  "target": Vector2(690, 90)},
]

angle = 0   # moon spin

def apply_level(i):
    global level, body_img, bh_start, black_hole_mass, black_hole_radius, touch_dist, target_pos
    level = i
    L = LEVELS[i]
    body_img = L["img"]
    bh_start = Vector2(L["pos"])
    black_hole_mass = L["mass"]
    black_hole_radius = L["radius"]
    touch_dist = moon_radius + black_hole_radius
    target_pos = Vector2(L["target"])


def reset():
    """Moon waits at its start spot, nothing is moving until you launch it."""
    return Vector2(moon_start), Vector2(bh_start), Vector2(0,0), Vector2(0,0), False, []

def pull_position(mouse):
    """Where the moon sits while being dragged (limited to MAX_PULL from the anchor)."""
    pull = Vector2(mouse) - moon_start
    if pull.length() > MAX_PULL:
        pull.scale_to_length(MAX_PULL)
    return moon_start + pull

def launch_velocity(drag_pos):
    """"Pull back -> fly the opposite way, faster the further you pull."""
    return (moon_start - drag_pos) * POWER

def simulate(moon_vel0):
    """Run the same physics ahead of time on copies, for the dotted preview.
    returns (list of dots, hit point or None)."""
    mp = Vector2(moon_start)
    bp = Vector2(bh_start)
    mv = Vector2(moon_vel0)
    bv = -mv * moon_mass / black_hole_mass
    dots = []
    for i in range(PREVIEW_STEPS):
        f = physics.attraction(mp, bp, moon_mass, black_hole_mass)
        mv += (f / moon_mass) * PREVIEW_H
        bv -= (f / black_hole_mass) * PREVIEW_H
        mp += mv * PREVIEW_H
        bp += bv * PREVIEW_H
        if physics.distance(mp, bp) < touch_dist:
            return dots, Vector2(mp)
        if i % PREVIEW_EVERY == 0:
            dots.append((int(mp.x), int(mp.y)))
    return dots, None

apply_level(0)
moon_pos, bh_pos, moon_vel, bh_vel, collided, trail = reset()
launched = False
dragging = False
drag_pos = Vector2(0,0)

target_timer = 0.0
won = False

collided = False
trail = []

font = pygame.font.SysFont(None, 28)

async def main():
    global moon_pos, bh_pos, moon_vel, bh_vel, collided, trail
    global launched, dragging, drag_pos, target_timer, won, angle
    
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
                    if won and level == len(LEVELS) - 1:
                        apply_level(0)   # beat the last level -> back to level 1
                    moon_pos, bh_pos, moon_vel, bh_vel, collided, trail = reset()
                    launched = False
                    dragging = False
                    target_timer = 0.0
                    won = False
                if event.key == pygame.K_n and won and level < len(LEVELS) - 1:
                    apply_level(level + 1)
                    moon_pos, bh_pos, moon_vel, bh_vel, collided, trail = reset()
                    launched = False
                    dragging = False
                    target_timer = 0.0
                    won = False

            # ---- grab the moon ----
            if event.type == pygame.MOUSEBUTTONDOWN and event.button == 1:
                if not launched and Vector2(event.pos).distance_to(moon_pos) <= GRAB_RADIUS:
                    dragging = True
                    drag_pos = pull_position(event.pos)

            # ---- follow the mouse ----
            if event.type == pygame.MOUSEMOTION and dragging:
                drag_pos = pull_position(event.pos)

            # ---- release = launch ----
            if event.type == pygame.MOUSEBUTTONUP and event.button == 1 and dragging:
                dragging = False
                drag_pos = pull_position(event.pos)
                if (moon_start - drag_pos).length() >= MIN_PULL:
                    moon_vel = launch_velocity(drag_pos)
                    bh_vel = -moon_vel * moon_mass / black_hole_mass # centre of stays put
                    launched = True

                # if event.key in (pygame.K_UP, pygame.K_DOWN):
                #     delta = SPEED_STEP if event.key == pygame.K_UP else - SPEED_STEP
                #     speed_factor = round(min(SPEED_MAX, max(SPEED_MIN,speed_factor + delta)), 2)
                #     moon_pos, bh_pos, moon_vel,bh_vel, collided, trail = restart()

            # ---- grab the moon ----
            if event.type == pygame.MOUSEBUTTONDOWN and event.button == 1:
                if not launched and Vector2(event.pos).distance_to(moon_pos) <= GRAB_RADIUS:
                    dragging = True
                    drag_pos = pull_position(event.pos)

            # ---- follow the mouse ----
            if event.type == pygame.MOUSEMOTION and dragging:
                drag_pos = pull_position(event.pos)

            # ---- release = launch ----
            if event.type == pygame.MOUSEBUTTONUP and event.button == 1 and dragging:
                dragging = False
                drag_pos = pull_position(event.pos)
                if (moon_start - drag_pos).length() >= MIN_PULL:
                    moon_vel = launch_velocity(drag_pos)
                    bh_vel = -moon_vel * moon_mass / black_hole_mass  # center of mass stays put
                    launched = True

        # ---- physics (only after launched) ----

        if launched and not collided and not won:
            steps = 8
            h = dt / steps
            for _ in range(steps):
                force_on_moon = physics.attraction(moon_pos,bh_pos,moon_mass,black_hole_mass)
                force_on_bh = -force_on_moon # equal and opposite

                moon_vel += (force_on_moon / moon_mass) * h
                bh_vel += (force_on_bh / black_hole_mass) * h

                moon_pos += moon_vel * h
                bh_pos += bh_vel * h

                if physics.distance(moon_pos, bh_pos) < touch_dist:
                    collided = True
                    break

            # target zone: stay inside for TARGET_HOLD seconds to win
            if moon_pos.distance_to(target_pos) <= TARGET_RADIUS:
                target_timer += dt
                if target_timer >= TARGET_HOLD:
                    won = True
            else:
                target_timer = 0.0

            trail.append((int(moon_pos.x), int(moon_pos.y)))
            trail = trail[-300:]
            angle = (angle + 1) % 360

        screen.fill(bgcolor)

        # target zone (turns green while the moon is inside)
        inside = moon_pos.distance_to(target_pos) <= TARGET_RADIUS
        zone_col = (120,255,140) if inside else (255,255,255)
        tx,ty = int(target_pos.x), int(target_pos.y)
        pygame.draw.circle(screen, zone_col, (tx,ty), TARGET_RADIUS,3)
        pygame.draw.circle(screen, zone_col, (tx,ty),4)
        if target_timer > 0:
            ring = pygame.Rect(0,0, TARGET_RADIUS * 2 + 12, TARGET_RADIUS * 2 + 12)
            ring.center = (tx,ty)
            end = math.pi/2 + 2*math.pi * min(target_timer / TARGET_HOLD, 1)
            pygame.draw.arc(screen,(120,255,140), ring, math.pi/2,end,6)


        if len(trail) > 1:
            pygame.draw.lines(screen, (255,200,170), False, trail, 2)

        # black hole image, centred on its real position
        bh_centre = bh_pos + BH_IMG_OFFSET
        screen.blit(body_img, body_img.get_rect(center=(int(bh_centre.x), int(bh_centre.y))))

        # rotating earth
        # earth_rotated = pygame.transform.rotate(earth, angle)


        # sling band + dotted preview while aimming
        preview_text, preview_colour = None, (255,255,255)
        draw_at = moon_pos
        if dragging:
            vel = launch_velocity(drag_pos)
            dots, hit = simulate(vel)

            for d in dots:
                pygame.draw.circle(screen, (255,255,255), d, 3)
                if hit is not None:
                    hx, hy = int(hit.x), int(hit.y)
                    pygame.draw.line(screen, (255,255,120), (hx-8,hy-8), (hx+8,hy+8), 3)
                    pygame.draw.line(screen, (255,255,120), (hx-8,hy+8), (hx+8,hy-8), 3)
                    preview_text, preview_colour = "Preview: hits the black hole", (255,255,120)
                else:
                    preview_text, preview_colour = "Preview: no collision (next ~7 s)", (170,255,170)

                pygame.draw.line(screen, (60,30,20),  (int(moon_start.x), int(moon_start.y)), (int(drag_pos.x),  int(drag_pos.y)), 4)
                pygame.draw.circle(screen, (60,30,20), (int(moon_start.x), int(moon_start.y)), 6)
                draw_at = drag_pos
            else:
                draw_at = moon_pos

        # spinning moon

        moon_rotated = pygame.transform.rotate(moon_img, angle)
        screen.blit(moon_rotated, moon_rotated.get_rect(center=(int(draw_at.x), int(draw_at.y))))
        # green arrow pointing down at the moon (only before launch)
        if not launched and not dragging:
            bob = int(6 * math.sin(pygame.time.get_ticks() / 200))
            ax, ay = int(moon_pos.x), int(moon_pos.y - moon_radius - 15 + bob)   # arrow tip
            pygame.draw.polygon(screen, (60,220,90), [
                (ax, ay), (ax - 18, ay - 28), (ax - 7, ay - 28), (ax - 7, ay - 60),
                (ax + 7, ay - 60), (ax + 7, ay - 28), (ax + 18, ay - 28)])

        # ----HUD----
        radius = physics.distance(moon_pos,bh_pos)
        force = physics.gravitation(moon_mass,black_hole_mass,max(radius, 1.0))
    
        info = font.render(f"distance: {radius:.0f}   force: {force:.1f}  [R] reset  [Q] quit",True,(255,255,255))
        screen.blit(info,(10,10))
        lvl = font.render(LEVELS[level]["name"], True, (255,255,255))
        screen.blit(lvl, (width - lvl.get_width() - 10,10))

        if dragging:
            pull_len = (moon_start - drag_pos).length()
            speed = launch_velocity(drag_pos).length()
            s = font.render(f"pull: {pull_len:.0f}/{MAX_PULL}   launch speed: {speed:.0f}", True, (255,255,255))
            screen.blit(s, (10,38))
            p = font.render(preview_text, True, preview_colour)
            screen.blit(p,(10,66))
        elif not launched:
            hint = font.render("Launch the moon into the ring and keep it there!", True, (255,255,255))
            screen.blit(hint, hint.get_rect(center=(width/2,height-30)))

        if won:
            if level < len(LEVELS) - 1:
                text = "Level complete! Press N for next level"
            else:
                text = "You beat all 3 levels! Press R to play again"
            msg = font.render(text, True, (120,255,140))
            screen.blit(msg, msg.get_rect(center=(width/2, height-30)))
        elif collided:
            msg = font.render("Collision! Press R to restart", True, (255,255,255))
            screen.blit(msg, msg.get_rect(center=(width/2,height-30)))

        pygame.display.update()

        await asyncio.sleep(0)

asyncio.run(main())