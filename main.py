"""
2D射击游戏 - Space Shooter
作者：小妖为宗晖开发
技术栈：Python + Pygame
"""

import pygame
import random
import math
import sys

# 初始化Pygame
pygame.init()

# 游戏常量
SCREEN_WIDTH = 800
SCREEN_HEIGHT = 600
FPS = 60

# 颜色定义
BLACK = (0, 0, 0)
WHITE = (255, 255, 255)
RED = (255, 0, 0)
GREEN = (0, 255, 0)
BLUE = (0, 0, 255)
YELLOW = (255, 255, 0)

# 创建屏幕
screen = pygame.display.set_mode((SCREEN_WIDTH, SCREEN_HEIGHT))
pygame.display.set_caption("Space Shooter - by 小妖")
clock = pygame.time.Clock()

# 玩家类
class Player:
    def __init__(self):
        self.width = 50
        self.height = 40
        self.x = SCREEN_WIDTH // 2 - self.width // 2
        self.y = SCREEN_HEIGHT - 100
        self.speed = 5
        self.color = GREEN
        
    def move(self, keys):
        """移动玩家"""
        if keys[pygame.K_LEFT] and self.x > 0:
            self.x -= self.speed
        if keys[pygame.K_RIGHT] and self.x < SCREEN_WIDTH - self.width:
            self.x += self.speed
        if keys[pygame.K_UP] and self.y > 0:
            self.y -= self.speed
        if keys[pygame.K_DOWN] and self.y < SCREEN_HEIGHT - self.height:
            self.y += self.speed
    
    def draw(self, surface):
        """绘制玩家"""
        pygame.draw.rect(surface, self.color, (self.x, self.y, self.width, self.height))
        # 绘制炮塔
        pygame.draw.circle(surface, YELLOW, (self.x + self.width//2, self.y), 8)
    
    def get_center(self):
        """获取中心点"""
        return (self.x + self.width // 2, self.y + self.height // 2)

# 子弹类
class Bullet:
    def __init__(self, x, y):
        self.x = x
        self.y = y
        self.speed = 10
        self.radius = 5
        self.color = YELLOW
        
    def update(self):
        """更新子弹位置"""
        self.y -= self.speed
        
    def draw(self, surface):
        """绘制子弹"""
        pygame.draw.circle(surface, self.color, (self.x, self.y), self.radius)
        
    def is_off_screen(self):
        """检查是否飞出屏幕"""
        return self.y < 0

# 敌人类
class Enemy:
    def __init__(self):
        self.width = 40
        self.height = 40
        self.x = random.randint(0, SCREEN_WIDTH - self.width)
        self.y = -self.height
        self.speed = random.randint(2, 5)
        self.color = RED
        
    def update(self):
        """更新敌人位置"""
        self.y += self.speed
        
    def draw(self, surface):
        """绘制敌人"""
        pygame.draw.rect(surface, self.color, (self.x, self.y, self.width, self.height))
        # 绘制眼睛
        pygame.draw.circle(surface, BLACK, (self.x + 10, self.y + 15), 5)
        pygame.draw.circle(surface, BLACK, (self.x + 30, self.y + 15), 5)
        
    def is_off_screen(self):
        """检查是否飞出屏幕"""
        return self.y > SCREEN_HEIGHT
        
    def get_rect(self):
        """获取碰撞检测矩形"""
        return pygame.Rect(self.x, self.y, self.width, self.height)

# 粒子效果类
class Particle:
    def __init__(self, x, y, color):
        self.x = x
        self.y = y
        self.vx = random.uniform(-3, 3)
        self.vy = random.uniform(-3, 3)
        self.life = 30
        self.color = color
        
    def update(self):
        """更新粒子"""
        self.x += self.vx
        self.y += self.vy
        self.life -= 1
        
    def draw(self, surface):
        """绘制粒子"""
        if self.life > 0:
            alpha = int(255 * (self.life / 30))
            color = (*self.color[:3], alpha)
            pygame.draw.circle(surface, self.color, (int(self.x), int(self.y)), 3)

# 游戏主类
class Game:
    def __init__(self):
        self.player = Player()
        self.bullets = []
        self.enemies = []
        self.particles = []
        self.score = 0
        self.lives = 3
        self.enemy_spawn_timer = 0
        self.font = pygame.font.Font(None, 36)
        self.game_over = False
        
    def spawn_enemy(self):
        """生成敌人"""
        self.enemy_spawn_timer += 1
        if self.enemy_spawn_timer >= 60:  # 每秒生成一个敌人
            self.enemies.append(Enemy())
            self.enemy_spawn_timer = 0
    
    def create_explosion(self, x, y):
        """创建爆炸效果"""
        for _ in range(20):
            self.particles.append(Particle(x, y, YELLOW))
    
    def check_collisions(self):
        """检测碰撞"""
        player_rect = pygame.Rect(self.player.x, self.player.y, 
                             self.player.width, self.player.height)
        
        # 子弹击中敌人
        for bullet in self.bullets[:]:
            bullet_rect = pygame.Rect(bullet.x - bullet.radius, bullet.y - bullet.radius,
                                   bullet.radius * 2, bullet.radius * 2)
            for enemy in self.enemies[:]:
                if bullet_rect.colliderect(enemy.get_rect()):
                    self.create_explosion(enemy.x + enemy.width//2, 
                                       enemy.y + enemy.height//2)
                    self.enemies.remove(enemy)
                    self.bullets.remove(bullet)
                    self.score += 10
                    break
        
        # 敌人撞击玩家
        for enemy in self.enemies[:]:
            if player_rect.colliderect(enemy.get_rect()):
                self.create_explosion(enemy.x + enemy.width//2, 
                                   enemy.y + enemy.height//2)
                self.enemies.remove(enemy)
                self.lives -= 1
                if self.lives <= 0:
                    self.game_over = True
    
    def update(self):
        """更新游戏状态"""
        if self.game_over:
            return
            
        # 获取键盘输入
        keys = pygame.key.get_pressed()
        self.player.move(keys)
        
        # 鼠标点击射击
        if pygame.mouse.get_pressed()[0]:
            mouse_x, mouse_y = pygame.mouse.get_pos()
            bullet = Bullet(self.player.x + self.player.width//2, self.player.y)
            self.bullets.append(bullet)
            pygame.time.wait(100)  # 防止连发太快
        
        # 更新子弹
        for bullet in self.bullets[:]:
            bullet.update()
            if bullet.is_off_screen():
                self.bullets.remove(bullet)
        
        # 生成和更新敌人
        self.spawn_enemy()
        for enemy in self.enemies[:]:
            enemy.update()
            if enemy.is_off_screen():
                self.enemies.remove(enemy)
        
        # 更新粒子
        for particle in self.particles[:]:
            particle.update()
            if particle.life <= 0:
                self.particles.remove(particle)
        
        # 碰撞检测
        self.check_collisions()
    
    def draw(self):
        """绘制游戏画面"""
        screen.fill(BLACK)
        
        if not self.game_over:
            # 绘制玩家
            self.player.draw(screen)
            
            # 绘制子弹
            for bullet in self.bullets:
                bullet.draw(screen)
            
            # 绘制敌人
            for enemy in self.enemies:
                enemy.draw(screen)
            
            # 绘制粒子
            for particle in self.particles:
                particle.draw(screen)
            
            # 绘制UI
            score_text = self.font.render(f"Score: {self.score}", True, WHITE)
            lives_text = self.font.render(f"Lives: {self.lives}", True, WHITE)
            screen.blit(score_text, (10, 10))
            screen.blit(lives_text, (10, 50))
        else:
            # 游戏结束画面
            game_over_text = self.font.render("GAME OVER", True, RED)
            score_text = self.font.render(f"Final Score: {self.score}", True, WHITE)
            restart_text = self.font.render("Press R to restart or Q to quit", True, WHITE)
            
            screen.blit(game_over_text, (SCREEN_WIDTH//2 - game_over_text.get_width()//2, 200))
            screen.blit(score_text, (SCREEN_WIDTH//2 - score_text.get_width()//2, 250))
            screen.blit(restart_text, (SCREEN_WIDTH//2 - restart_text.get_width()//2, 300))
        
        pygame.display.flip()
    
    def reset(self):
        """重置游戏"""
        self.__init__()

# 主游戏循环
def main():
    game = Game()
    running = True
    
    while running:
        clock.tick(FPS)
        
        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                running = False
            elif event.type == pygame.KEYDOWN:
                if event.key == pygame.K_q:
                    running = False
                elif event.key == pygame.K_r and game.game_over:
                    game.reset()
        
        game.update()
        game.draw()
    
    pygame.quit()
    sys.exit()

if __name__ == "__main__":
    main()
