import pygame

pygame.init()
screen = pygame.display.set_mode((640, 480))
clock = pygame.time.Clock()

# 簡易ユニット（四角形で代用）
class Unit:
    def __init__(self, x, y):
        # x軸, y軸, 四角形の大きさ
        self.rect = pygame.Rect(x, y, 50, 50)
        self.color = (0, 128, 255)

    def draw(self, surface):
        # 四角形を描画する
        # 引数：surface（描画先の画面）, self.color（四角形の色）, self.rect（pygame.Rectクラスのオブジェクト）
        pygame.draw.rect(surface, self.color, self.rect)

units = [Unit(100, 100), Unit(300, 200)]

# 状態管理
menu_visible = False
menu_position = (0, 0)
selected_unit = None
menu_rect = None

def showUnitMenu(surface, unit_rect):
    global menu_rect

    # ユニットの右横に表示
    x = unit_rect.right + 5
    y = unit_rect.top

    menu_width = 70
    menu_height = 70

    menu_rect = pygame.Rect(x, y, menu_width, menu_height)

    pygame.draw.rect(surface, (200, 200, 200), menu_rect)
    pygame.draw.rect(surface, (0, 0, 0), menu_rect, 2)

    # フォント設定
    font_path = "/System/Library/Fonts/ヒラギノ角ゴシック W3.ttc"
    font = pygame.font.Font(font_path, 12)
    text1 = font.render("移動する", True, (0, 0, 0))
    text2 = font.render("攻撃する", True, (0, 0, 0))
    surface.blit(text1, (x + 10, y + 10))
    surface.blit(text2, (x + 10, y + 35))

running = True
while running:
    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            running = False

        # 右クリック → ユニットを判定
        elif event.type == pygame.MOUSEBUTTONDOWN and event.button == 3:
            for unit in units:
                if unit.rect.collidepoint(event.pos):
                    selected_unit = unit
                    menu_visible = True
                    break
            else:
                menu_visible = False

        # 左クリック → メニュー項目を選択
        elif event.type == pygame.MOUSEBUTTONDOWN and event.button == 1:
            if menu_visible and menu_rect and menu_rect.collidepoint(event.pos):
                mx, my = event.pos
                if menu_rect.top <= my <= menu_rect.top + 30:
                    print("Move command for", selected_unit)
                elif menu_rect.top + 30 <= my <= menu_rect.top + 60:
                    print("Attack command for", selected_unit)
                menu_visible = False

    # 描画
    screen.fill((255, 255, 255))
    for unit in units:
        unit.draw(screen)

    if menu_visible and selected_unit:
        showUnitMenu(screen, selected_unit.rect)

    pygame.display.flip()
    clock.tick(60)

pygame.quit()
