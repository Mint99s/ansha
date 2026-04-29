# -*- coding: utf-8 -*-
import os
import pygame

# 游戏基础设置
SCREEN_WIDTH = 1280
SCREEN_HEIGHT = 720
FPS = 60
TILE_SIZE = 64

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
ORANGE = (255, 165, 0)
PURPLE = (128, 0, 128)
CYAN = (0, 255, 255)

# 游戏状态
MENU = 0
PLAYING = 1
PAUSED = 2
VICTORY = 3
GAME_OVER = 4

# 玩家设置
PLAYER_SPEED = 3
PLAYER_ATTACK_RANGE = 50
PLAYER_ATTACK_ANGLE = 45  # 背后攻击角度

# 守卫设置
GUARD_SPEED = 1.5
GUARD_VISION_RANGE = 150
GUARD_VISION_ANGLE = 60  # 扇形视野角度
GUARD_ALERT_INCREASE = 2  # 每帧警戒值增加量
GUARD_ALERT_DECREASE = 1  # 每帧警戒值减少量
GUARD_ALERT_MAX = 100
GUARD_ALERT_THRESHOLD = 30  # 警戒阈值，超过后开始追踪
GUARD_PATROL_DELAY = 120  # 巡逻停留时间（帧）

# 摄像头设置
CAMERA_VISION_RANGE = 200
CAMERA_VISION_ANGLE = 90
CAMERA_ROTATION_SPEED = 0.5  # 度/帧
CAMERA_ALERT_INCREASE = 3

# 地图图例
# 0 = 地板
# 1 = 墙壁
# 2 = 躲藏区域
# 3 = 锁着的门
# 4 = 出口
# 5 = 玩家出生点
# 6 = 守卫巡逻点
# 7 = 钥匙位置
# 8 = 摄像头位置

# 关卡1地图 (20x11)
LEVEL_1_MAP = [
    [1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1],
    [1, 0, 0, 0, 0, 1, 0, 0, 0, 0, 0, 0, 0, 0, 1, 0, 0, 0, 0, 1],
    [1, 5, 0, 2, 0, 1, 0, 6, 0, 0, 0, 0, 6, 0, 1, 0, 2, 0, 0, 1],
    [1, 0, 0, 0, 0, 1, 0, 0, 0, 0, 0, 0, 0, 0, 3, 0, 0, 0, 0, 1],
    [1, 0, 0, 0, 0, 0, 0, 0, 0, 1, 1, 0, 0, 0, 0, 0, 0, 0, 7, 1],
    [1, 8, 0, 0, 0, 0, 0, 0, 0, 1, 1, 0, 0, 0, 0, 0, 0, 0, 0, 1],
    [1, 0, 0, 0, 0, 1, 0, 0, 0, 0, 0, 0, 0, 6, 1, 0, 0, 0, 0, 1],
    [1, 0, 2, 0, 0, 1, 0, 6, 0, 0, 0, 0, 0, 0, 1, 0, 0, 2, 0, 1],
    [1, 0, 0, 0, 0, 1, 0, 0, 0, 0, 0, 0, 0, 0, 1, 0, 0, 0, 0, 1],
    [1, 0, 0, 0, 0, 1, 0, 0, 0, 0, 0, 0, 0, 0, 1, 0, 0, 0, 4, 1],
    [1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1]
]

# 守卫巡逻路径定义 (关卡1)
# 每个守卫的巡逻点列表 (行列坐标)
LEVEL_1_GUARD_PATROLS = [
    # 守卫1：左上区域巡逻
    [(7, 2), (7, 3), (7, 4), (7, 3)],
    # 守卫2：右上区域巡逻
    [(12, 2), (12, 3), (12, 4), (12, 3)],
    # 守卫3：右下区域巡逻
    [(7, 7), (7, 6), (7, 5), (7, 6)],
    # 守卫4：右下区域巡逻2
    [(13, 6), (13, 7), (13, 8), (13, 7)]
]

# 摄像头设置 (关卡1)
# 每个摄像头的初始位置、角度、旋转范围
LEVEL_1_CAMERAS = [
    {
        "pos": (1, 5),  # 行列坐标
        "start_angle": 90,  # 初始角度（度）
        "min_angle": 45,    # 最小角度
        "max_angle": 135    # 最大角度
    }
]

# 素材路径
ASSETS_DIR = os.path.join(os.path.dirname(__file__), "assets")
IMAGES_DIR = os.path.join(ASSETS_DIR, "images")

# 加载图片的辅助函数
def load_image(filename, scale=None):
    filepath = os.path.join(IMAGES_DIR, filename)
    if not os.path.exists(filepath):
        print(f"警告: 找不到图片文件 {filepath}")
        # 创建一个默认的矩形
        surface = pygame.Surface((32, 32), pygame.SRCALPHA)
        pygame.draw.rect(surface, (255, 0, 255), (0, 0, 32, 32))
        return surface
    
    image = pygame.image.load(filepath).convert_alpha()
    if scale:
        image = pygame.transform.scale(image, scale)
    return image

# 预加载的图片（在game.py中加载）
PLAYER_IMAGE = None
GUARD_IMAGE = None
CAMERA_IMAGE = None
KEY_IMAGE = None
WALL_IMAGE = None
FLOOR_IMAGE = None
HIDING_SPOT_IMAGE = None
DOOR_LOCKED_IMAGE = None
DOOR_OPEN_IMAGE = None
EXIT_IMAGE = None
ALERT_ICON = None
ATTACK_ICON = None

def load_all_images():
    """加载所有游戏图片"""
    global PLAYER_IMAGE, GUARD_IMAGE, CAMERA_IMAGE, KEY_IMAGE
    global WALL_IMAGE, FLOOR_IMAGE, HIDING_SPOT_IMAGE
    global DOOR_LOCKED_IMAGE, DOOR_OPEN_IMAGE, EXIT_IMAGE
    global ALERT_ICON, ATTACK_ICON
    
    PLAYER_IMAGE = load_image("player.png")
    GUARD_IMAGE = load_image("guard.png")
    CAMERA_IMAGE = load_image("camera.png")
    KEY_IMAGE = load_image("key.png")
    WALL_IMAGE = load_image("wall.png", (TILE_SIZE, TILE_SIZE))
    FLOOR_IMAGE = load_image("floor.png", (TILE_SIZE, TILE_SIZE))
    HIDING_SPOT_IMAGE = load_image("hiding_spot.png", (TILE_SIZE, TILE_SIZE))
    DOOR_LOCKED_IMAGE = load_image("door_locked.png", (TILE_SIZE, TILE_SIZE))
    DOOR_OPEN_IMAGE = load_image("door_open.png", (TILE_SIZE, TILE_SIZE))
    EXIT_IMAGE = load_image("exit.png", (TILE_SIZE, TILE_SIZE))
    ALERT_ICON = load_image("alert_icon.png")
    ATTACK_ICON = load_image("attack_icon.png")
