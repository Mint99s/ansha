# -*- coding: utf-8 -*-
import pygame
import os
import math

# 初始化Pygame
pygame.init()

# 创建素材目录
ASSETS_DIR = os.path.join(os.path.dirname(__file__), "assets", "images")
os.makedirs(ASSETS_DIR, exist_ok=True)

# 颜色定义
WHITE = (255, 255, 255)
BLACK = (0, 0, 0)
GRAY = (128, 128, 128)
DARK_GRAY = (64, 64, 64)
LIGHT_GRAY = (192, 192, 192)
RED = (255, 0, 0)
DARK_RED = (139, 0, 0)
BLUE = (0, 0, 255)
DARK_BLUE = (0, 0, 139)
GREEN = (0, 255, 0)
DARK_GREEN = (0, 139, 0)
YELLOW = (255, 255, 0)
GOLD = (255, 215, 0)
BROWN = (139, 69, 19)
LIGHT_BROWN = (210, 180, 140)
PURPLE = (128, 0, 128)
ORANGE = (255, 165, 0)
CYAN = (0, 255, 255)
DARK_CYAN = (0, 139, 139)

def draw_rounded_rect(surface, color, rect, radius=5):
    """绘制圆角矩形"""
    pygame.draw.rect(surface, color, rect.inflate(-radius*2, 0))
    pygame.draw.rect(surface, color, rect.inflate(0, -radius*2))
    pygame.draw.circle(surface, color, (rect.left+radius, rect.top+radius), radius)
    pygame.draw.circle(surface, color, (rect.right-radius, rect.top+radius), radius)
    pygame.draw.circle(surface, color, (rect.left+radius, rect.bottom-radius), radius)
    pygame.draw.circle(surface, color, (rect.right-radius, rect.bottom-radius), radius)

def generate_player():
    """生成玩家（特工）素材 - 俯视图"""
    size = 32
    surface = pygame.Surface((size, size), pygame.SRCALPHA)
    
    # 特工身体 - 黑色西装
    pygame.draw.circle(surface, DARK_GRAY, (size//2, size//2), 12)
    pygame.draw.circle(surface, BLACK, (size//2, size//2), 10)
    
    # 脸部方向指示 - 白色小点
    pygame.draw.circle(surface, WHITE, (size//2, size//2 - 8), 3)
    
    # 边缘轮廓
    pygame.draw.circle(surface, CYAN, (size//2, size//2), 12, 1)
    
    filepath = os.path.join(ASSETS_DIR, "player.png")
    pygame.image.save(surface, filepath)
    print(f"生成玩家素材: {filepath}")

def generate_guard():
    """生成守卫素材 - 俯视图"""
    size = 32
    surface = pygame.Surface((size, size), pygame.SRCALPHA)
    
    # 守卫身体 - 蓝色制服
    pygame.draw.circle(surface, DARK_BLUE, (size//2, size//2), 12)
    pygame.draw.circle(surface, BLUE, (size//2, size//2), 10)
    
    # 脸部方向指示 - 黄色小点
    pygame.draw.circle(surface, YELLOW, (size//2, size//2 - 8), 3)
    
    # 边缘轮廓
    pygame.draw.circle(surface, WHITE, (size//2, size//2), 12, 1)
    
    filepath = os.path.join(ASSETS_DIR, "guard.png")
    pygame.image.save(surface, filepath)
    print(f"生成守卫素材: {filepath}")

def generate_camera():
    """生成摄像头素材"""
    size = 32
    surface = pygame.Surface((size, size), pygame.SRCALPHA)
    
    # 摄像头主体
    pygame.draw.rect(surface, GRAY, (8, 8, 16, 16))
    pygame.draw.rect(surface, DARK_GRAY, (10, 10, 12, 12))
    
    # 镜头
    pygame.draw.circle(surface, BLACK, (size//2, size//2), 6)
    pygame.draw.circle(surface, RED, (size//2, size//2), 3)
    pygame.draw.circle(surface, WHITE, (size//2, size//2), 2)
    
    # 方向指示 - 箭头
    pygame.draw.polygon(surface, RED, [(16, 4), (12, 10), (20, 10)])
    
    filepath = os.path.join(ASSETS_DIR, "camera.png")
    pygame.image.save(surface, filepath)
    print(f"生成摄像头素材: {filepath}")

def generate_door(locked=True):
    """生成门素材"""
    size = 64
    surface = pygame.Surface((size, size), pygame.SRCALPHA)
    
    # 门框
    pygame.draw.rect(surface, BROWN, (0, 0, size, size), 4)
    
    # 门板
    if locked:
        pygame.draw.rect(surface, DARK_RED, (4, 4, size-8, size-8))
        # 锁
        pygame.draw.rect(surface, GOLD, (size//2 - 6, size//2 - 8, 12, 16))
        pygame.draw.rect(surface, BLACK, (size//2 - 2, size//2 - 2, 4, 8))
        filepath = os.path.join(ASSETS_DIR, "door_locked.png")
    else:
        pygame.draw.rect(surface, DARK_GREEN, (4, 4, size-8, size-8))
        # 开门指示
        pygame.draw.rect(surface, GREEN, (size//2 - 8, size//2 - 4, 16, 8))
        filepath = os.path.join(ASSETS_DIR, "door_open.png")
    
    print(f"生成门素材: {filepath}")
    pygame.image.save(surface, filepath)

def generate_key():
    """生成钥匙素材"""
    size = 32
    surface = pygame.Surface((size, size), pygame.SRCALPHA)
    
    # 钥匙头
    pygame.draw.circle(surface, GOLD, (10, size//2), 8)
    pygame.draw.circle(surface, BLACK, (10, size//2), 4)
    
    # 钥匙柄
    pygame.draw.rect(surface, GOLD, (16, size//2 - 3, 12, 6))
    
    # 钥匙齿
    pygame.draw.rect(surface, GOLD, (24, size//2 + 3, 4, 4))
    pygame.draw.rect(surface, GOLD, (28, size//2 + 3, 4, 4))
    pygame.draw.rect(surface, GOLD, (24, size//2 - 7, 4, 4))
    
    filepath = os.path.join(ASSETS_DIR, "key.png")
    pygame.image.save(surface, filepath)
    print(f"生成钥匙素材: {filepath}")

def generate_wall():
    """生成墙壁素材"""
    size = 64
    surface = pygame.Surface((size, size), pygame.SRCALPHA)
    
    # 砖墙纹理
    pygame.draw.rect(surface, DARK_GRAY, (0, 0, size, size))
    
    # 砖块图案
    brick_color = (100, 100, 100)
    mortar_color = (80, 80, 80)
    
    for row in range(4):
        offset = 0 if row % 2 == 0 else size//4
        for col in range(4):
            x = col * size//4 + offset - (size//4 if row % 2 else 0)
            y = row * size//4
            pygame.draw.rect(surface, brick_color, (x, y, size//4, size//4))
            pygame.draw.rect(surface, mortar_color, (x, y, size//4, size//4), 1)
    
    filepath = os.path.join(ASSETS_DIR, "wall.png")
    pygame.image.save(surface, filepath)
    print(f"生成墙壁素材: {filepath}")

def generate_floor():
    """生成地板素材"""
    size = 64
    surface = pygame.Surface((size, size), pygame.SRCALPHA)
    
    # 地板
    pygame.draw.rect(surface, LIGHT_BROWN, (0, 0, size, size))
    
    # 地板纹理
    for i in range(0, size, 16):
        pygame.draw.line(surface, BROWN, (i, 0), (i, size), 1)
        pygame.draw.line(surface, BROWN, (0, i), (size, i), 1)
    
    filepath = os.path.join(ASSETS_DIR, "floor.png")
    pygame.image.save(surface, filepath)
    print(f"生成地板素材: {filepath}")

def generate_hiding_spot():
    """生成躲藏区域素材（如柜子、植物）"""
    size = 64
    surface = pygame.Surface((size, size), pygame.SRCALPHA)
    
    # 柜子
    pygame.draw.rect(surface, BROWN, (8, 8, 48, 56))
    pygame.draw.rect(surface, DARK_GRAY, (12, 12, 40, 48))
    
    # 柜门
    pygame.draw.line(surface, BROWN, (32, 12), (32, 60), 2)
    
    # 门把手
    pygame.draw.circle(surface, GOLD, (24, 36), 3)
    pygame.draw.circle(surface, GOLD, (40, 36), 3)
    
    filepath = os.path.join(ASSETS_DIR, "hiding_spot.png")
    pygame.image.save(surface, filepath)
    print(f"生成躲藏区域素材: {filepath}")

def generate_exit():
    """生成出口/逃离目标素材"""
    size = 64
    surface = pygame.Surface((size, size), pygame.SRCALPHA)
    
    # 出口门
    pygame.draw.rect(surface, GREEN, (0, 0, size, size))
    pygame.draw.rect(surface, DARK_GREEN, (4, 4, size-8, size-8))
    
    # 出口标志
    font = pygame.font.SysFont("arial", 20, bold=True)
    text = font.render("EXIT", True, WHITE)
    text_rect = text.get_rect(center=(size//2, size//2))
    surface.blit(text, text_rect)
    
    # 箭头
    pygame.draw.polygon(surface, WHITE, [(size//2, size-12), (size//2-8, size-20), (size//2+8, size-20)])
    
    filepath = os.path.join(ASSETS_DIR, "exit.png")
    pygame.image.save(surface, filepath)
    print(f"生成出口素材: {filepath}")

def generate_alert_icon():
    """生成警戒图标"""
    size = 32
    surface = pygame.Surface((size, size), pygame.SRCALPHA)
    
    # 感叹号
    pygame.draw.polygon(surface, YELLOW, [(size//2, 4), (4, size-4), (size-4, size-4)])
    pygame.draw.polygon(surface, BLACK, [(size//2, 8), (8, size-8), (size-8, size-8)])
    
    # 感叹号主体
    pygame.draw.rect(surface, YELLOW, (size//2 - 2, 10, 4, 10))
    pygame.draw.circle(surface, YELLOW, (size//2, 24), 2)
    
    filepath = os.path.join(ASSETS_DIR, "alert_icon.png")
    pygame.image.save(surface, filepath)
    print(f"生成警戒图标: {filepath}")

def generate_attack_icon():
    """生成攻击图标"""
    size = 32
    surface = pygame.Surface((size, size), pygame.SRCALPHA)
    
    # 拳头图标
    pygame.draw.circle(surface, RED, (size//2, size//2), 12)
    pygame.draw.circle(surface, DARK_RED, (size//2, size//2), 8)
    
    # 拳头
    pygame.draw.rect(surface, WHITE, (10, 12, 12, 8))
    pygame.draw.rect(surface, WHITE, (10, 20, 12, 4))
    
    filepath = os.path.join(ASSETS_DIR, "attack_icon.png")
    pygame.image.save(surface, filepath)
    print(f"生成攻击图标: {filepath}")

def generate_map():
    """生成地图（地图显示的小图标）"""
    size = 128
    surface = pygame.Surface((size, size), pygame.SRCALPHA)
    
    # 背景
    pygame.draw.rect(surface, DARK_GRAY, (0, 0, size, size))
    
    # 简单的地图轮廓
    pygame.draw.rect(surface, LIGHT_GRAY, (8, 8, size-16, size-16), 2)
    
    # 示例路径
    pygame.draw.rect(surface, GRAY, (20, 20, 20, 20))
    pygame.draw.rect(surface, GRAY, (60, 20, 20, 20))
    pygame.draw.rect(surface, GRAY, (100, 20, 20, 20))
    pygame.draw.rect(surface, GRAY, (20, 60, 20, 20))
    pygame.draw.rect(surface, GRAY, (60, 60, 20, 20))
    pygame.draw.rect(surface, GRAY, (100, 60, 20, 20))
    pygame.draw.rect(surface, GRAY, (20, 100, 20, 20))
    pygame.draw.rect(surface, GRAY, (60, 100, 20, 20))
    pygame.draw.rect(surface, GRAY, (100, 100, 20, 20))
    
    filepath = os.path.join(ASSETS_DIR, "map_icon.png")
    pygame.image.save(surface, filepath)
    print(f"生成地图图标: {filepath}")

def main():
    """生成所有素材"""
    print("开始生成游戏素材...")
    
    # 生成所有素材
    generate_player()
    generate_guard()
    generate_camera()
    generate_door(locked=True)
    generate_door(locked=False)
    generate_key()
    generate_wall()
    generate_floor()
    generate_hiding_spot()
    generate_exit()
    generate_alert_icon()
    generate_attack_icon()
    generate_map()
    
    print("\n所有素材生成完成！")
    print(f"素材目录: {ASSETS_DIR}")

if __name__ == "__main__":
    main()
