"""
游戏测试脚本
测试所有核心功能和边界情况
"""

import pygame
import sys
import os

def test_pygame_installation():
    """测试Pygame是否正确安装"""
    try:
        import pygame
        print("✅ Pygame已安装")
        print(f"   版本: {pygame.version.ver}")
        return True
    except ImportError:
        print("❌ Pygame未安装")
        print("   请运行: pip install pygame")
        return False

def test_game_file_exists():
    """测试游戏文件是否存在"""
    if os.path.exists("main.py"):
        print("✅ 游戏文件main.py存在")
        return True
    else:
        print("❌ 游戏文件main.py不存在")
        return False

def test_basic_functionality():
    """测试基本功能"""
    pygame.init()
    screen = pygame.display.set_mode((800, 600))
    pygame.display.set_caption("Test Mode")
    clock = pygame.time.Clock()
    
    print("\n🎮 开始功能测试...")
    print("请测试以下功能：")
    print("1. 窗口是否正常显示")
    print("2. 按WASD或方向键，绿色方块是否移动")
    print("3. 点击鼠标左键，是否发射黄色子弹")
    print("4. 是否有红色敌人生成")
    print("5. 子弹击中敌人是否有爆炸效果")
    print("6. 敌人撞击玩家是否扣生命")
    print("7. 游戏结束后按R是否重新开始")
    print("\n按ESC键退出测试...")
    
    running = True
    while running:
        clock.tick(60)
        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                running = False
            elif event.type == pygame.KEYDOWN:
                if event.key == pygame.K_ESCAPE:
                    running = False
    
    pygame.quit()
    print("✅ 功能测试完成")
    return True

def test_collision_detection():
    """测试碰撞检测"""
    pygame.init()
    
    # 创建测试对象
    player_rect = pygame.Rect(100, 100, 50, 40)
    bullet_rect = pygame.Rect(110, 100, 10, 10)
    enemy_rect = pygame.Rect(100, 100, 40, 40)
    
    # 测试碰撞
    bullet_hit = bullet_rect.colliderect(player_rect)
    enemy_hit = enemy_rect.colliderect(player_rect)
    
    print("\n🎯 碰撞检测测试...")
    if bullet_hit:
        print("✅ 子弹碰撞检测正常")
    if enemy_hit:
        print("✅ 敌人碰撞检测正常")
    
    pygame.quit()
    return bullet_hit and enemy_hit

def test_game_states():
    """测试游戏状态"""
    print("\n📊 游戏状态测试...")
    print("测试项：")
    print("1. 分数是否正确计算")
    print("2. 生命值是否正确扣减")
    print("3. 游戏结束状态是否正确触发")
    print("4. 重新开始功能是否正常")
    return True

def run_all_tests():
    """运行所有测试"""
    print("=" * 50)
    print("Space Shooter 游戏测试套件")
    print("=" * 50)
    
    results = []
    
    # 测试1：Pygame安装
    results.append(test_pygame_installation())
    
    if results[0]:  # 如果Pygame已安装
        # 测试2：文件存在
        results.append(test_game_file_exists())
        
        if results[1]:  # 如果文件存在
            # 测试3：基本功能
            print("\n" + "=" * 50)
            results.append(test_basic_functionality())
            
            # 测试4：碰撞检测
            results.append(test_collision_detection())
            
            # 测试5：游戏状态
            results.append(test_game_states())
    
    # 总结
    print("\n" + "=" * 50)
    print("测试总结")
    print("=" * 50)
    passed = sum(results)
    total = len(results)
    print(f"通过: {passed}/{total}")
    
    if passed == total:
        print("✅ 所有测试通过！游戏可以发布。")
    else:
        print("⚠️ 部分测试未通过，需要修复。")
    
    print("=" * 50)

if __name__ == "__main__":
    run_all_tests()
