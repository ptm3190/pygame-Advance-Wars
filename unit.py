import pygame
from constants import CELL_SIZE, COLOR_SELECTED, COLOR_MOVED_LINE

#### TODO ユニットを増やしていくこと ####
class Unit:
    # コンストラクタ
    def __init__(self, x, y, image, move_range=1):
        self.x = x
        self.y = y
        self.image = image
        self.move_range = move_range
        self.moved = False

    # ユニット描画処理
    def draw(self, screen, is_selected=False):
        # ユニット画像
        screen.blit(self.image, (self.x * CELL_SIZE, self.y * CELL_SIZE))

        # 選択中を表す緑枠を描画する
        # is_selectedがインデックスで渡ってきた場合のみ処理
        if is_selected:
            pygame.draw.rect(screen, COLOR_SELECTED,
                (self.x * CELL_SIZE, self.y * CELL_SIZE, CELL_SIZE, CELL_SIZE), 3)

        # 行動済み斜線
        if self.moved:
            pygame.draw.line(screen, COLOR_MOVED_LINE,
                (self.x * CELL_SIZE, self.y * CELL_SIZE),
                ((self.x + 1) * CELL_SIZE, (self.y + 1) * CELL_SIZE), 3)

    # 移動処理
    def move(self, dx, dy, grid_width, grid_height):
        if not self.moved:
            new_x = self.x + dx
            new_y = self.y + dy
            if 0 <= new_x < grid_width and 0 <= new_y < grid_height:
                self.x = new_x
                self.y = new_y
                self.moved = True
    
    # ユニットがクリックされたか判定するメソッド
    def is_clicked(self, grid_x, grid_y) -> bool:
        return self.x == grid_x and self.y == grid_y