import pgzrun, pyautogui, random
WIDTH, HEIGHT = pyautogui.size()
score = 0
lives = 3
enemies = []
bullets = []
galaga = Actor("galaga", (WIDTH // 2, HEIGHT -100))
galaga.dead = False
galaga.cooldown = 90
direction = 1
def draw():
    screen.clear()
    if not galaga.dead:
        galaga.draw()
    for i in enemies:
        i.draw()
    for i in bullets:
        i.draw()
    screen.draw.text(f"Score: {score}", (10, 10), color="white", fontsize=40)
    screen.draw.text(f"Lives: {lives}", (WIDTH - 150, 10), color="white", fontsize=40)
    
def update():
    global direction, score, lives
    #print(len(enemies))
    galaga.x += direction
    if galaga.x < 0 or galaga.x > WIDTH:
        direction *= -1
    for i in enemies:
        i.y += 5
        if i.y > HEIGHT:
            enemies.remove(i)
        for b in bullets:
            if i.colliderect(b):
                enemies.remove(i)
                bullets.remove(b)
                score += 1
        if galaga.colliderect(i) and not galaga.dead:
            galaga.dead = True
            enemies.remove(i)
            lives-=1
        print(lives)
        if galaga.dead:
            galaga.cooldown -= 1
            if galaga.cooldown <= 0:
                galaga.dead = False
                galaga.cooldown = 130
                galaga.x, galaga.y = WIDTH // 2, HEIGHT - 100
                if lives <= 0:
                    print("Game Over")
                    

                
    for bullet in bullets:
        bullet.y -= 10
        if bullet.y < 0:
            bullets.remove(bullet)

def on_key_down(key):
    if key == keys.LEFT:
        galaga.x -= 10
    elif key == keys.RIGHT:
        galaga.x += 10


def on_mouse_down(pos):
    global direction
    bullet = Actor("bullet", (galaga.x, galaga.y - 30))
    bullets.append(bullet)
    bullet.y += direction
    

def actors():
    villain = Actor("bug", (random.randint(0, WIDTH), 0))
    enemies.append(villain)
            
clock.schedule_interval(actors, 1.0)


pgzrun.go()