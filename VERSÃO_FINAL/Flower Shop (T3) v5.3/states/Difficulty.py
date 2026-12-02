import pygame
class Difficulty:
    OPTIONS=('Easy','Normal','Hard')
    def __init__(self,screen,manager): self.screen,self.manager=screen,manager; self.font=pygame.font.Font(None,38)
    def run(self,events):
        self.screen.fill((34,32,52)); title=self.font.render('DIFFICULTY',True,(245,232,205)); self.screen.blit(title,title.get_rect(center=(320,125)))
        for i,opt in enumerate(self.OPTIONS):
            rect=pygame.Rect(70+i*170,220,150,65); col=(120,105,125) if self.manager.difficulty==opt else (70,65,85)
            pygame.draw.rect(self.screen,col,rect,border_radius=5); pygame.draw.rect(self.screen,(210,190,155),rect,2,border_radius=5)
            t=self.font.render(opt,True,(255,255,255)); self.screen.blit(t,t.get_rect(center=rect.center))
        hint=self.font.render('Click to select • ESC to return',True,(190,180,190)); self.screen.blit(hint,hint.get_rect(center=(320,350)))
        for e in events:
            if e.type==pygame.KEYDOWN and e.key==pygame.K_ESCAPE: self.manager.set_state('title')
            if e.type==pygame.MOUSEBUTTONDOWN and e.button==1:
                for i,opt in enumerate(self.OPTIONS):
                    if pygame.Rect(70+i*170,220,150,65).collidepoint(e.pos): self.manager.difficulty=opt
