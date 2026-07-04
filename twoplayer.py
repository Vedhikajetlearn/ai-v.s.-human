import pygame,pyautogui, random

pygame.init()
w,h=pyautogui.size()
screen=pygame.display.set_mode((w,h))
pygame.display.set_caption("TWO PLAYER GAME")

bg=pygame.image.load("abandonedfactory.png")
bg=pygame.transform.scale(bg,(w+800,h+800))
soldier=pygame.transform.scale(pygame.image.load("soldier.png"),(300,300))
giant=pygame.transform.scale(pygame.image.load("giant.png"),(300,300))
giant=pygame.transform.flip(giant,True,False)
fence=pygame.transform.scale(pygame.image.load("fence2.png"),(100,h*2))
border=pygame.Rect(w/2-50,0,100,h)
bulletimage=pygame.image.load("bullet2.jpg").convert()
bulletimage.set_colorkey((255,255,255))
bulletimage=bulletimage.subsurface(400,510,400,180)
bulletimage=pygame.transform.scale(bulletimage,(40,20))

def display(sr,gr,sbullets,gbullets):
    screen.fill("sky blue")
    screen.blit(bg,(-300,-500))
    # pygame.draw.rect(screen,"white",sr)
    # pygame.draw.rect(screen,"black",gr)
    # pygame.draw.rect(screen,"grey",border)
    screen.blit(soldier,(sr.x-50,sr.y))
    screen.blit(giant,(gr.x-50,gr.y))
    screen.blit(fence,(border.x,border.y-350))
    for i in sbullets:
        screen.blit(bulletimage,(i.x,i.y))

def handlemovement(sr,gr,keys):
    if keys[pygame.K_LEFT] and sr.x>0:
        sr.x-=10
    if keys[pygame.K_RIGHT] and sr.x+sr.width<border.x:
        sr.x+=10
    if keys[pygame.K_UP] and sr.y>0:
        sr.y-=10
    if keys[pygame.K_DOWN] and sr.y+sr.height<h:
        sr.y+=10
    if random.randint(1,50)<10:
        if gr.x+gr.width<w and gr.x>border.x+border.width:
                print ("movement")
                r=random.randint(-50,50)
                gr.x+=r
                # gr.x+=random.randint(-20,20)
        if gr.y>0 and gr.y+gr.height<h:
            gr.y+=random.randint(-50,50)
def main():
    sr=pygame.Rect(300,h/2,200,300)
    gr=pygame.Rect(w-600,h/2,200,300)
    sbullets=[]
    gbullets=[]
    while True:
        display(sr,gr,sbullets,gbullets)
        for e in pygame.event.get():
            if e.type==pygame.QUIT:
                pygame.quit()
            if e.type==pygame.KEYDOWN:
                if e.key==pygame.K_SPACE:
                    b=pygame.Rect(sr.width+sr.x, sr.y+sr.height/2+50, 40,20)
                    sbullets.append(b)
        keys=pygame.key.get_pressed()
        handlemovement(sr,gr,keys)
            
        pygame.display.update()
    
main()