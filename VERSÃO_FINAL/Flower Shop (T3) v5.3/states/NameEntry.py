import pygame
class NameEntry:
    def __init__(self,screen,manager): self.screen,self.manager=screen,manager; self.name=''; self.font=pygame.font.Font(None,36)
    def run(self,events):
        self.screen.fill((34,32,52)); title=self.font.render('RUN COMPLETE - ENTER YOUR NAME',True,(245,232,205)); self.screen.blit(title,title.get_rect(center=(320,145)))
        box=pygame.Rect(110,220,420,58); pygame.draw.rect(self.screen,(75,65,85),box); pygame.draw.rect(self.screen,(190,170,145),box,2)
        txt=self.font.render(self.name or 'Player name...',True,(255,255,255)); self.screen.blit(txt,(box.x+12,box.y+12))
        hint=self.font.render('ENTER to submit • Backspace to edit',True,(190,180,190)); self.screen.blit(hint,hint.get_rect(center=(320,330)))
        for e in events:
            if e.type==pygame.KEYDOWN:
                if e.key==pygame.K_RETURN:
                    self.manager.submit_name(self.name.strip() or 'Anonymous'); self.manager.set_state('results')
                elif e.key==pygame.K_BACKSPACE: self.name=self.name[:-1]
                elif e.unicode.isprintable() and len(self.name)<20: self.name+=e.unicode
