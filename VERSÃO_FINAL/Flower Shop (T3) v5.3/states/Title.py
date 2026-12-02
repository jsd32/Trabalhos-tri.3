import pygame
from technical_stuff.classes import Button
import design.sprites as sprites
import technical_stuff.modules as modules

class Title:
    def __init__(self, screen, manager):
        self.screen, self.manager = screen, manager
        self.buttons = []
        labels = [('START GAME','shop'),('DIFFICULTY','difficulty'),('RANKING','ranking'),('QUIT','quit')]
        self.font = pygame.font.Font(None, 38)
        self.rects = []
        for i,(label,state) in enumerate(labels):
            rect=pygame.Rect(0,0,260,48); rect.center=(screen.get_width()//2, 215+i*62)
            self.rects.append((rect,state,label))
    def run(self, events):
        self.screen.fill((34,32,52))
        self.screen.blit(sprites.flowers1,(0,self.screen.get_height()-sprites.flowers1.get_height()))
        self.screen.blit(sprites.flowers2,(self.screen.get_width()-sprites.flowers2.get_width(),self.screen.get_height()-sprites.flowers2.get_height()+15))
        title=self.font.render("FLOWER SHOP",True,(245,232,205)); self.screen.blit(title,title.get_rect(center=(320,120)))
        hint=pygame.font.Font(None,22).render('F11 - Fullscreen',True,(195,185,200)); self.screen.blit(hint,hint.get_rect(center=(320,486)))
        for rect,state,label in self.rects:
            pygame.draw.rect(self.screen,(83,73,91),rect,border_radius=5); pygame.draw.rect(self.screen,(170,150,130),rect,2,border_radius=5)
            txt=self.font.render(label,True,(255,255,255)); self.screen.blit(txt,txt.get_rect(center=rect.center))
        for event in events:
            if event.type==pygame.MOUSEBUTTONDOWN and event.button==1:
                for rect,state,label in self.rects:
                    if rect.collidepoint(event.pos):
                        if state=='quit': pygame.quit(); raise SystemExit
                        self.manager.set_state(state)
                        if state=='shop': self.manager.start_new_run()
