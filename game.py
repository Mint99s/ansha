# -*- coding: utf-8 -*-
import pygame
import math
import settings
from sprites import (
    Player, Guard, Camera, Key, Door, Exit, 
    HidingSpot, HidingCabinet, HidingPlant, HidingCrate, HidingTable,
    Wall, Floor
)

class Game:
    """主游戏类"""
    def __init__(self, screen):
        self.screen = screen
        self.clock = pygame.time.Clock()
        self.game_state = settings.PLAYING
        self.font = None
        self.small_font = None
        
        # 游戏对象组
        self.all_sprites = pygame.sprite.Group()
        self.walls = pygame.sprite.Group()
        self.floors = pygame.sprite.Group()
        self.guards = pygame.sprite.Group()
        self.cameras = pygame.sprite.Group()
        self.hiding_spots = pygame.sprite.Group()
        self.doors = pygame.sprite.Group()
        self.keys = pygame.sprite.Group()
        self.exits = pygame.sprite.Group()
        
        # 玩家对象
        self.player = None
        
        # 游戏信息
        self.total_alert = 0
        self.keys_collected = 0
        self.guards_stunned = 0
        self.door_unlocked = False
        
        # 加载地图
        self._load_level(settings.LEVEL_1_MAP)
    
    def _load_level(self, map_data):
        """加载关卡"""
        guard_index = 0
        camera_index = 0
        
        for row_index, row in enumerate(map_data):
            for col_index, tile_type in enumerate(row):
                x = col_index * settings.TILE_SIZE
                y = row_index * settings.TILE_SIZE
                
                if tile_type == 0:  # 地板
                    floor = Floor(x, y)
                    self.floors.add(floor)
                    self.all_sprites.add(floor)
                
                elif tile_type == 1:  # 墙壁
                    wall = Wall(x, y)
                    self.walls.add(wall)
                    self.all_sprites.add(wall)
                
                elif tile_type == 2:  # 躲藏区域 - 柜子
                    floor = Floor(x, y)
                    self.floors.add(floor)
                    
                    hiding_spot = HidingCabinet(x, y)
                    self.hiding_spots.add(hiding_spot)
                    self.all_sprites.add(hiding_spot)
                
                elif tile_type == 3:  # 锁着的门
                    floor = Floor(x, y)
                    self.floors.add(floor)
                    
                    door = Door(x, y, locked=True)
                    self.doors.add(door)
                    self.all_sprites.add(door)
                
                elif tile_type == 4:  # 出口
                    floor = Floor(x, y)
                    self.floors.add(floor)
                    
                    exit_spot = Exit(x, y)
                    self.exits.add(exit_spot)
                    self.all_sprites.add(exit_spot)
                
                elif tile_type == 5:  # 玩家出生点
                    floor = Floor(x, y)
                    self.floors.add(floor)
                    
                    center_x = x + settings.TILE_SIZE // 2
                    center_y = y + settings.TILE_SIZE // 2
                    self.player = Player(center_x, center_y)
                    self.all_sprites.add(self.player)
                
                elif tile_type == 6:  # 守卫巡逻点（不创建瓦片，只是标记位置）
                    floor = Floor(x, y)
                    self.floors.add(floor)
                
                elif tile_type == 7:  # 钥匙位置
                    floor = Floor(x, y)
                    self.floors.add(floor)
                    
                    center_x = x + settings.TILE_SIZE // 2
                    center_y = y + settings.TILE_SIZE // 2
                    key = Key(center_x, center_y)
                    self.keys.add(key)
                    self.all_sprites.add(key)
                
                elif tile_type == 8:  # 摄像头位置
                    floor = Floor(x, y)
                    self.floors.add(floor)
                
                elif tile_type == 9:  # 躲藏区域 - 植物
                    floor = Floor(x, y)
                    self.floors.add(floor)
                    
                    hiding_spot = HidingPlant(x, y)
                    self.hiding_spots.add(hiding_spot)
                    self.all_sprites.add(hiding_spot)
                
                elif tile_type == 10:  # 躲藏区域 - 木箱
                    floor = Floor(x, y)
                    self.floors.add(floor)
                    
                    hiding_spot = HidingCrate(x, y)
                    self.hiding_spots.add(hiding_spot)
                    self.all_sprites.add(hiding_spot)
                
                elif tile_type == 11:  # 躲藏区域 - 桌子
                    floor = Floor(x, y)
                    self.floors.add(floor)
                    
                    hiding_spot = HidingTable(x, y)
                    self.hiding_spots.add(hiding_spot)
                    self.all_sprites.add(hiding_spot)
                
                elif tile_type == 12:  # 办公室地板
                    floor = Floor(x, y)
                    floor.image = settings.FLOOR_OFFICE_IMAGE
                    self.floors.add(floor)
                    self.all_sprites.add(floor)
                
                elif tile_type == 13:  # 走廊地板
                    floor = Floor(x, y)
                    floor.image = settings.FLOOR_HALL_IMAGE
                    self.floors.add(floor)
                    self.all_sprites.add(floor)
        
        # 创建守卫（根据巡逻路径）
        for patrol in settings.LEVEL_1_GUARD_PATROLS:
            if patrol:
                first_col, first_row = patrol[0]
                x = first_col * settings.TILE_SIZE + settings.TILE_SIZE // 2
                y = first_row * settings.TILE_SIZE + settings.TILE_SIZE // 2
                guard = Guard(x, y, patrol)
                self.guards.add(guard)
                self.all_sprites.add(guard)
        
        # 创建摄像头
        for cam_config in settings.LEVEL_1_CAMERAS:
            col, row = cam_config["pos"]
            x = col * settings.TILE_SIZE + settings.TILE_SIZE // 2
            y = row * settings.TILE_SIZE + settings.TILE_SIZE // 2
            camera = Camera(
                x, y,
                start_angle=cam_config["start_angle"],
                min_angle=cam_config["min_angle"],
                max_angle=cam_config["max_angle"]
            )
            self.cameras.add(camera)
            self.all_sprites.add(camera)
    
    def handle_events(self):
        """处理游戏事件"""
        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                return False
            
            if event.type == pygame.KEYDOWN:
                if event.key == pygame.K_ESCAPE:
                    if self.game_state == settings.PLAYING:
                        self.game_state = settings.PAUSED
                    elif self.game_state == settings.PAUSED:
                        self.game_state = settings.PLAYING
                
                # E键与门交互
                if event.key == pygame.K_e:
                    if self.player.has_key:
                        # 检查是否靠近锁着的门
                        for door in self.doors:
                            if door.is_locked():
                                distance = math.hypot(
                                    self.player.rect.centerx - door.rect.centerx,
                                    self.player.rect.centery - door.rect.centery
                                )
                                if distance < settings.TILE_SIZE * 1.5:
                                    door.unlock()
                                    self.player.use_key()
                                    self.door_unlocked = True
        
        return True
    
    def update(self):
        """更新游戏状态"""
        if self.game_state != settings.PLAYING:
            return
        
        # 更新玩家
        self.player.update(self.walls, self.doors, self.hiding_spots)
        
        # 更新守卫
        for guard in self.guards:
            guard.update(self.player, self.walls, self.hiding_spots)
            
            # 检查背后攻击
            if self.player.can_attack_guard(guard):
                guard.stun()
                self.guards_stunned += 1
            
            # 检查守卫是否抓到玩家
            if guard.state != 'stunned':
                if self.player.rect.colliderect(guard.rect):
                    self.game_state = settings.GAME_OVER
        
        # 更新摄像头
        for camera in self.cameras:
            camera.update(self.player, self.walls, self.hiding_spots)
        
        # 更新钥匙
        self.keys.update()
        
        # 更新出口
        self.exits.update()
        
        # 检查钥匙收集
        for key in self.keys:
            if not key.collected and self.player.rect.colliderect(key.rect):
                key.collected = True
                self.player.collect_key()
                key.kill()
                self.keys_collected += 1
        
        # 检查到达出口
        for exit_spot in self.exits:
            if self.player.rect.colliderect(exit_spot.rect):
                self.game_state = settings.VICTORY
        
        # 计算总警戒值
        self._calculate_total_alert()
    
    def _calculate_total_alert(self):
        """计算总警戒值"""
        total = 0
        for guard in self.guards:
            total += guard.alert_level
        for camera in self.cameras:
            total += camera.alert_level
        self.total_alert = total
    
    def draw(self):
        """绘制游戏画面"""
        # 填充背景
        self.screen.fill(settings.BLACK)
        
        # 绘制视野（先画，作为背景层）
        self._draw_vision_cones()
        
        # 绘制所有精灵（顺序重要）
        self.floors.draw(self.screen)
        self.walls.draw(self.screen)
        self.hiding_spots.draw(self.screen)
        self.doors.draw(self.screen)
        self.keys.draw(self.screen)
        self.exits.draw(self.screen)
        self.cameras.draw(self.screen)
        self.guards.draw(self.screen)
        self.screen.blit(self.player.image, self.player.rect)
        
        # 绘制UI
        self._draw_ui()
        
        # 绘制状态屏幕
        if self.game_state == settings.PAUSED:
            self._draw_pause_screen()
        elif self.game_state == settings.VICTORY:
            self._draw_victory_screen()
        elif self.game_state == settings.GAME_OVER:
            self._draw_game_over_screen()
    
    def _draw_vision_cones(self):
        """绘制视野扇形"""
        # 创建一个半透明的表面用于绘制视野
        vision_surface = pygame.Surface(
            (settings.SCREEN_WIDTH, settings.SCREEN_HEIGHT), 
            pygame.SRCALPHA
        )
        
        # 绘制守卫视野
        for guard in self.guards:
            if guard.state == 'stunned':
                continue
            
            points = self._get_vision_polygon(
                guard.rect.center,
                guard.angle,
                guard.vision_range,
                guard.vision_angle
            )
            
            # 根据警戒状态改变视野颜色
            if guard.state == 'patrol':
                color = (255, 255, 0, 50)  # 黄色半透明
            elif guard.state == 'alert':
                color = (255, 165, 0, 80)  # 橙色半透明
            else:  # chase
                color = (255, 0, 0, 100)  # 红色半透明
            
            if len(points) >= 3:
                pygame.draw.polygon(vision_surface, color, points)
        
        # 绘制摄像头视野
        for camera in self.cameras:
            points = self._get_vision_polygon(
                camera.rect.center,
                camera.angle,
                camera.vision_range,
                camera.vision_angle
            )
            
            if camera.state == 'alert':
                color = (255, 0, 0, 80)  # 红色半透明
            else:
                color = (0, 255, 0, 30)  # 绿色半透明
            
            if len(points) >= 3:
                pygame.draw.polygon(vision_surface, color, points)
        
        # 将视野表面绘制到主屏幕
        self.screen.blit(vision_surface, (0, 0))
    
    def _get_vision_polygon(self, center, angle, range_, angle_width):
        """获取视野扇形多边形点"""
        points = [center]
        
        # 转换角度（调整以匹配精灵的朝向）
        adjusted_angle = angle
        if center == self.player.rect.center:
            adjusted_angle += 90
        
        start_angle_rad = math.radians(adjusted_angle - angle_width / 2)
        end_angle_rad = math.radians(adjusted_angle + angle_width / 2)
        
        # 生成扇形边缘点
        num_points = 30
        angle_step = (end_angle_rad - start_angle_rad) / num_points
        
        for i in range(num_points + 1):
            current_angle = start_angle_rad + i * angle_step
            x = center[0] + math.cos(current_angle) * range_
            y = center[1] + math.sin(current_angle) * range_
            points.append((x, y))
        
        return points
    
    def _draw_ui(self):
        """绘制UI元素"""
        if self.font is None:
            self.font = pygame.font.SysFont("arial", 24, bold=True)
        if self.small_font is None:
            self.small_font = pygame.font.SysFont("arial", 18)
        
        # 警戒值条
        max_alert = settings.GUARD_ALERT_MAX * (len(self.guards) + len(self.cameras))
        alert_ratio = min(1.0, self.total_alert / max_alert) if max_alert > 0 else 0
        
        # 警戒值背景
        bar_width = 200
        bar_height = 20
        bar_x = 20
        bar_y = 20
        
        pygame.draw.rect(self.screen, settings.DARK_GRAY, 
                        (bar_x, bar_y, bar_width, bar_height))
        
        # 警戒值填充
        if alert_ratio < 0.3:
            fill_color = settings.GREEN
        elif alert_ratio < 0.6:
            fill_color = settings.YELLOW
        else:
            fill_color = settings.RED
        
        pygame.draw.rect(self.screen, fill_color,
                        (bar_x, bar_y, int(bar_width * alert_ratio), bar_height))
        
        # 警戒值边框
        pygame.draw.rect(self.screen, settings.WHITE,
                        (bar_x, bar_y, bar_width, bar_height), 2)
        
        # 警戒值文字
        alert_text = self.small_font.render("警戒值", True, settings.WHITE)
        self.screen.blit(alert_text, (bar_x, bar_y - 20))
        
        # 钥匙状态
        key_x = settings.SCREEN_WIDTH - 100
        key_y = 20
        
        if self.player.has_key:
            key_text = self.font.render("🔑 钥匙 x1", True, settings.GOLD)
        else:
            key_text = self.font.render("🔑 无钥匙", True, settings.GRAY)
        
        self.screen.blit(key_text, (key_x, key_y))
        
        # 躲藏状态
        if self.player.is_hiding:
            hide_text = self.font.render("躲藏中...", True, settings.CYAN)
            hide_rect = hide_text.get_rect(centerx=settings.SCREEN_WIDTH // 2, y=20)
            self.screen.blit(hide_text, hide_rect)
        
        # 攻击状态
        if self.player.attack_cooldown <= 0:
            attack_text = self.small_font.render("按 [空格] 背后攻击", True, settings.WHITE)
        else:
            attack_text = self.small_font.render("攻击冷却中...", True, settings.GRAY)
        
        attack_rect = attack_text.get_rect(centerx=settings.SCREEN_WIDTH // 2, 
                                           bottom=settings.SCREEN_HEIGHT - 10)
        self.screen.blit(attack_text, attack_rect)
        
        # 操作提示
        tips = [
            "WASD/方向键: 移动",
            "E: 使用钥匙开门",
            "空格: 背后攻击",
            "ESC: 暂停"
        ]
        
        for i, tip in enumerate(tips):
            tip_surface = self.small_font.render(tip, True, settings.LIGHT_GRAY)
            self.screen.blit(tip_surface, (20, settings.SCREEN_HEIGHT - 80 + i * 20))
    
    def _draw_pause_screen(self):
        """绘制暂停屏幕"""
        overlay = pygame.Surface(
            (settings.SCREEN_WIDTH, settings.SCREEN_HEIGHT), 
            pygame.SRCALPHA
        )
        pygame.draw.rect(overlay, (0, 0, 0, 128), 
                        (0, 0, settings.SCREEN_WIDTH, settings.SCREEN_HEIGHT))
        self.screen.blit(overlay, (0, 0))
        
        pause_text = self.font.render("游戏暂停 - 按 ESC 继续", True, settings.WHITE)
        pause_rect = pause_text.get_rect(center=(settings.SCREEN_WIDTH // 2, 
                                                  settings.SCREEN_HEIGHT // 2))
        self.screen.blit(pause_text, pause_rect)
    
    def _draw_victory_screen(self):
        """绘制胜利屏幕"""
        overlay = pygame.Surface(
            (settings.SCREEN_WIDTH, settings.SCREEN_HEIGHT), 
            pygame.SRCALPHA
        )
        pygame.draw.rect(overlay, (0, 100, 0, 192), 
                        (0, 0, settings.SCREEN_WIDTH, settings.SCREEN_HEIGHT))
        self.screen.blit(overlay, (0, 0))
        
        victory_text = self.font.render("任务完成！成功逃离！", True, settings.GREEN)
        victory_rect = victory_text.get_rect(center=(settings.SCREEN_WIDTH // 2, 
                                                      settings.SCREEN_HEIGHT // 2 - 40))
        self.screen.blit(victory_text, victory_rect)
        
        stats_text = self.small_font.render(
            f"收集钥匙: {self.keys_collected} | 击晕守卫: {self.guards_stunned}",
            True, settings.WHITE
        )
        stats_rect = stats_text.get_rect(center=(settings.SCREEN_WIDTH // 2, 
                                                   settings.SCREEN_HEIGHT // 2 + 20))
        self.screen.blit(stats_text, stats_rect)
        
        restart_text = self.small_font.render("按 R 重新开始", True, settings.WHITE)
        restart_rect = restart_text.get_rect(center=(settings.SCREEN_WIDTH // 2, 
                                                      settings.SCREEN_HEIGHT // 2 + 60))
        self.screen.blit(restart_text, restart_rect)
    
    def _draw_game_over_screen(self):
        """绘制游戏结束屏幕"""
        overlay = pygame.Surface(
            (settings.SCREEN_WIDTH, settings.SCREEN_HEIGHT), 
            pygame.SRCALPHA
        )
        pygame.draw.rect(overlay, (100, 0, 0, 192), 
                        (0, 0, settings.SCREEN_WIDTH, settings.SCREEN_HEIGHT))
        self.screen.blit(overlay, (0, 0))
        
        game_over_text = self.font.render("任务失败！被发现了！", True, settings.RED)
        game_over_rect = game_over_text.get_rect(center=(settings.SCREEN_WIDTH // 2, 
                                                          settings.SCREEN_HEIGHT // 2))
        self.screen.blit(game_over_text, game_over_rect)
        
        restart_text = self.small_font.render("按 R 重新开始", True, settings.WHITE)
        restart_rect = restart_text.get_rect(center=(settings.SCREEN_WIDTH // 2, 
                                                      settings.SCREEN_HEIGHT // 2 + 40))
        self.screen.blit(restart_text, restart_rect)
    
    def restart(self):
        """重新开始游戏"""
        # 清空所有组
        self.all_sprites.empty()
        self.walls.empty()
        self.floors.empty()
        self.guards.empty()
        self.cameras.empty()
        self.hiding_spots.empty()
        self.doors.empty()
        self.keys.empty()
        self.exits.empty()
        
        # 重置游戏状态
        self.game_state = settings.PLAYING
        self.player = None
        self.total_alert = 0
        self.keys_collected = 0
        self.guards_stunned = 0
        self.door_unlocked = False
        
        # 重新加载关卡
        self._load_level(settings.LEVEL_1_MAP)
    
    def run(self):
        """主游戏循环"""
        running = True
        while running:
            # 处理事件
            running = self.handle_events()
            
            # 检查重新开始
            keys = pygame.key.get_pressed()
            if keys[pygame.K_r]:
                if self.game_state in [settings.VICTORY, settings.GAME_OVER]:
                    self.restart()
            
            # 更新游戏
            self.update()
            
            # 绘制画面
            self.draw()
            
            # 刷新显示
            pygame.display.flip()
            
            # 控制帧率
            self.clock.tick(settings.FPS)
        
        pygame.quit()
