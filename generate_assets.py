# -*- coding: utf-8 -*-
import pygame
import os
import math
import random

pygame.init()

ASSETS_DIR = os.path.join(os.path.dirname(__file__), "assets", "images")
os.makedirs(ASSETS_DIR, exist_ok=True)

WHITE = (255, 255, 255)
BLACK = (0, 0, 0)
GRAY = (128, 128, 128)
DARK_GRAY = (50, 50, 50)
LIGHT_GRAY = (180, 180, 180)
RED = (200, 0, 0)
DARK_RED = (100, 0, 0)
BLUE = (0, 100, 200)
DARK_BLUE = (0, 50, 100)
LIGHT_BLUE = (100, 180, 255)
GREEN = (0, 180, 0)
DARK_GREEN = (0, 100, 0)
YELLOW = (255, 220, 0)
GOLD = (218, 165, 32)
DARK_GOLD = (139, 105, 20)
BROWN = (101, 67, 33)
LIGHT_BROWN = (205, 175, 149)
DARK_BROWN = (60, 40, 20)
ORANGE = (255, 140, 0)
PURPLE = (128, 0, 128)
TEAL = (0, 128, 128)
MAROON = (128, 0, 0)
OLIVE = (128, 128, 0)
NAVY = (0, 0, 128)
MAGENTA = (255, 0, 255)
CYAN = (0, 255, 255)

def draw_shadow(surface, rect, shadow_color=(0, 0, 0, 100)):
    shadow_surface = pygame.Surface((surface.get_width(), surface.get_height()), pygame.SRCALPHA)
    pygame.draw.ellipse(shadow_surface, shadow_color, 
                       (rect.x - 2, rect.y + rect.height//2, rect.width + 4, rect.height//2))
    surface.blit(shadow_surface, (0, 0))

def draw_gradien_circle(surface, center, radius, color, highlight=True):
    for i in range(radius, 0, -1):
        shade = 1 - (i / radius) * 0.3
        current_color = (
            int(color[0] * shade),
            int(color[1] * shade),
            int(color[2] * shade)
        )
        pygame.draw.circle(surface, current_color, center, i)
    
    if highlight:
        highlight_pos = (center[0] - radius//3, center[1] - radius//3)
        pygame.draw.circle(surface, (255, 255, 255, 80), highlight_pos, radius//4)

def generate_player():
    """生成玩家（特工）素材 - 写实风格俯视图"""
    size = 40
    surface = pygame.Surface((size, size), pygame.SRCALPHA)
    center = (size//2, size//2)
    
    # 阴影
    pygame.draw.ellipse(surface, (0, 0, 0, 60), 
                       (center[0] - 14, center[1] + 6, 28, 12))
    
    # 身体（黑色西装）
    body_radius = 13
    for i in range(body_radius, 0, -1):
        shade = 1 - (i / body_radius) * 0.4
        color = (
            int(30 * shade),
            int(35 * shade),
            int(45 * shade)
        )
        pygame.draw.circle(surface, color, center, i)
    
    # 西装外套细节
    pygame.draw.circle(surface, (20, 25, 35), center, 11)
    pygame.draw.arc(surface, (40, 45, 55), 
                   (center[0] - 10, center[1] - 10, 20, 20),
                   math.pi * 0.2, math.pi * 0.8, 2)
    
    # 白衬衫领子
    pygame.draw.arc(surface, (240, 240, 245), 
                   (center[0] - 5, center[1] - 8, 10, 10),
                   math.pi * 0.15, math.pi * 0.85, 2)
    
    # 领带
    pygame.draw.polygon(surface, MAROON, [
        (center[0], center[1] - 6),
        (center[0] - 2, center[1] - 2),
        (center[0] + 2, center[1] - 2)
    ])
    pygame.draw.rect(surface, MAROON, (center[0] - 1, center[1] - 2, 2, 5))
    
    # 头部
    head_y = center[1] - 10
    pygame.draw.circle(surface, (220, 180, 150), (center[0], head_y), 6)
    pygame.draw.circle(surface, (200, 160, 130), (center[0], head_y), 5)
    
    # 头发（黑色短发）
    pygame.draw.arc(surface, (20, 20, 30),
                   (center[0] - 6, head_y - 6, 12, 10),
                   math.pi, 2 * math.pi, 3)
    
    # 脸部方向指示（白色小三角 - 表示前方）
    pygame.draw.polygon(surface, (255, 255, 255), [
        (center[0], center[1] - 16),
        (center[0] - 3, center[1] - 10),
        (center[0] + 3, center[1] - 10)
    ])
    
    # 边缘光晕（特工特效）
    for i in range(3):
        alpha = 50 - i * 15
        s = pygame.Surface((size, size), pygame.SRCALPHA)
        pygame.draw.circle(surface, (0, 200, 255, alpha), center, 15 + i, 1)
        surface.blit(s, (0, 0))
    
    filepath = os.path.join(ASSETS_DIR, "player.png")
    pygame.image.save(surface, filepath)
    print(f"生成玩家素材: {filepath}")

def generate_guard():
    """生成守卫素材 - 写实风格俯视图"""
    size = 40
    surface = pygame.Surface((size, size), pygame.SRCALPHA)
    center = (size//2, size//2)
    
    # 阴影
    pygame.draw.ellipse(surface, (0, 0, 0, 60), 
                       (center[0] - 14, center[1] + 6, 28, 12))
    
    # 身体（深蓝色制服）
    body_radius = 13
    for i in range(body_radius, 0, -1):
        shade = 1 - (i / body_radius) * 0.4
        color = (
            int(20 * shade),
            int(60 * shade),
            int(120 * shade)
        )
        pygame.draw.circle(surface, color, center, i)
    
    # 制服细节
    pygame.draw.circle(surface, (15, 50, 100), center, 11)
    
    # 肩章
    pygame.draw.rect(surface, GOLD, (center[0] - 10, center[1] - 5, 4, 2))
    pygame.draw.rect(surface, GOLD, (center[0] + 6, center[1] - 5, 4, 2))
    
    # 腰带
    pygame.draw.rect(surface, DARK_GRAY, (center[0] - 8, center[1] + 2, 16, 3))
    pygame.draw.rect(surface, GOLD, (center[0] - 2, center[1] + 2, 4, 3))
    
    # 头部
    head_y = center[1] - 10
    pygame.draw.circle(surface, (200, 160, 130), (center[0], head_y), 6)
    pygame.draw.circle(surface, (180, 140, 110), (center[0], head_y), 5)
    
    # 警帽
    pygame.draw.ellipse(surface, (15, 50, 100), 
                        (center[0] - 7, head_y - 5, 14, 6))
    pygame.draw.rect(surface, (10, 40, 80), 
                     (center[0] - 6, head_y - 7, 12, 4))
    pygame.draw.rect(surface, GOLD, 
                     (center[0] - 5, head_y - 5, 10, 1))
    
    # 帽徽
    pygame.draw.circle(surface, GOLD, (center[0], head_y - 3), 2)
    
    # 脸部方向指示（黄色小三角 - 表示前方）
    pygame.draw.polygon(surface, (255, 220, 0), [
        (center[0], center[1] - 16),
        (center[0] - 3, center[1] - 10),
        (center[0] + 3, center[1] - 10)
    ])
    
    # 边缘光环
    pygame.draw.circle(surface, (100, 150, 200), center, 15, 1)
    
    filepath = os.path.join(ASSETS_DIR, "guard.png")
    pygame.image.save(surface, filepath)
    print(f"生成守卫素材: {filepath}")

def generate_guard_stunned():
    """生成眩晕状态守卫素材"""
    size = 40
    surface = pygame.Surface((size, size), pygame.SRCALPHA)
    center = (size//2, size//2)
    
    # 灰色的守卫身体
    for i in range(13, 0, -1):
        shade = 1 - (i / 13) * 0.3
        color = (
            int(80 * shade),
            int(80 * shade),
            int(80 * shade)
        )
        pygame.draw.circle(surface, color, center, i)
    
    # 眩晕星星
    for i in range(3):
        angle = (i * 2 * math.pi / 3) + math.pi / 2
        star_x = center[0] + int(math.cos(angle) * 12)
        star_y = center[1] - 10 + int(math.sin(angle) * 5)
        pygame.draw.polygon(surface, YELLOW, [
            (star_x, star_y - 4),
            (star_x - 2, star_y),
            (star_x + 2, star_y)
        ])
        pygame.draw.polygon(surface, YELLOW, [
            (star_x, star_y + 4),
            (star_x - 2, star_y),
            (star_x + 2, star_y)
        ])
    
    filepath = os.path.join(ASSETS_DIR, "guard_stunned.png")
    pygame.image.save(surface, filepath)
    print(f"生成眩晕守卫素材: {filepath}")

def generate_camera():
    """生成摄像头素材 - 写实风格"""
    size = 40
    surface = pygame.Surface((size, size), pygame.SRCALPHA)
    center = (size//2, size//2)
    
    # 安装底座
    pygame.draw.rect(surface, DARK_GRAY, (center[0] - 6, center[1] - 2, 12, 10))
    pygame.draw.rect(surface, (80, 80, 80), (center[0] - 5, center[1] - 1, 10, 8))
    
    # 摄像头主体
    pygame.draw.ellipse(surface, GRAY, 
                        (center[0] - 10, center[1] - 12, 20, 14))
    pygame.draw.ellipse(surface, (100, 100, 100), 
                        (center[0] - 8, center[1] - 11, 16, 12))
    
    # 镜头
    pygame.draw.circle(surface, BLACK, (center[0], center[1] - 10), 5)
    pygame.draw.circle(surface, (20, 20, 30), (center[0], center[1] - 10), 4)
    
    # 镜头反光
    pygame.draw.circle(surface, (255, 255, 255, 100), 
                      (center[0] - 1, center[1] - 12), 1)
    
    # 红色指示灯
    pygame.draw.circle(surface, RED, (center[0] + 8, center[1] - 8), 2)
    
    # 方向指示（箭头向上）
    pygame.draw.polygon(surface, (0, 255, 0, 50), [
        (center[0], center[1] - 20),
        (center[0] - 4, center[1] - 14),
        (center[0] + 4, center[1] - 14)
    ])
    
    filepath = os.path.join(ASSETS_DIR, "camera.png")
    pygame.image.save(surface, filepath)
    print(f"生成摄像头素材: {filepath}")

def generate_key():
    """生成钥匙素材 - 写实风格"""
    size = 32
    surface = pygame.Surface((size, size), pygame.SRCALPHA)
    center = (size//2, size//2)
    
    # 钥匙主体 - 经典样式
    key_color = GOLD
    key_shadow = DARK_GOLD
    
    # 钥匙头（圆环）
    pygame.draw.circle(surface, key_color, (10, center[1]), 7)
    pygame.draw.circle(surface, key_shadow, (10, center[1]), 5)
    pygame.draw.circle(surface, BLACK, (10, center[1]), 3)
    
    # 高光
    pygame.draw.ellipse(surface, (255, 230, 150), 
                        (8, center[1] - 3, 4, 3))
    
    # 钥匙柄
    pygame.draw.rect(surface, key_color, (15, center[1] - 2, 12, 4))
    pygame.draw.rect(surface, (255, 230, 150), (15, center[1] - 2, 12, 1))
    
    # 钥匙齿
    teeth_positions = [
        (24, center[1] + 2, 3, 3),
        (27, center[1] + 2, 2, 2),
        (24, center[1] - 5, 3, 3),
        (27, center[1] - 4, 2, 2)
    ]
    for pos in teeth_positions:
        pygame.draw.rect(surface, key_color, pos)
        pygame.draw.rect(surface, key_shadow, (pos[0], pos[1] + pos[3]//2, pos[2], pos[3]//2))
    
    filepath = os.path.join(ASSETS_DIR, "key.png")
    pygame.image.save(surface, filepath)
    print(f"生成钥匙素材: {filepath}")

def generate_wall():
    """生成墙壁素材 - 写实砖墙风格"""
    size = 64
    surface = pygame.Surface((size, size), pygame.SRCALPHA)
    
    # 基础颜色
    base_brick = (150, 80, 60)
    dark_brick = (120, 60, 40)
    light_brick = (180, 100, 80)
    mortar = (160, 150, 140)
    
    # 填充背景（砂浆颜色）
    pygame.draw.rect(surface, mortar, (0, 0, size, size))
    
    # 绘制砖块
    brick_width = 32
    brick_height = 16
    mortar_size = 2
    
    for row in range(4):
        offset = brick_width // 2 if row % 2 == 1 else 0
        for col in range(3):
            x = col * brick_width + offset - (brick_width if row % 2 else 0)
            y = row * brick_height
            
            # 调整颜色让每块砖略有不同
            color_variation = random.randint(-15, 15)
            brick_color = (
                max(0, min(255, base_brick[0] + color_variation)),
                max(0, min(255, base_brick[1] + color_variation // 2)),
                max(0, min(255, base_brick[2] + color_variation // 2))
            )
            
            # 砖块主体
            pygame.draw.rect(surface, brick_color, 
                           (x + mortar_size, y + mortar_size, 
                            brick_width - mortar_size * 2, brick_height - mortar_size))
            
            # 砖块阴影
            pygame.draw.line(surface, dark_brick,
                           (x + mortar_size, y + brick_height - mortar_size - 1),
                           (x + brick_width - mortar_size, y + brick_height - mortar_size - 1), 2)
            pygame.draw.line(surface, dark_brick,
                           (x + brick_width - mortar_size - 1, y + mortar_size),
                           (x + brick_width - mortar_size - 1, y + brick_height - mortar_size), 2)
            
            # 砖块高光
            pygame.draw.line(surface, light_brick,
                           (x + mortar_size, y + mortar_size),
                           (x + brick_width - mortar_size, y + mortar_size), 1)
            pygame.draw.line(surface, light_brick,
                           (x + mortar_size, y + mortar_size),
                           (x + mortar_size, y + brick_height - mortar_size), 1)
    
    # 添加一些污渍和纹理
    for _ in range(5):
        spot_x = random.randint(0, size)
        spot_y = random.randint(0, size)
        spot_size = random.randint(2, 5)
        pygame.draw.circle(surface, (100, 60, 40, 50), (spot_x, spot_y), spot_size)
    
    filepath = os.path.join(ASSETS_DIR, "wall.png")
    pygame.image.save(surface, filepath)
    print(f"生成墙壁素材: {filepath}")

def generate_floor():
    """生成地板素材 - 写实瓷砖风格"""
    size = 64
    surface = pygame.Surface((size, size), pygame.SRCALPHA)
    
    # 瓷砖颜色
    tile_color = (200, 190, 170)
    tile_dark = (180, 170, 150)
    tile_light = (220, 210, 190)
    grout = (140, 130, 110)
    
    # 大瓷砖（4x4）
    tile_size = 32
    grout_size = 1
    
    for row in range(2):
        for col in range(2):
            x = col * tile_size
            y = row * tile_size
            
            # 交替颜色
            if (row + col) % 2 == 0:
                color = tile_color
            else:
                color = tile_dark
            
            # 瓷砖主体
            pygame.draw.rect(surface, color, 
                           (x + grout_size, y + grout_size,
                            tile_size - grout_size, tile_size - grout_size))
            
            # 瓷砖边框（勾缝）
            pygame.draw.rect(surface, grout, 
                           (x, y, tile_size, tile_size), grout_size)
            
            # 瓷砖高光
            pygame.draw.rect(surface, tile_light,
                           (x + grout_size + 2, y + grout_size + 2,
                            tile_size - grout_size - 10, 3))
    
    # 添加一些随机污渍
    for _ in range(3):
        spot_x = random.randint(5, size - 5)
        spot_y = random.randint(5, size - 5)
        spot_size = random.randint(1, 3)
        pygame.draw.circle(surface, (160, 150, 130), (spot_x, spot_y), spot_size)
    
    filepath = os.path.join(ASSETS_DIR, "floor.png")
    pygame.image.save(surface, filepath)
    print(f"生成地板素材: {filepath}")

def generate_hiding_spot():
    """生成躲藏区域素材 - 柜子"""
    size = 64
    surface = pygame.Surface((size, size), pygame.SRCALPHA)
    center = (size//2, size//2)
    
    # 阴影
    pygame.draw.ellipse(surface, (0, 0, 0, 50), 
                       (center[0] - 28, center[1] + 20, 56, 16))
    
    # 柜子主体 - 深木色
    cabinet_color = BROWN
    cabinet_dark = DARK_BROWN
    cabinet_light = LIGHT_BROWN
    
    # 柜子框架
    pygame.draw.rect(surface, cabinet_color, (8, 4, 48, 56))
    pygame.draw.rect(surface, cabinet_dark, (10, 6, 44, 52))
    
    # 柜门分隔
    pygame.draw.line(surface, cabinet_color, (32, 6), (32, 58), 2)
    
    # 左柜门
    pygame.draw.rect(surface, (90, 60, 30), (12, 8, 18, 48))
    pygame.draw.line(surface, cabinet_light, (14, 10), (14, 54), 1)
    
    # 右柜门
    pygame.draw.rect(surface, (90, 60, 30), (34, 8, 18, 48))
    pygame.draw.line(surface, cabinet_light, (36, 10), (36, 54), 1)
    
    # 门把手（金色）
    pygame.draw.ellipse(surface, GOLD, (24, 28, 4, 6))
    pygame.draw.ellipse(surface, GOLD, (36, 28, 4, 6))
    pygame.draw.ellipse(surface, (255, 230, 150), (24, 28, 2, 2))
    pygame.draw.ellipse(surface, (255, 230, 150), (36, 28, 2, 2))
    
    # 顶部装饰
    pygame.draw.rect(surface, cabinet_light, (8, 4, 48, 4))
    
    # 底部底座
    pygame.draw.rect(surface, cabinet_dark, (8, 56, 48, 4))
    
    # 添加一些纹理细节
    for y in range(15, 50, 10):
        pygame.draw.line(surface, (70, 45, 20), (14, y), (28, y), 1)
        pygame.draw.line(surface, (70, 45, 20), (36, y), (50, y), 1)
    
    filepath = os.path.join(ASSETS_DIR, "hiding_spot.png")
    pygame.image.save(surface, filepath)
    print(f"生成躲藏区域素材: {filepath}")

def generate_hiding_plant():
    """生成植物躲藏点素材"""
    size = 64
    surface = pygame.Surface((size, size), pygame.SRCALPHA)
    center = (size//2, size//2)
    
    # 阴影
    pygame.draw.ellipse(surface, (0, 0, 0, 40), 
                       (center[0] - 20, center[1] + 15, 40, 12))
    
    # 花盆
    pot_color = (180, 100, 60)
    pygame.draw.ellipse(surface, pot_color, (center[0] - 12, center[1] + 5, 24, 10))
    pygame.draw.rect(surface, pot_color, (center[0] - 10, center[1], 20, 15))
    pygame.draw.ellipse(surface, (160, 80, 50), (center[0] - 10, center[1] + 5, 20, 8))
    
    # 泥土
    pygame.draw.ellipse(surface, (60, 40, 20), (center[0] - 8, center[1] + 2, 16, 6))
    
    # 植物叶子（多层）
    leaf_colors = [
        (34, 139, 34),    # 森林绿
        (0, 128, 0),       # 绿色
        (46, 139, 87),     # 海绿色
        (107, 142, 35)     # 橄榄绿
    ]
    
    # 中心茎
    pygame.draw.rect(surface, (34, 139, 34), (center[0] - 2, center[1] - 15, 4, 20))
    
    # 叶子
    for i in range(8):
        angle = (i * 2 * math.pi / 8) + random.uniform(-0.2, 0.2)
        leaf_length = random.randint(15, 22)
        leaf_width = random.randint(6, 10)
        leaf_color = random.choice(leaf_colors)
        
        # 计算叶子位置
        start_x = center[0] + int(math.cos(angle) * 3)
        start_y = center[1] - 10 + int(math.sin(angle) * 3)
        
        # 绘制叶子（椭圆）
        leaf_surface = pygame.Surface((leaf_length * 2, leaf_width * 2), pygame.SRCALPHA)
        pygame.draw.ellipse(leaf_surface, leaf_color, 
                           (0, 0, leaf_length * 2, leaf_width * 2))
        leaf_surface = pygame.transform.rotate(leaf_surface, math.degrees(angle))
        
        # 计算位置
        rect = leaf_surface.get_rect(center=(start_x + leaf_length//2, start_y))
        surface.blit(leaf_surface, rect)
    
    filepath = os.path.join(ASSETS_DIR, "hiding_plant.png")
    pygame.image.save(surface, filepath)
    print(f"生成植物躲藏点素材: {filepath}")

def generate_hiding_crate():
    """生成木箱躲藏点素材"""
    size = 64
    surface = pygame.Surface((size, size), pygame.SRCALPHA)
    center = (size//2, size//2)
    
    # 阴影
    pygame.draw.ellipse(surface, (0, 0, 0, 50), 
                       (center[0] - 26, center[1] + 18, 52, 14))
    
    # 木箱颜色
    wood_color = (160, 120, 80)
    wood_dark = (120, 80, 50)
    wood_light = (200, 160, 120)
    
    # 箱子主体
    pygame.draw.rect(surface, wood_color, (10, 10, 44, 44))
    
    # 木板纹理
    for i in range(5):
        y = 14 + i * 10
        pygame.draw.line(surface, wood_dark, (12, y), (52, y), 1)
    
    # 箱子边框
    pygame.draw.rect(surface, wood_dark, (10, 10, 44, 44), 3)
    
    # 加固带（横向）
    pygame.draw.rect(surface, (100, 80, 60), (10, 25, 44, 4))
    pygame.draw.rect(surface, (100, 80, 60), (10, 40, 44, 4))
    
    # 加固带（纵向）
    pygame.draw.rect(surface, (100, 80, 60), (18, 10, 4, 44))
    pygame.draw.rect(surface, (100, 80, 60), (42, 10, 4, 44))
    
    # 阴影效果
    pygame.draw.line(surface, (80, 50, 30), (52, 13), (52, 51), 2)
    pygame.draw.line(surface, (80, 50, 30), (13, 51), (51, 51), 2)
    
    # 高光
    pygame.draw.line(surface, wood_light, (13, 13), (51, 13), 1)
    pygame.draw.line(surface, wood_light, (13, 13), (13, 24), 1)
    
    # 一些污渍
    pygame.draw.rect(surface, (140, 100, 60), (30, 15, 8, 6))
    
    filepath = os.path.join(ASSETS_DIR, "hiding_crate.png")
    pygame.image.save(surface, filepath)
    print(f"生成木箱躲藏点素材: {filepath}")

def generate_hiding_table():
    """生成桌子躲藏点素材"""
    size = 64
    surface = pygame.Surface((size, size), pygame.SRCALPHA)
    center = (size//2, size//2)
    
    # 阴影
    pygame.draw.ellipse(surface, (0, 0, 0, 40), 
                       (center[0] - 24, center[1] + 18, 48, 12))
    
    # 桌子颜色
    table_color = (139, 90, 43)
    table_dark = (101, 67, 33)
    table_light = (180, 130, 80)
    
    # 桌面
    pygame.draw.ellipse(surface, table_color, (8, 8, 48, 20))
    pygame.draw.ellipse(surface, table_dark, (10, 12, 44, 14))
    pygame.draw.ellipse(surface, table_light, (12, 10, 40, 6))
    
    # 桌腿
    leg_width = 6
    pygame.draw.rect(surface, table_dark, (16, 20, leg_width, 30))
    pygame.draw.rect(surface, table_dark, (42, 20, leg_width, 30))
    
    # 桌腿阴影
    pygame.draw.line(surface, (60, 40, 20), (20, 22), (20, 48), 1)
    pygame.draw.line(surface, (60, 40, 20), (46, 22), (46, 48), 1)
    
    # 桌子下的空间指示（半透明深色区域）
    pygame.draw.ellipse(surface, (0, 0, 0, 80), 
                       (center[0] - 18, center[1] + 10, 36, 10))
    
    filepath = os.path.join(ASSETS_DIR, "hiding_table.png")
    pygame.image.save(surface, filepath)
    print(f"生成桌子躲藏点素材: {filepath}")

def generate_door(locked=True):
    """生成门素材 - 写实风格"""
    size = 64
    surface = pygame.Surface((size, size), pygame.SRCALPHA)
    center = (size//2, size//2)
    
    if locked:
        # 锁着的门 - 铁门风格
        door_color = (100, 100, 110)
        door_dark = (70, 70, 80)
        door_light = (130, 130, 140)
        
        # 门框
        pygame.draw.rect(surface, door_dark, (2, 2, 60, 60))
        pygame.draw.rect(surface, door_color, (6, 6, 52, 52))
        
        # 金属门纹理
        for i in range(5):
            pygame.draw.line(surface, door_dark, (8, 10 + i * 12), (56, 10 + i * 12), 1)
        
        # 垂直加固条
        pygame.draw.rect(surface, door_dark, (20, 6, 4, 52))
        pygame.draw.rect(surface, door_dark, (40, 6, 4, 52))
        
        # 门锁（大锁）
        lock_color = DARK_RED
        pygame.draw.rect(surface, lock_color, (center[0] - 8, center[1] - 10, 16, 24))
        pygame.draw.rect(surface, (80, 0, 0), (center[0] - 6, center[1] - 8, 12, 20))
        
        # 锁孔
        pygame.draw.rect(surface, BLACK, (center[0] - 2, center[1] - 4, 4, 10))
        pygame.draw.circle(surface, BLACK, (center[0], center[1] - 6), 3)
        
        # 锁的高光
        pygame.draw.line(surface, (180, 0, 0), (center[0] - 6, center[1] - 8), 
                        (center[0] - 6, center[1] + 10), 1)
        
        filepath = os.path.join(ASSETS_DIR, "door_locked.png")
    else:
        # 打开的门 - 木门风格
        door_color = BROWN
        door_dark = DARK_BROWN
        door_light = LIGHT_BROWN
        
        # 门框
        pygame.draw.rect(surface, door_dark, (2, 2, 60, 60))
        
        # 打开的门（露出绿色出口指示）
        pygame.draw.rect(surface, (34, 139, 34), (8, 8, 48, 48))
        pygame.draw.rect(surface, (50, 180, 50), (12, 12, 40, 40))
        
        # 门（部分打开）
        pygame.draw.rect(surface, door_color, (8, 8, 16, 48))
        pygame.draw.rect(surface, door_dark, (8, 8, 16, 48), 2)
        
        # 门把手
        pygame.draw.circle(surface, GOLD, (20, 32), 3)
        
        # 出口文字
        font = pygame.font.SysFont("arial", 16, bold=True)
        text = font.render("EXIT", True, WHITE)
        text_rect = text.get_rect(center=(40, 32))
        
        # 绘制到临时表面以支持透明度
        temp_surface = pygame.Surface((48, 48), pygame.SRCALPHA)
        temp_surface.fill((50, 180, 50, 200))
        temp_surface.blit(text, text.get_rect(center=(24, 24)))
        surface.blit(temp_surface, (12, 12))
        
        filepath = os.path.join(ASSETS_DIR, "door_open.png")
    
    print(f"生成门素材: {filepath}")
    pygame.image.save(surface, filepath)

def generate_exit():
    """生成出口/逃离目标素材"""
    size = 64
    surface = pygame.Surface((size, size), pygame.SRCALPHA)
    center = (size//2, size//2)
    
    # 背景渐变
    for i in range(size, 0, -2):
        alpha = int(200 - (i / size) * 100)
        color = (
            int(34 * (i / size)),
            int(139 * (i / size)),
            int(34),
            alpha
        )
        s = pygame.Surface((size, size), pygame.SRCALPHA)
        pygame.draw.rect(s, color, ((size - i)//2, (size - i)//2, i, i))
        surface.blit(s, (0, 0))
    
    # 出口门
    pygame.draw.rect(surface, DARK_GREEN, (10, 8, 44, 48))
    pygame.draw.rect(surface, (50, 180, 50), (14, 12, 36, 40))
    
    # EXIT文字
    font = pygame.font.SysFont("arial", 20, bold=True)
    text = font.render("EXIT", True, WHITE)
    text_rect = text.get_rect(center=center)
    surface.blit(text, (text_rect.x, text_rect.y - 5))
    
    # 向下箭头
    pygame.draw.polygon(surface, WHITE, [
        (center[0], center[1] + 18),
        (center[0] - 10, center[1] + 8),
        (center[0] + 10, center[1] + 8)
    ])
    
    # 发光效果
    for i in range(3):
        s = pygame.Surface((size, size), pygame.SRCALPHA)
        pygame.draw.rect(s, (0, 255, 0, 30 - i * 10), 
                        (4 + i * 2, 4 + i * 2, 56 - i * 4, 56 - i * 4), 2)
        surface.blit(s, (0, 0))
    
    filepath = os.path.join(ASSETS_DIR, "exit.png")
    pygame.image.save(surface, filepath)
    print(f"生成出口素材: {filepath}")

def generate_alert_icon():
    """生成警戒图标"""
    size = 32
    surface = pygame.Surface((size, size), pygame.SRCALPHA)
    center = (size//2, size//2)
    
    # 三角形背景
    pygame.draw.polygon(surface, YELLOW, [
        (center[0], 2),
        (2, size - 2),
        (size - 2, size - 2)
    ])
    
    # 内部三角形
    pygame.draw.polygon(surface, BLACK, [
        (center[0], 6),
        (6, size - 6),
        (size - 6, size - 6)
    ])
    
    # 感叹号
    pygame.draw.rect(surface, YELLOW, (center[0] - 2, 10, 4, 10))
    pygame.draw.circle(surface, YELLOW, (center[0], 24), 3)
    
    # 高光
    pygame.draw.line(surface, (255, 255, 200), (center[0] - 4, 8), 
                    (center[0] - 4, 18), 1)
    
    filepath = os.path.join(ASSETS_DIR, "alert_icon.png")
    pygame.image.save(surface, filepath)
    print(f"生成警戒图标: {filepath}")

def generate_attack_icon():
    """生成攻击图标"""
    size = 32
    surface = pygame.Surface((size, size), pygame.SRCALPHA)
    center = (size//2, size//2)
    
    # 红色背景圆
    pygame.draw.circle(surface, DARK_RED, center, 14)
    pygame.draw.circle(surface, RED, center, 12)
    
    # 拳头图标
    fist_color = (255, 220, 180)
    
    # 拳头（简化表示）
    pygame.draw.ellipse(surface, fist_color, 
                        (center[0] - 8, center[1] - 4, 16, 12))
    
    # 手指
    for i in range(3):
        pygame.draw.rect(surface, fist_color,
                        (center[0] - 6 + i * 4, center[1] + 4, 3, 4))
    
    # 拇指
    pygame.draw.rect(surface, fist_color,
                    (center[0] - 10, center[1] - 2, 4, 6))
    
    # 攻击线条效果
    for i in range(3):
        angle = (i * 2 * math.pi / 3) - math.pi / 2
        start_r = 10
        end_r = 14
        start_pos = (
            center[0] + int(math.cos(angle) * start_r),
            center[1] + int(math.sin(angle) * start_r)
        )
        end_pos = (
            center[0] + int(math.cos(angle) * end_r),
            center[1] + int(math.sin(angle) * end_r)
        )
        pygame.draw.line(surface, (255, 255, 255), start_pos, end_pos, 2)
    
    filepath = os.path.join(ASSETS_DIR, "attack_icon.png")
    pygame.image.save(surface, filepath)
    print(f"生成攻击图标: {filepath}")

def generate_map():
    """生成地图图标"""
    size = 128
    surface = pygame.Surface((size, size), pygame.SRCALPHA)
    
    # 背景
    pygame.draw.rect(surface, (40, 40, 50), (0, 0, size, size))
    pygame.draw.rect(surface, (60, 60, 70), (4, 4, size - 8, size - 8))
    
    # 简单的地图图案
    colors = [
        (80, 80, 90),   # 墙壁
        (100, 100, 110), # 地板
        (34, 139, 34),   # 出口
    ]
    
    # 绘制网格
    for row in range(8):
        for col in range(8):
            x = 8 + col * 14
            y = 8 + row * 14
            if (row == 0 or row == 7 or col == 0 or col == 7):
                color = colors[0]
            elif (row == 6 and col == 6):
                color = colors[2]
            else:
                color = colors[1]
            pygame.draw.rect(surface, color, (x, y, 12, 12))
    
    # 玩家位置标记
    pygame.draw.circle(surface, CYAN, (22, 22), 4)
    
    filepath = os.path.join(ASSETS_DIR, "map_icon.png")
    pygame.image.save(surface, filepath)
    print(f"生成地图图标: {filepath}")

def generate_floor_office():
    """生成办公室地板素材"""
    size = 64
    surface = pygame.Surface((size, size), pygame.SRCALPHA)
    
    # 地毯样式
    base_color = (70, 60, 90)
    pattern_color = (60, 50, 80)
    accent_color = (80, 70, 100)
    
    # 基础
    pygame.draw.rect(surface, base_color, (0, 0, size, size))
    
    # 格子图案
    for row in range(4):
        for col in range(4):
            x = col * 16
            y = row * 16
            if (row + col) % 2 == 0:
                pygame.draw.rect(surface, pattern_color, (x, y, 16, 16))
    
    # 中心装饰
    pygame.draw.rect(surface, accent_color, (28, 28, 8, 8))
    
    filepath = os.path.join(ASSETS_DIR, "floor_office.png")
    pygame.image.save(surface, filepath)
    print(f"生成办公室地板素材: {filepath}")

def generate_floor_hall():
    """生成走廊地板素材"""
    size = 64
    surface = pygame.Surface((size, size), pygame.SRCALPHA)
    
    # 大理石/瓷砖样式
    base_color = (180, 170, 160)
    border_color = (150, 140, 130)
    accent_color = (200, 190, 180)
    
    pygame.draw.rect(surface, base_color, (0, 0, size, size))
    
    # 中心图案
    pygame.draw.rect(surface, accent_color, (8, 8, 48, 48))
    pygame.draw.rect(surface, border_color, (8, 8, 48, 48), 2)
    
    # 角落装饰
    corners = [(8, 8), (48, 8), (8, 48), (48, 48)]
    for cx, cy in corners:
        pygame.draw.rect(surface, border_color, (cx, cy, 8, 8))
    
    filepath = os.path.join(ASSETS_DIR, "floor_hall.png")
    pygame.image.save(surface, filepath)
    print(f"生成走廊地板素材: {filepath}")

def main():
    """生成所有素材"""
    print("开始生成游戏素材...")
    print("=" * 50)
    
    # 生成所有素材
    generate_player()
    generate_guard()
    generate_guard_stunned()
    generate_camera()
    generate_door(locked=True)
    generate_door(locked=False)
    generate_key()
    generate_wall()
    generate_floor()
    generate_floor_office()
    generate_floor_hall()
    generate_hiding_spot()
    generate_hiding_plant()
    generate_hiding_crate()
    generate_hiding_table()
    generate_exit()
    generate_alert_icon()
    generate_attack_icon()
    generate_map()
    
    print("\n" + "=" * 50)
    print("所有素材生成完成！")
    print(f"素材目录: {ASSETS_DIR}")
    print("\n新增素材类型:")
    print("  - 写实风格玩家（特工）")
    print("  - 写实风格守卫（带警帽）")
    print("  - 眩晕状态守卫")
    print("  - 4种躲藏点：柜子、植物、木箱、桌子")
    print("  - 3种地板：普通、办公室、走廊")

if __name__ == "__main__":
    main()
