# -*- coding: utf-8 -*-
import os
import pygame

# 游戏基础设置
SCREEN_WIDTH = 1408
SCREEN_HEIGHT = 832
FPS = 60
TILE_SIZE = 64

# 颜色定义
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

# 游戏状态
MENU = 0
PLAYING = 1
PAUSED = 2
VICTORY = 3
GAME_OVER = 4

# 玩家设置
PLAYER_SPEED = 3.2
PLAYER_ATTACK_RANGE = 55
PLAYER_ATTACK_ANGLE = 50  # 背后攻击角度

# 守卫设置
GUARD_SPEED = 1.3
GUARD_VISION_RANGE = 140
GUARD_VISION_ANGLE = 55  # 扇形视野角度
GUARD_ALERT_INCREASE = 2  # 每帧警戒值增加量
GUARD_ALERT_DECREASE = 1  # 每帧警戒值减少量
GUARD_ALERT_MAX = 100
GUARD_ALERT_THRESHOLD = 35  # 警戒阈值，超过后开始追踪
GUARD_PATROL_DELAY = 100  # 巡逻停留时间（帧）

# 摄像头设置
CAMERA_VISION_RANGE = 180
CAMERA_VISION_ANGLE = 85
CAMERA_ROTATION_SPEED = 0.4  # 度/帧
CAMERA_ALERT_INCREASE = 3

# 地图图例
# 0 = 地板
# 1 = 墙壁
# 2 = 躲藏区域 - 柜子
# 3 = 锁着的门
# 4 = 出口
# 5 = 玩家出生点
# 6 = 守卫巡逻点
# 7 = 钥匙位置
# 8 = 摄像头位置
# 9 = 躲藏区域 - 植物
# A (10) = 躲藏区域 - 木箱
# B (11) = 躲藏区域 - 桌子
# C (12) = 办公室地板
# D (13) = 走廊地板

# 关卡1地图 (22x13) - 更大、更复杂的地图
LEVEL_1_MAP = [
    [1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1],
    [1, 5, 0, 0, 9, 1, 0, 0, 0, 0, 0, 0, 0, 0, 0, 1, 0, 0, 0, 0, 0, 1],
    [1, 0, 0, 0, 0, 1, 0, 6, 0, 0, 0, 0, 0, 6, 0, 1, 0, 0, 2, 0, 0, 1],
    [1, 0, 2, 0, 0, 1, 0, 0, 0, 0, 0, 0, 0, 0, 0, 3, 0, 0, 0, 0, 0, 1],
    [1, 0, 0, 0, 0, 0, 0, 0, 0, 1, 1, 1, 0, 0, 0, 0, 0, 0, 0, 10, 0, 1],
    [1, 8, 0, 0, 0, 0, 0, 0, 0, 1, 1, 1, 0, 0, 0, 0, 0, 0, 0, 0, 0, 1],
    [1, 0, 0, 0, 0, 1, 0, 0, 0, 0, 0, 0, 0, 0, 0, 1, 0, 0, 0, 0, 7, 1],
    [1, 0, 11, 0, 0, 1, 0, 6, 0, 0, 0, 0, 6, 0, 0, 1, 0, 9, 0, 0, 0, 1],
    [1, 0, 0, 0, 0, 1, 0, 0, 0, 0, 0, 0, 0, 0, 0, 1, 0, 0, 0, 0, 0, 1],
    [1, 0, 0, 0, 0, 1, 0, 0, 0, 0, 0, 0, 0, 0, 0, 1, 0, 2, 0, 10, 0, 1],
    [1, 0, 9, 0, 0, 1, 0, 0, 0, 0, 11, 0, 0, 0, 0, 1, 0, 0, 0, 0, 0, 1],
    [1, 0, 0, 0, 0, 1, 0, 0, 0, 0, 0, 0, 0, 0, 0, 1, 0, 0, 11, 0, 4, 1],
    [1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1]
]

# 守卫巡逻路径定义 (关卡1)
# 每个守卫的巡逻点列表 (行列坐标)
LEVEL_1_GUARD_PATROLS = [
    # 守卫1：左上区域巡逻
    [(7, 2), (7, 3), (7, 4), (7, 5), (7, 4), (7, 3)],
    # 守卫2：中上区域巡逻
    [(13, 2), (13, 3), (13, 4), (13, 3)],
    # 守卫3：左下区域巡逻
    [(7, 7), (7, 6), (7, 5), (7, 6)],
    # 守卫4：中下区域巡逻
    [(12, 7), (12, 8), (12, 9), (12, 10), (12, 9), (12, 8)],
    # 守卫5：右下区域巡逻
    [(18, 9), (18, 10), (18, 11), (18, 10)],
    # 守卫6：右侧走廊巡逻
    [(17, 7), (17, 8), (17, 9), (17, 8)]
]

# 摄像头设置 (关卡1)
# 每个摄像头的初始位置、角度、旋转范围
LEVEL_1_CAMERAS = [
    {
        "pos": (1, 5),  # 行列坐标
        "start_angle": 90,  # 初始角度（度）
        "min_angle": 30,    # 最小角度
        "max_angle": 150    # 最大角度
    },
    {
        "pos": (10, 4),  # 中间区域
        "start_angle": 180,
        "min_angle": 135,
        "max_angle": 225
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
GUARD_STUNNED_IMAGE = None
CAMERA_IMAGE = None
KEY_IMAGE = None
WALL_IMAGE = None
FLOOR_IMAGE = None
FLOOR_OFFICE_IMAGE = None
FLOOR_HALL_IMAGE = None
HIDING_SPOT_IMAGE = None  # 柜子
HIDING_PLANT_IMAGE = None  # 植物
HIDING_CRATE_IMAGE = None  # 木箱
HIDING_TABLE_IMAGE = None  # 桌子
DOOR_LOCKED_IMAGE = None
DOOR_OPEN_IMAGE = None
EXIT_IMAGE = None
ALERT_ICON = None
ATTACK_ICON = None

# 中文字体列表（按优先级排序）
# Windows系统常用中文字体
CHINESE_FONTS = [
    "Microsoft YaHei",      # 微软雅黑（推荐）
    "SimHei",                # 黑体
    "SimSun",                # 宋体
    "KaiTi",                 # 楷体
    "FangSong",              # 仿宋
    "NSimSun",               # 新宋体
    "MingLiU",               # 细明体
    "PMingLiU",              # 新细明体
    "Arial Unicode MS",      # Arial Unicode（备用）
]

def get_chinese_font(size, bold=False):
    """获取支持中文的字体
    
    尝试按优先级加载中文字体，如果都失败则返回默认字体
    """
    for font_name in CHINESE_FONTS:
        try:
            font = pygame.font.SysFont(font_name, size, bold=bold)
            # 测试是否能渲染中文
            test_surface = font.render("测试", True, (255, 255, 255))
            # 如果能成功渲染，返回这个字体
            return font
        except:
            continue
    
    # 如果所有中文字体都失败，尝试使用默认字体
    try:
        return pygame.font.SysFont("arial", size, bold=bold)
    except:
        # 最后尝试使用 pygame 默认字体
        return pygame.font.Font(None, size)

def load_all_images():
    """加载所有游戏图片"""
    global PLAYER_IMAGE, GUARD_IMAGE, GUARD_STUNNED_IMAGE, CAMERA_IMAGE, KEY_IMAGE
    global WALL_IMAGE, FLOOR_IMAGE, FLOOR_OFFICE_IMAGE, FLOOR_HALL_IMAGE
    global HIDING_SPOT_IMAGE, HIDING_PLANT_IMAGE, HIDING_CRATE_IMAGE, HIDING_TABLE_IMAGE
    global DOOR_LOCKED_IMAGE, DOOR_OPEN_IMAGE, EXIT_IMAGE
    global ALERT_ICON, ATTACK_ICON
    
    PLAYER_IMAGE = load_image("player.png")
    GUARD_IMAGE = load_image("guard.png")
    GUARD_STUNNED_IMAGE = load_image("guard_stunned.png")
    CAMERA_IMAGE = load_image("camera.png")
    KEY_IMAGE = load_image("key.png")
    WALL_IMAGE = load_image("wall.png", (TILE_SIZE, TILE_SIZE))
    FLOOR_IMAGE = load_image("floor.png", (TILE_SIZE, TILE_SIZE))
    
    # 尝试加载新的地板类型，如果不存在就使用默认地板
    try:
        FLOOR_OFFICE_IMAGE = load_image("floor_office.png", (TILE_SIZE, TILE_SIZE))
    except:
        FLOOR_OFFICE_IMAGE = FLOOR_IMAGE
    
    try:
        FLOOR_HALL_IMAGE = load_image("floor_hall.png", (TILE_SIZE, TILE_SIZE))
    except:
        FLOOR_HALL_IMAGE = FLOOR_IMAGE
    
    HIDING_SPOT_IMAGE = load_image("hiding_spot.png", (TILE_SIZE, TILE_SIZE))
    
    # 尝试加载新的躲藏点类型
    try:
        HIDING_PLANT_IMAGE = load_image("hiding_plant.png", (TILE_SIZE, TILE_SIZE))
    except:
        HIDING_PLANT_IMAGE = HIDING_SPOT_IMAGE
    
    try:
        HIDING_CRATE_IMAGE = load_image("hiding_crate.png", (TILE_SIZE, TILE_SIZE))
    except:
        HIDING_CRATE_IMAGE = HIDING_SPOT_IMAGE
    
    try:
        HIDING_TABLE_IMAGE = load_image("hiding_table.png", (TILE_SIZE, TILE_SIZE))
    except:
        HIDING_TABLE_IMAGE = HIDING_SPOT_IMAGE
    
    DOOR_LOCKED_IMAGE = load_image("door_locked.png", (TILE_SIZE, TILE_SIZE))
    DOOR_OPEN_IMAGE = load_image("door_open.png", (TILE_SIZE, TILE_SIZE))
    EXIT_IMAGE = load_image("exit.png", (TILE_SIZE, TILE_SIZE))
    ALERT_ICON = load_image("alert_icon.png")
    ATTACK_ICON = load_image("attack_icon.png")
