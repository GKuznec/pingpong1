import pygame
pygame.init()
info = pygame.display.Info()
screen_w = 800
screen_h = 600
screen = pygame.display.set_mode((screen_w, screen_h))
pygame.display.set_caption("Ping Pong")
clock = pygame.time.Clock()
font = pygame.font.Font(None, 48)
font2 = pygame.font.Font(None,64)
velocity = [3.5, 3.5]
running = True

pos2 = [20,0]
vel = [0,5]
pos3 = [760,0]
pos4 = [400,300]
size = 20
size_rocket = 100
w = s = up = down = False
count1 = count2 = 0

while running:
    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            running = False
        if event.type == pygame.KEYDOWN:
            if event.key == pygame.K_w:
                w = True
            elif event.key == pygame.K_s:
                s = True
            if event.key == pygame.K_UP:
                up = True
            elif event.key == pygame.K_DOWN:
                down = True

        if event.type == pygame.KEYUP:
            if event.key == pygame.K_w:
                w = False
            elif event.key == pygame.K_s:
                s = False
            if event.key == pygame.K_UP:
                up = False
            elif event.key == pygame.K_DOWN:
                down = False

    if w and pos2[1] >= 0:
        pos2[1] -= vel[1]
    if s and pos2[1] + 100 <=600:
        pos2[1] += vel[1]

    if up and pos3[1]  >=0:
        pos3[1] -= vel[1]
    if down and pos3[1] + 100 <= 600 :
        pos3[1] += vel[1]

    pos4[0] += velocity[0]
    pos4[1] += velocity[1]


    if pos4[0] + size >= pos3[0] and pos4[1] + size >= pos3[1] and pos4[1] <= pos3[1] + size_rocket:
        velocity[0] = -abs(velocity[0])

    if pos4[0] <= pos2[0] + size and pos4[1] + size >= pos2[1] and pos4[1] <= pos2[1] + size_rocket:
        velocity[0] = abs(velocity[0])

    if pos4[0] + size >= screen_w:
        pos4 = [400,300]
        count1 +=1
        velocity[0] = -velocity[0]
    if pos4[0]  <= 0:
        pos4 = [400, 300]
        count2 +=1
        velocity[0] = -velocity[0]
    if pos4[1] +size >= screen_h or pos4[1]  <= 0:
        velocity[1] = -velocity[1]

    screen.fill((15,15,15))

    x = screen_w // 2 - 1
    for y in range(10, screen_h, 50):
        pygame.draw.line(screen,(100,100,100),[x,y],[x,y+25],1)
    score_text = font.render(f"{count1}      {count2}", True, (255, 255, 255))
    text = screen_w // 2 - score_text.get_width() // 2
    screen.blit(score_text, (text, 20))
    pygame.draw.rect(screen,(255,255,255),[*pos2, 20, 100])
    pygame.draw.rect(screen, (255, 255, 255), [*pos3, 20, 100])
    pygame.draw.circle(screen,(255,255,255),(pos4[0]+10,pos4[1]+10),10)
    pygame.display.flip()
    clock.tick(60)

pygame.display.quit()


pygame.quit()

