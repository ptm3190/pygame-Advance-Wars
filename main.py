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


# ユニットの移動範囲を計算しマス目を青色に塗るメソッド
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
            if event.key == pygame.K_ESCAPE:
                running = False
            elif event.key == pygame.K_SPACE:
                end_turn()
            # TABキーを押したら　→　selected_indexを計算して次のユニットを特定
            elif event.key == pygame.K_TAB:
                selected_index = (selected_index + 1) % len(units)

        # TODO ユニットをクリックしたら、ユニットの移動範囲を表示させる
        # ①ユニット描画されているマス目をクリックするとイベント発生する
        # ②クリックしたユニットの移動範囲を青く塗りつぶす
        elif event.type == pygame.MOUSEBUTTONDOWN and event.button == 1:
            # クリックしたユニットの現在地を取得
            ux, uy = event.pos

            # マス目に対応するように位置情報を変換
            nux, nuy = ux // CELL_SIZE, uy // CELL_SIZE

            # クリックした場所にユニットがいるか調べる
            clicked_unit = None
            for i, unit in enumerate(units):
                if unit.is_clicked(nux, nuy):
                    clicked_unit = i
                    break
            
            # ユニットを選択状態にする
            if clicked_unit is not None:
                selected_index = clicked_unit   #ここでselected_indexが書き換わる
                show_move_range_flg = True   # 移動範囲表示フラグを立てる
                print(f"ユニット{selected_index} を選択中")
            else:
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