# -*- coding: utf-8 -*-
import pygame
import sys
import os

# 确保当前工作目录正确
os.chdir(os.path.dirname(os.path.abspath(__file__)))

# 导入游戏模块
import settings
from game import Game

def main():
    """主函数"""
    # 初始化Pygame
    pygame.init()
    
    # 设置窗口
    screen = pygame.display.set_mode((settings.SCREEN_WIDTH, settings.SCREEN_HEIGHT))
    pygame.display.set_caption("潜入特工 - Stealth Agent")
    
    # 设置图标（如果有的话）
    try:
        icon_path = os.path.join(settings.IMAGES_DIR, "player.png")
        if os.path.exists(icon_path):
            icon = pygame.image.load(icon_path).convert_alpha()
            pygame.display.set_icon(icon)
    except Exception as e:
        print(f"无法设置图标: {e}")
    
    # 加载所有游戏图片
    try:
        settings.load_all_images()
    except Exception as e:
        print(f"加载图片时出错: {e}")
        # 尝试生成素材
        try:
            print("正在尝试生成游戏素材...")
            import generate_assets
            generate_assets.main()
            # 重新加载
            settings.load_all_images()
        except Exception as e2:
            print(f"生成素材失败: {e2}")
            print("游戏无法正常启动，请检查Pygame是否正确安装。")
            sys.exit(1)
    
    # 创建游戏对象
    game = Game(screen)
    
    # 打印操作说明
    print("=" * 50)
    print("潜入特工 - Stealth Agent")
    print("=" * 50)
    print("操作说明:")
    print("  - WASD / 方向键: 移动角色")
    print("  - 空格键: 背后攻击（需要在守卫背后）")
    print("  - E键: 使用钥匙开门")
    print("  - ESC键: 暂停游戏")
    print("  - R键: 胜利/失败后重新开始")
    print("=" * 50)
    print("游戏目标:")
    print("  1. 收集钥匙（金色图标）")
    print("  2. 躲避守卫的视野（黄色扇形区域）")
    print("  3. 躲避摄像头的视野（绿色扇形区域）")
    print("  4. 可以躲在柜子里（棕色柜子图标）")
    print("  5. 用钥匙打开红色的门")
    print("  6. 到达绿色出口完成任务！")
    print("=" * 50)
    print("提示: 守卫警戒值过高会开始追击！")
    
    # 启动游戏循环
    try:
        game.run()
    except KeyboardInterrupt:
        print("\n游戏被用户中断")
    except Exception as e:
        print(f"游戏运行出错: {e}")
        import traceback
        traceback.print_exc()
    finally:
        pygame.quit()
        sys.exit()

if __name__ == "__main__":
    main()
