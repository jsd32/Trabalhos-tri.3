import pygame
class Results:
    def __init__(self,screen,manager): self.screen,self.manager=screen,manager; self.font=pygame.font.Font(None,38)
    def run(self,events):
        self.screen.fill((34,32,52)); title=self.font.render('GAME FINISHED',True,(245,232,205)); self.screen.blit(title,title.get_rect(center=(320,115)))
        score=self.font.render(f'Final Score: {self.manager.final_score}',True,(255,255,255)); self.screen.blit(score,score.get_rect(center=(320,190)))
        for i,label in enumerate(('Return to Title Screen','View Ranking','Quit')):
            r=pygame.Rect(90,260+i*70,460,54); pygame.draw.rect(self.screen,(75,65,85),r,border_radius=4); pygame.draw.rect(self.screen,(190,170,145),r,2,border_radius=4)
            t=self.font.render(label,True,(255,255,255)); self.screen.blit(t,t.get_rect(center=r.center))
        for e in events:
            if e.type==pygame.MOUSEBUTTONDOWN and e.button==1:
                for i,label in enumerate(('Return to Title Screen','View Ranking','Quit')):
                    if pygame.Rect(90,260+i*70,460,54).collidepoint(e.pos):
                        if i==0: self.manager.set_state('title')
                        elif i==1: self.manager.set_state('ranking'); self.manager.ranking_return='results'
                        else: pygame.quit(); raise SystemExit
