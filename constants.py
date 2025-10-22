import pygame

# 定数設定
CELL_SIZE = 64
GRID_WIDTH = 15
GRID_HEIGHT = 15
SCREEN_WIDTH = CELL_SIZE * GRID_WIDTH
SCREEN_HEIGHT = CELL_SIZE * GRID_HEIGHT

# 色
COLOR_BG = (0, 0, 0)
COLOR_GRID = (200, 200, 200)
COLOR_SELECTED = (255, 255, 0)
COLOR_MOVED_LINE = (255, 0, 0)

# スクリーンの作成
screen = pygame.display.set_mode((SCREEN_WIDTH, SCREEN_HEIGHT))
# キャプションの作成
pygame.display.set_caption("pygame SRPG")
# フレームレートを設定
clock = pygame.time.Clock()

##### ユニット画像 #####
# バズーカ兵
bz_image = pygame.image.load("assets/landp_02.gif").convert_alpha()
# 偵察兵
sc_image = pygame.image.load("assets/landp_03.gif").convert_alpha()
# 自走砲
sp_image = pygame.image.load("assets/landp_08.gif").convert_alpha()
