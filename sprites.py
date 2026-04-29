# -*- coding: utf-8 -*-
import pygame
import math
import settings

class Tile(pygame.sprite.Sprite):
    """基础地图瓦片类"""
    def __init__(self, x, y, image):
        super().__init__()
        self.image = image
        self.rect = self.image.get_rect(topleft=(x, y))

class Wall(Tile):
    """墙壁类 - 不可穿过"""
    def __init__(self, x, y):
        super().__init__(x, y, settings.WALL_IMAGE)

class Floor(Tile):
    """地板类 - 可穿过"""
    def __init__(self, x, y):
        super().__init__(x, y, settings.FLOOR_IMAGE)

class HidingSpot(pygame.sprite.Sprite):
    """躲藏区域基类"""
    def __init__(self, x, y, image=None):
        super().__init__()
        if image is None:
            image = settings.HIDING_SPOT_IMAGE
        self.image = image
        self.rect = self.image.get_rect(topleft=(x, y))
        self.can_hide = True

class HidingCabinet(HidingSpot):
    """柜子躲藏点"""
    def __init__(self, x, y):
        super().__init__(x, y, settings.HIDING_SPOT_IMAGE)

class HidingPlant(HidingSpot):
    """植物躲藏点"""
    def __init__(self, x, y):
        super().__init__(x, y, settings.HIDING_PLANT_IMAGE)

class HidingCrate(HidingSpot):
    """木箱躲藏点"""
    def __init__(self, x, y):
        super().__init__(x, y, settings.HIDING_CRATE_IMAGE)

class HidingTable(HidingSpot):
    """桌子躲藏点"""
    def __init__(self, x, y):
        super().__init__(x, y, settings.HIDING_TABLE_IMAGE)

class Door(pygame.sprite.Sprite):
    """门类"""
    def __init__(self, x, y, locked=True):
        super().__init__()
        self.locked = locked
        self._update_image()
        self.rect = self.image.get_rect(topleft=(x, y))
    
    def _update_image(self):
        if self.locked:
            self.image = settings.DOOR_LOCKED_IMAGE
        else:
            self.image = settings.DOOR_OPEN_IMAGE
    
    def unlock(self):
        """解锁门"""
        self.locked = False
        self._update_image()
    
    def is_locked(self):
        return self.locked

class Key(pygame.sprite.Sprite):
    """钥匙类"""
    def __init__(self, x, y):
        super().__init__()
        self.original_image = settings.KEY_IMAGE
        self.image = self.original_image.copy()
        self.rect = self.image.get_rect(center=(x, y))
        self.float_offset = 0
        self.float_speed = 0.05
        self.collected = False
    
    def update(self):
        """钥匙上下浮动动画"""
        if not self.collected:
            self.float_offset += self.float_speed
            # 浮动效果
            offset_y = math.sin(self.float_offset) * 3
            # 旋转效果
            angle = self.float_offset * 50
            center = self.rect.center
            self.image = pygame.transform.rotate(self.original_image, angle)
            self.rect = self.image.get_rect(center=(center[0], center[1] + offset_y))

class Exit(pygame.sprite.Sprite):
    """出口类 - 逃离目标"""
    def __init__(self, x, y):
        super().__init__()
        self.image = settings.EXIT_IMAGE
        self.rect = self.image.get_rect(topleft=(x, y))
        self.pulse_offset = 0
        self.original_image = self.image.copy()
    
    def update(self):
        """出口脉冲动画"""
        self.pulse_offset += 0.05
        # 轻微的颜色变化
        scale = 1 + math.sin(self.pulse_offset) * 0.05
        center = self.rect.center
        scaled_size = (int(self.original_image.get_width() * scale), 
                       int(self.original_image.get_height() * scale))
        self.image = pygame.transform.scale(self.original_image, scaled_size)
        self.rect = self.image.get_rect(center=center)

class Player(pygame.sprite.Sprite):
    """玩家（特工）类"""
    def __init__(self, x, y):
        super().__init__()
        self.original_image = settings.PLAYER_IMAGE
        self.image = self.original_image.copy()
        self.rect = self.image.get_rect(center=(x, y))
        self.velocity = pygame.math.Vector2(0, 0)
        self.angle = 0  # 朝向角度（度）
        self.has_key = False
        self.is_hiding = False
        self.can_attack = False
        self.attack_cooldown = 0
        self.ATTACK_COOLDOWN_MAX = 60  # 攻击冷却时间（帧）
        self.is_attacking = False
        self.attack_frame = 0
    
    def get_input(self):
        """获取键盘输入"""
        keys = pygame.key.get_pressed()
        self.velocity.x = 0
        self.velocity.y = 0
        
        # 移动输入
        if keys[pygame.K_w] or keys[pygame.K_UP]:
            self.velocity.y = -1
        if keys[pygame.K_s] or keys[pygame.K_DOWN]:
            self.velocity.y = 1
        if keys[pygame.K_a] or keys[pygame.K_LEFT]:
            self.velocity.x = -1
        if keys[pygame.K_d] or keys[pygame.K_RIGHT]:
            self.velocity.x = 1
        
        # 归一化速度（防止斜向移动更快）
        if self.velocity.length() > 0:
            self.velocity.normalize_ip()
            self.velocity *= settings.PLAYER_SPEED
            # 更新朝向
            self.angle = math.degrees(math.atan2(self.velocity.y, self.velocity.x)) - 90
        
        # 攻击输入
        if keys[pygame.K_SPACE] and self.attack_cooldown <= 0:
            self.is_attacking = True
            self.attack_frame = 0
            self.attack_cooldown = self.ATTACK_COOLDOWN_MAX
    
    def update(self, walls, doors, hiding_spots):
        """更新玩家状态"""
        self.get_input()
        
        # 更新冷却
        if self.attack_cooldown > 0:
            self.attack_cooldown -= 1
        
        # 更新攻击状态
        if self.is_attacking:
            self.attack_frame += 1
            if self.attack_frame >= 15:
                self.is_attacking = False
        
        # 水平移动和碰撞检测
        self.rect.x += self.velocity.x
        self._check_collision(walls, 'horizontal')
        self._check_door_collision(doors, 'horizontal')
        
        # 垂直移动和碰撞检测
        self.rect.y += self.velocity.y
        self._check_collision(walls, 'vertical')
        self._check_door_collision(doors, 'vertical')
        
        # 检查是否在躲藏区域
        self.is_hiding = self.rect.collidelist([h.rect for h in hiding_spots]) != -1
        
        # 旋转图片
        self._rotate_image()
    
    def _rotate_image(self):
        """根据角度旋转图片"""
        center = self.rect.center
        self.image = pygame.transform.rotate(self.original_image, -self.angle)
        self.rect = self.image.get_rect(center=center)
    
    def _check_collision(self, walls, direction):
        """检查与墙壁的碰撞"""
        for wall in walls:
            if self.rect.colliderect(wall.rect):
                if direction == 'horizontal':
                    if self.velocity.x > 0:
                        self.rect.right = wall.rect.left
                    else:
                        self.rect.left = wall.rect.right
                    self.velocity.x = 0
                else:  # vertical
                    if self.velocity.y > 0:
                        self.rect.bottom = wall.rect.top
                    else:
                        self.rect.top = wall.rect.bottom
                    self.velocity.y = 0
    
    def _check_door_collision(self, doors, direction):
        """检查与门的碰撞"""
        for door in doors:
            if door.is_locked() and self.rect.colliderect(door.rect):
                if direction == 'horizontal':
                    if self.velocity.x > 0:
                        self.rect.right = door.rect.left
                    else:
                        self.rect.left = door.rect.right
                    self.velocity.x = 0
                else:  # vertical
                    if self.velocity.y > 0:
                        self.rect.bottom = door.rect.top
                    else:
                        self.rect.top = door.rect.bottom
                    self.velocity.y = 0
    
    def get_attack_direction(self):
        """获取攻击方向的向量"""
        radians = math.radians(self.angle + 90)
        return pygame.math.Vector2(math.cos(radians), math.sin(radians))
    
    def can_attack_guard(self, guard):
        """检查是否可以从背后攻击守卫"""
        if not self.is_attacking:
            return False
        
        # 计算距离
        player_pos = pygame.math.Vector2(self.rect.center)
        guard_pos = pygame.math.Vector2(guard.rect.center)
        distance = player_pos.distance_to(guard_pos)
        
        if distance > settings.PLAYER_ATTACK_RANGE:
            return False
        
        # 计算玩家是否在守卫背后
        # 获取守卫朝向向量
        guard_angle_rad = math.radians(guard.angle + 90)
        guard_direction = pygame.math.Vector2(math.cos(guard_angle_rad), math.sin(guard_angle_rad))
        
        # 从守卫指向玩家的向量
        to_player = player_pos - guard_pos
        to_player.normalize_ip()
        
        # 计算角度差（点积）
        dot_product = guard_direction.dot(to_player)
        
        # 如果玩家在守卫背后（角度差 > 90度，即 dot_product < 0）
        # 同时玩家朝向守卫
        player_to_guard = guard_pos - player_pos
        player_to_guard.normalize_ip()
        attack_direction = self.get_attack_direction()
        player_facing_guard = attack_direction.dot(player_to_guard) > 0.5
        
        # 背后攻击：玩家在守卫背后，且玩家朝向守卫
        return dot_product < 0 and player_facing_guard
    
    def collect_key(self):
        """收集钥匙"""
        self.has_key = True
    
    def use_key(self):
        """使用钥匙开门"""
        if self.has_key:
            self.has_key = False
            return True
        return False

class Guard(pygame.sprite.Sprite):
    """守卫类"""
    def __init__(self, x, y, patrol_points=None):
        super().__init__()
        self.original_image = settings.GUARD_IMAGE
        self.image = self.original_image.copy()
        self.rect = self.image.get_rect(center=(x, y))
        
        # 巡逻点列表（行列坐标）
        self.patrol_points = patrol_points or []
        self.current_patrol_index = 0
        self.patrol_delay = 0
        self.angle = 0  # 朝向角度（度）
        
        # 状态
        self.state = 'patrol'  # 'patrol', 'alert', 'chase', 'stunned'
        self.alert_level = 0
        self.stun_timer = 0
        
        # 视野相关
        self.vision_range = settings.GUARD_VISION_RANGE
        self.vision_angle = settings.GUARD_VISION_ANGLE
        
        # 速度
        self.speed = settings.GUARD_SPEED
        self.chase_speed = settings.GUARD_SPEED * 1.5
        
        # 目标
        self.target_pos = None
        self.last_seen_player_pos = None
    
    def update(self, player, walls, hiding_spots):
        """更新守卫状态"""
        if self.state == 'stunned':
            self.stun_timer -= 1
            if self.stun_timer <= 0:
                self.state = 'patrol'
                self.alert_level = 0
            return
        
        # 检查视野
        can_see_player = self._can_see_player(player, walls, hiding_spots)
        
        if can_see_player:
            if self.state == 'patrol':
                self.state = 'alert'
                self.alert_level = min(settings.GUARD_ALERT_MAX, 
                                       self.alert_level + settings.GUARD_ALERT_INCREASE)
                self.last_seen_player_pos = player.rect.center
            elif self.state == 'alert':
                self.alert_level = min(settings.GUARD_ALERT_MAX, 
                                       self.alert_level + settings.GUARD_ALERT_INCREASE)
                if self.alert_level >= settings.GUARD_ALERT_THRESHOLD:
                    self.state = 'chase'
                    self.last_seen_player_pos = player.rect.center
            elif self.state == 'chase':
                self.last_seen_player_pos = player.rect.center
        else:
            # 没有看到玩家
            if self.state == 'alert':
                self.alert_level = max(0, self.alert_level - settings.GUARD_ALERT_DECREASE)
                if self.alert_level <= 0:
                    self.state = 'patrol'
            elif self.state == 'chase':
                # 继续追踪最后看到的位置
                pass
        
        # 根据状态行动
        if self.state == 'patrol':
            self._patrol()
        elif self.state == 'alert':
            # 警戒状态：朝向玩家方向
            self._look_at(player.rect.center)
        elif self.state == 'chase':
            self._chase(walls)
        
        # 旋转图片
        self._rotate_image()
    
    def _patrol(self):
        """巡逻行为"""
        if not self.patrol_points:
            return
        
        if self.patrol_delay > 0:
            self.patrol_delay -= 1
            return
        
        # 获取当前巡逻目标
        patrol_col, patrol_row = self.patrol_points[self.current_patrol_index]
        target_x = patrol_col * settings.TILE_SIZE + settings.TILE_SIZE // 2
        target_y = patrol_row * settings.TILE_SIZE + settings.TILE_SIZE // 2
        
        # 计算方向
        dx = target_x - self.rect.centerx
        dy = target_y - self.rect.centery
        distance = math.sqrt(dx * dx + dy * dy)
        
        if distance < 5:
            # 到达巡逻点，等待后切换到下一个
            self.patrol_delay = settings.GUARD_PATROL_DELAY
            self.current_patrol_index = (self.current_patrol_index + 1) % len(self.patrol_points)
        else:
            # 移动向巡逻点
            self.angle = math.degrees(math.atan2(dy, dx)) - 90
            self.rect.centerx += (dx / distance) * self.speed
            self.rect.centery += (dy / distance) * self.speed
    
    def _chase(self, walls):
        """追踪行为"""
        if self.last_seen_player_pos is None:
            self.state = 'patrol'
            return
        
        # 计算到最后看到位置的方向
        dx = self.last_seen_player_pos[0] - self.rect.centerx
        dy = self.last_seen_player_pos[1] - self.rect.centery
        distance = math.sqrt(dx * dx + dy * dy)
        
        if distance < 10:
            # 到达最后看到的位置，失去目标
            self.last_seen_player_pos = None
            self.state = 'alert'
            self.alert_level = settings.GUARD_ALERT_THRESHOLD // 2
        else:
            # 移动向目标
            self.angle = math.degrees(math.atan2(dy, dx)) - 90
            # 简单的移动，不考虑复杂寻路
            move_x = (dx / distance) * self.chase_speed
            move_y = (dy / distance) * self.chase_speed
            
            # 尝试移动并检测碰撞
            old_x, old_y = self.rect.center
            
            self.rect.centerx += move_x
            if self._check_wall_collision(walls):
                self.rect.centerx = old_x
            
            self.rect.centery += move_y
            if self._check_wall_collision(walls):
                self.rect.centery = old_y
    
    def _check_wall_collision(self, walls):
        """检查是否与墙壁碰撞"""
        for wall in walls:
            if self.rect.colliderect(wall.rect):
                return True
        return False
    
    def _look_at(self, target_pos):
        """朝向目标位置"""
        dx = target_pos[0] - self.rect.centerx
        dy = target_pos[1] - self.rect.centery
        self.angle = math.degrees(math.atan2(dy, dx)) - 90
    
    def _rotate_image(self):
        """根据角度旋转图片"""
        center = self.rect.center
        self.image = pygame.transform.rotate(self.original_image, -self.angle)
        self.rect = self.image.get_rect(center=center)
    
    def _can_see_player(self, player, walls, hiding_spots):
        """检查是否能看到玩家"""
        # 如果玩家在躲藏，看不到
        if player.is_hiding:
            return False
        
        # 计算距离
        player_pos = pygame.math.Vector2(player.rect.center)
        guard_pos = pygame.math.Vector2(self.rect.center)
        distance = guard_pos.distance_to(player_pos)
        
        if distance > self.vision_range:
            return False
        
        # 检查是否在视野扇形内
        to_player = player_pos - guard_pos
        to_player.normalize_ip()
        
        # 守卫朝向向量
        guard_angle_rad = math.radians(self.angle + 90)
        guard_direction = pygame.math.Vector2(math.cos(guard_angle_rad), math.sin(guard_angle_rad))
        
        # 计算角度差
        dot_product = guard_direction.dot(to_player)
        angle_to_player = math.degrees(math.acos(max(-1, min(1, dot_product))))
        
        if angle_to_player > self.vision_angle / 2:
            return False
        
        # 检查视线是否被墙壁阻挡
        return self._check_line_of_sight(player_pos, guard_pos, walls)
    
    def _check_line_of_sight(self, player_pos, guard_pos, walls):
        """检查视线是否被墙壁阻挡"""
        # 使用 Bresenham 直线算法检查路径上的点
        x1, y1 = int(guard_pos.x), int(guard_pos.y)
        x2, y2 = int(player_pos.x), int(player_pos.y)
        
        dx = abs(x2 - x1)
        dy = abs(y2 - y1)
        sx = 1 if x1 < x2 else -1
        sy = 1 if y1 < y2 else -1
        err = dx - dy
        
        x, y = x1, y1
        while True:
            # 检查当前点是否在任何墙内
            for wall in walls:
                if wall.rect.collidepoint(x, y):
                    return False
            
            if x == x2 and y == y2:
                break
            
            e2 = 2 * err
            if e2 > -dy:
                err -= dy
                x += sx
            if e2 < dx:
                err += dx
                y += sy
        
        return True
    
    def stun(self, duration=180):
        """眩晕守卫（被攻击后）"""
        self.state = 'stunned'
        self.stun_timer = duration
        self.alert_level = 0
    
    def get_alert_color(self):
        """根据警戒级别返回颜色"""
        if self.state == 'stunned':
            return settings.DARK_GRAY
        elif self.state == 'patrol':
            return settings.BLUE
        elif self.state == 'alert':
            # 从蓝色渐变到橙色
            ratio = self.alert_level / settings.GUARD_ALERT_THRESHOLD
            r = int(0 + ratio * 255)
            g = int(0 + ratio * 165)
            b = int(255 - ratio * 255)
            return (r, g, b)
        elif self.state == 'chase':
            return settings.RED
        return settings.WHITE

class Camera(pygame.sprite.Sprite):
    """摄像头类"""
    def __init__(self, x, y, start_angle=90, min_angle=45, max_angle=135):
        super().__init__()
        self.original_image = settings.CAMERA_IMAGE
        self.image = self.original_image.copy()
        self.rect = self.image.get_rect(center=(x, y))
        
        # 角度设置
        self.angle = start_angle
        self.start_angle = start_angle
        self.min_angle = min_angle
        self.max_angle = max_angle
        self.rotation_speed = settings.CAMERA_ROTATION_SPEED
        self.rotation_direction = 1  # 1 = 增加角度，-1 = 减少角度
        
        # 视野设置
        self.vision_range = settings.CAMERA_VISION_RANGE
        self.vision_angle = settings.CAMERA_VISION_ANGLE
        
        # 警戒状态
        self.alert_level = 0
        self.state = 'idle'  # 'idle', 'alert'
    
    def update(self, player, walls, hiding_spots):
        """更新摄像头状态"""
        # 旋转摄像头
        self.angle += self.rotation_speed * self.rotation_direction
        
        if self.angle >= self.max_angle:
            self.angle = self.max_angle
            self.rotation_direction = -1
        elif self.angle <= self.min_angle:
            self.angle = self.min_angle
            self.rotation_direction = 1
        
        # 检查视野
        can_see_player = self._can_see_player(player, walls, hiding_spots)
        
        if can_see_player:
            self.state = 'alert'
            self.alert_level = min(100, self.alert_level + settings.CAMERA_ALERT_INCREASE)
        else:
            self.alert_level = max(0, self.alert_level - 1)
            if self.alert_level <= 0:
                self.state = 'idle'
        
        # 旋转图片
        self._rotate_image()
    
    def _rotate_image(self):
        """根据角度旋转图片"""
        center = self.rect.center
        # 摄像头图片默认向上，需要调整角度
        adjusted_angle = self.angle - 90
        self.image = pygame.transform.rotate(self.original_image, -adjusted_angle)
        self.rect = self.image.get_rect(center=center)
    
    def _can_see_player(self, player, walls, hiding_spots):
        """检查是否能看到玩家"""
        # 如果玩家在躲藏，看不到
        if player.is_hiding:
            return False
        
        # 计算距离
        player_pos = pygame.math.Vector2(player.rect.center)
        camera_pos = pygame.math.Vector2(self.rect.center)
        distance = camera_pos.distance_to(player_pos)
        
        if distance > self.vision_range:
            return False
        
        # 检查是否在视野扇形内
        to_player = player_pos - camera_pos
        to_player.normalize_ip()
        
        # 摄像头朝向向量
        camera_angle_rad = math.radians(self.angle)
        camera_direction = pygame.math.Vector2(math.cos(camera_angle_rad), math.sin(camera_angle_rad))
        
        # 计算角度差
        dot_product = camera_direction.dot(to_player)
        angle_to_player = math.degrees(math.acos(max(-1, min(1, dot_product))))
        
        if angle_to_player > self.vision_angle / 2:
            return False
        
        # 检查视线是否被墙壁阻挡（简化版本）
        return self._check_line_of_sight(player_pos, camera_pos, walls)
    
    def _check_line_of_sight(self, player_pos, camera_pos, walls):
        """检查视线是否被墙壁阻挡"""
        x1, y1 = int(camera_pos.x), int(camera_pos.y)
        x2, y2 = int(player_pos.x), int(player_pos.y)
        
        dx = abs(x2 - x1)
        dy = abs(y2 - y1)
        sx = 1 if x1 < x2 else -1
        sy = 1 if y1 < y2 else -1
        err = dx - dy
        
        x, y = x1, y1
        while True:
            for wall in walls:
                if wall.rect.collidepoint(x, y):
                    return False
            
            if x == x2 and y == y2:
                break
            
            e2 = 2 * err
            if e2 > -dy:
                err -= dy
                x += sx
            if e2 < dx:
                err += dx
                y += sy
        
        return True
    
    def get_alert_color(self):
        """返回警戒颜色"""
        if self.state == 'alert':
            return settings.RED
        return settings.GREEN
    
    def get_vision_polygon(self):
        """获取视野扇形多边形点（用于绘制）"""
        center = self.rect.center
        points = [center]
        
        start_angle = math.radians(self.angle - self.vision_angle / 2)
        end_angle = math.radians(self.angle + self.vision_angle / 2)
        
        # 生成扇形边缘点
        num_points = 20
        angle_step = (end_angle - start_angle) / num_points
        
        for i in range(num_points + 1):
            angle = start_angle + i * angle_step
            x = center[0] + math.cos(angle) * self.vision_range
            y = center[1] + math.sin(angle) * self.vision_range
            points.append((x, y))
        
        return points
