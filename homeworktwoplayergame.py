import pygame,pyautogui

pygame.init()
w,h=pyautogui.size()
screen=pygame.display.set_mode((w,h))
pygame.display.set_caption("TWO PLAYER GAME")

bg=pygame.image.load("castle.jpg")
bg=pygame.transform.scale(bg,(w+500,h+500))
knight=pygame.transform.scale(pygame.image.load("knight.png"),(300,300))
dragon=pygame.transform.scale(pygame.image.load("dragon.png"),(300,300))
fence=pygame.transform.scale(pygame.image.load("fence2.png"),(100,h+1000))
border=pygame.Rect(w/2-50,0,100,h)

def display(kr,dr):
    screen.blit(bg,(-200,-200))
    # pygame.draw.rect(screen,"white",kr)
    # pygame.draw.rect(screen,"black",dr)
    # pygame.draw.rect(screen,"grey",border)
    screen.blit(knight,(kr.x-50,kr.y))
    screen.blit(dragon,(dr.x,dr.y))
    screen.blit(fence,(border.x,border.y-350))

def handlemovement(kr,dr,keys):
    if keys[pygame.K_LEFT] and kr.x>border.x+border.width:
        kr.x-=10
    if keys[pygame.K_RIGHT] and kr.x+kr.width<w:
        kr.x+=10
    if keys[pygame.K_UP] and kr.y>0:
        kr.y-=10
    if keys[pygame.K_DOWN] and kr.y+kr.height<h:
        kr.y+=10
    if keys[pygame.K_d] and dr.x+dr.width<border.x:
        dr.x+=10
    if keys[pygame.K_a] and dr.x>0:
        dr.x-=10
    if keys[pygame.K_w] and dr.y>0:
        dr.y-=10
    if keys[pygame.K_s] and dr.y+dr.height<h:
        dr.y+=10
    
    
def main():
    kr=pygame.Rect(w-600,h/2,200,300)
    dr=pygame.Rect(300,h/2,300,300)
    while True:
        display(kr,dr)
        for e in pygame.event.get():
            if e.type==pygame.QUIT:
                pygame.quit()
        keys=pygame.key.get_pressed()
        handlemovement(kr,dr,keys)
        
        pygame.display.update()
    
main()