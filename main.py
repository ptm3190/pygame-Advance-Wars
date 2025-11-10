import pygame
import sys
import pdb
from constants import *
from unit import Unit

##### インポートしたモジュールの初期化 #####
pygame.init()

##### ユニット生成 #####
units = [
    Unit(1, 1, bz_image, move_range = 1),
    Unit(3, 2, sc_image, move_range = 1),
    Unit(6, 4, sp_image, move_range = 1)
]

##### 今選択しているユニットのインデックス（グローバル） #####
selected_index = 0
turn = 1
show_move_range_flg = False

# ターン終了時の処理
def end_turn():
    global turn
    turn += 1
    for unit in units:
        unit.moved = False
    print(f"{turn}日目 開始！！")


# ユニットの移動範囲を計算し青色に塗るメソッド
def drawMoveRange(unit):
    # move_rangeに応じて上下左右に範囲を広げる
    for dx in range(-unit.move_range, unit.move_range + 1):
        for dy in range(-unit.move_range, unit.move_range + 1):
            # 移動可能範囲を十字形（マンハッタン距離）に限定
            if abs(dx) + abs(dy) <= unit.move_range:
                mx = unit.x + dx
                my = unit.y + dy

                # 画面範囲チェック
                if 0 <= mx * CELL_SIZE < SCREEN_WIDTH and 0 <= my * CELL_SIZE < SCREEN_HEIGHT:
                    pygame.draw.rect(
                        screen,
                        (100, 149, 237),  # 薄い水色
                        (mx * CELL_SIZE, my * CELL_SIZE, CELL_SIZE, CELL_SIZE)
                    )


# クリック先が移動可能かを判定するメソッド
def can_move_to(unit, tx, ty):
    cols = SCREEN_WIDTH // CELL_SIZE
    rows = SCREEN_HEIGHT // CELL_SIZE
    # 境界チェック　：　グリッド境界内かどうか
    if not (0 <= tx < cols and 0 <= ty < rows):
        return False
    # 距離チェック　：　マンハッタン距離での移動範囲を超えているか
    if abs(tx - unit.x) + abs(ty - unit.y) > unit.move_range:
        return False
    # マス占有チェック　：　他ユニットがそのマスにいるか
    for u in units:
        if u is not unit and u.x == tx and u.y == ty:
            return False
    return True

# TODO ユニットのメニュー画面を表示させる処理
# def showUnitMenu():


##### メインループ　#####
running = True
while running:

    # ユーザー入力処理：キーボード入力、マウス入力、ウィンドウ操作などユーザーの操作イベントを全部まとめて取得する
    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            running = False

        # イベントタイプが、KEYDOWNイベントであるなら
        elif event.type == pygame.KEYDOWN:
            # ESCキーを押したら　→　ゲームを終了
            if event.key == pygame.K_ESCAPE:
                running = False
            # SPACEキーを押したら　→　ターンを終了
            elif event.key == pygame.K_SPACE:
                end_turn()
                
            # TABキーを押したら　→　selected_indexを計算して次のユニットを選択
            elif event.key == pygame.K_TAB:
                selected_index = (selected_index + 1) % len(units)

        # 左クリック：ユニット選択 or 選択ユニットの移動
        elif event.type == pygame.MOUSEBUTTONDOWN and event.button == 1:
            # クリック位置(ピクセル座標)を取得
            pixel_x, pixel_y = event.pos

            # グリッド座標に変換
            grid_x, grid_y = pixel_x // CELL_SIZE, pixel_y // CELL_SIZE

            # クリックしたユニットのインデックスを格納する変数を初期化
            clicked_unit = None
            
            # クリックしたユニットのインデックスを取得
            # TODO 毎回ループさせるのは非効率なので、クリックしたユニットのインデックスを取得するメソッドを作成する　 → dictionaryで管理する?
            for i, unit in enumerate(units):
                if unit.is_clicked(grid_x, grid_y):

                    # クリックしたユニットのインデックスを取得
                    clicked_unit = i

                    # クリックしたユニットのインデックスを取得したらループを抜ける
                    break
            
            # クリックしたユニットが存在する場合
            if clicked_unit is not None:
                
                # ユニット選択＆移動範囲表示
                selected_index = clicked_unit
                
                # 移動範囲表示フラグを立てる
                show_move_range_flg = True

                print(f"ユニット{selected_index} を選択中")

            else:
                # 空きマスをクリック → 移動試行
                selected_unit = units[selected_index]
                
                # 移動範囲表示フラグが立っていて、ユニットが移動していない場合、移動可能かを判定
                if show_move_range_flg and not selected_unit.moved and can_move_to(selected_unit, grid_x, grid_y):
                    selected_unit.x = grid_x
                    selected_unit.y = grid_y
                    selected_unit.moved = True
                    show_move_range_flg = False
                    print(f"ユニット{selected_index} を ({grid_x}, {grid_y}) に移動")
                else:
                    # 無効クリックなら範囲表示解除
                    show_move_range_flg = False

    # COLOR_BGに塗りつぶす
    screen.fill(COLOR_BG)

    # グリッド描画
    for x in range(0, SCREEN_WIDTH, CELL_SIZE):
        for y in range(0, SCREEN_HEIGHT, CELL_SIZE):
            pygame.draw.rect(screen, COLOR_GRID, (x, y, CELL_SIZE, CELL_SIZE), 1)
    
    # 移動範囲表示フラグが立っていたらメソッド呼び出し
    if show_move_range_flg:
        drawMoveRange(units[selected_index])

    # ユニット描画処理　enumerateでインデックスと要素両方取得できる
    for i, unit in enumerate(units):
        unit.draw(screen, is_selected=(i == selected_index))
    
    pygame.display.flip()
    clock.tick(60)

pygame.quit()
sys.exit()