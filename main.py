@namespace
class SpriteKind:
    Coin = SpriteKind.create()
    flower = SpriteKind.create()

def on_overlap_tile(sprite5, location3):
    game.reset()
scene.on_overlap_tile(SpriteKind.player,
    sprites.dungeon.chest_open,
    on_overlap_tile)

def on_on_overlap(sprite4, otherSprite2):
    global Ghost
    sprites.destroy(otherSprite2)
    Ghost = sprites.create(img("""
            . . . . . . . . . . . . . . . .
            . . . . . . . . . . . . . . . .
            . . . . . . . . . . . . . . . .
            . . . . . . . . . . . . . . . .
            . . . . . . . . . . . . . . . .
            . . . . . . . . . . . . . . . .
            . . . . . . . . . . . . . . . .
            . . . . . . . . . . . . . . . .
            . . . . . . . . . . . . . . . .
            . . . . . . . . . . . . . . . .
            . . . . . . . . . . . . . . . .
            . . . . . . . . . . . . . . . .
            . . . . . . . . . . . . . . . .
            . . . . . . . . . . . . . . . .
            . . . . . . . . . . . . . . . .
            . . . . . . . . . . . . . . . .
            """),
        SpriteKind.enemy)
    animation.run_image_animation(Ghost,
        [img("""
                ........................
                ........................
                ........................
                ........................
                ..........ffff..........
                ........ff1111ff........
                .......fb111111bf.......
                .......f1111111df.......
                ......fd1111111ddf......
                ......fd111111dddf......
                ......fd111ddddddf......
                ......fd1dfbddddbf......
                ......fbddfcdbbbcf......
                .......f11111bbcf.......
                .......f1b1fffff........
                .......fbfc111bf........
                ........ff1b1bff........
                .........fbfbfff.f......
                ..........ffffffff......
                ............fffff.......
                ........................
                ........................
                ........................
                ........................
                """),
            img("""
                ........................
                ........................
                ........................
                ........................
                .........fffff..........
                ........f11111ff........
                .......fb111111bf.......
                .......f1111111dbf......
                ......fd111111dddf......
                ......fd11111ddddf......
                ......fd11dddddddf......
                ......f111dddddddf......
                ......f11fcddddddf......
                .....fb1111bdddbf.......
                .....f1b1bdfcfff........
                .....fbfbffffffff.......
                ......fffffffffff.ff....
                ...........ffffffff.....
                ........f1b1bffffff.....
                ........fbfbffffff......
                ........................
                ........................
                ........................
                ........................
                """)],
        200,
        True)
    Ghost.set_position(Hero.x + 80, Hero.y - 80)
    Ghost.follow(Hero)
sprites.on_overlap(SpriteKind.player, SpriteKind.flower, on_on_overlap)

def on_on_overlap2(sprite, otherSprite):
    info.change_score_by(1)
    sprites.destroy(otherSprite)
sprites.on_overlap(SpriteKind.player, SpriteKind.Coin, on_on_overlap2)

def on_a_pressed():
    if Hero.vy == 0:
        Hero.vy = -130
controller.A.on_event(ControllerButtonEvent.PRESSED, on_a_pressed)

def on_overlap_tile2(sprite2, location):
    game.game_over(False)
scene.on_overlap_tile(SpriteKind.player,
    sprites.dungeon.hazard_lava0,
    on_overlap_tile2)

def on_on_overlap3(sprite6, otherSprite3):
    sprites.destroy(otherSprite3)
    if Hero.y < otherSprite3.y:
        info.change_score_by(3)
    else:
        info.change_life_by(-1)
sprites.on_overlap(SpriteKind.player, SpriteKind.enemy, on_on_overlap3)

def on_overlap_tile3(sprite3, location2):
    global current_level
    current_level += 1
    game.set_game_over_effect(True, effects.confetti)
    game.set_game_over_effect(True, effects.smiles)
    game.set_game_over_playable(True, music.melody_playable(music.power_up), False)
    startLevel()
scene.on_overlap_tile(SpriteKind.player,
    sprites.dungeon.chest_closed,
    on_overlap_tile3)

def startLevel():
    global coin, flower2
    if current_level == 0:
        tiles.set_current_tilemap(tilemap("""
            level1
            """))
    else:
        tiles.set_current_tilemap(tilemap("""
            level2
            """))
    tiles.place_on_random_tile(Hero, assets.tile("""
        place_holder_pink
        """))
    for value in tiles.get_tiles_by_type(assets.tile("""
        place_holder_pink
        """)):
        tiles.set_tile_at(value, assets.tile("""
            transparency16
            """))
    Hero.ay = 250
    info.set_life(3)
    for value2 in tiles.get_tiles_by_type(assets.tile("""
        myTile1
        """)):
        coin = sprites.create(img("""
                . . . f f f f f f f . . .
                . . f 5 5 5 5 5 5 5 f . .
                . f 5 5 4 4 4 4 4 5 5 f .
                f 5 5 5 5 5 5 5 5 5 5 5 f
                f 5 5 4 5 5 5 5 5 5 5 5 f
                f 5 5 4 5 5 5 5 5 5 5 5 f
                f 5 5 4 5 5 5 5 5 5 5 5 f
                f 5 5 4 5 5 5 5 5 5 5 5 f
                f 5 5 4 5 5 5 5 5 5 5 5 f
                f 5 5 5 5 5 5 5 5 5 5 5 f
                . f 5 5 4 4 4 4 4 5 5 f .
                . . f 5 5 5 5 5 5 5 f . .
                . . . f f f f f f f . . .
                """),
            SpriteKind.Coin)
        animation.run_image_animation(coin,
            [img("""
                    . . . f f f f f f f . . .
                    . . f 5 5 5 5 5 5 5 f . .
                    . f 5 5 4 4 4 4 4 5 5 f .
                    f 5 5 5 5 5 5 5 5 5 5 5 f
                    f 5 5 4 5 5 5 5 5 5 5 5 f
                    f 5 5 4 5 5 5 5 5 5 5 5 f
                    f 5 5 4 5 5 5 5 5 5 5 5 f
                    f 5 5 4 5 5 5 5 5 5 5 5 f
                    f 5 5 4 5 5 5 5 5 5 5 5 f
                    f 5 5 5 5 5 5 5 5 5 5 5 f
                    . f 5 5 4 4 4 4 4 5 5 f .
                    . . f 5 5 5 5 5 5 5 f . .
                    . . . f f f f f f f . . .
                    """),
                img("""
                    . . . . f f f f f . . . .
                    . . . f 5 5 5 5 5 f . . .
                    . . f 5 5 4 4 4 5 5 f . .
                    . f 5 5 5 5 5 5 5 5 5 f .
                    . f 5 5 4 5 5 5 5 5 5 f .
                    . f 5 5 4 5 5 5 5 5 5 f .
                    . f 5 5 4 5 5 5 5 5 5 f .
                    . f 5 5 4 5 5 5 5 5 5 f .
                    . f 5 5 4 5 5 5 5 5 5 f .
                    . f 5 5 5 5 5 5 5 5 5 f .
                    . . f 5 5 4 4 4 5 5 f . .
                    . . . f 5 5 5 5 5 f . . .
                    . . . . f f f f f . . . .
                    """),
                img("""
                    . . . . f f f f f . . . .
                    . . . f 5 5 5 5 5 f . . .
                    . . f 5 5 4 4 4 5 5 f . .
                    . f 5 5 5 5 5 5 5 5 5 f .
                    . f 5 5 4 5 5 5 5 5 5 f .
                    . f 5 5 4 5 5 5 5 5 5 f .
                    . f 5 5 4 5 5 5 5 5 5 f .
                    . f 5 5 4 5 5 5 5 5 5 f .
                    . f 5 5 4 5 5 5 5 5 5 f .
                    . f 5 5 5 5 5 5 5 5 5 f .
                    . . f 5 5 4 4 4 5 5 f . .
                    . . . f 5 5 5 5 5 f . . .
                    . . . . f f f f f . . . .
                    """),
                img("""
                    . . . . f f f f f . . . .
                    . . . . f 5 5 5 f . . . .
                    . . . f 5 4 4 4 5 f . . .
                    . . f 5 5 5 5 5 5 5 f . .
                    . . f 5 5 5 5 5 5 5 f . .
                    . . f 5 5 5 5 5 5 5 f . .
                    . . f 5 5 5 5 5 5 5 f . .
                    . . f 5 5 5 5 5 5 5 f . .
                    . . f 5 5 5 5 5 5 5 f . .
                    . . f 5 5 5 5 5 5 5 f . .
                    . . . f 5 4 4 4 5 f . . .
                    . . . . f 5 5 5 f . . . .
                    . . . . f f f f f . . . .
                    """),
                img("""
                    . . . . f f f f f . . . .
                    . . . . f 5 5 5 f . . . .
                    . . . . f 4 4 4 f . . . .
                    . . . f 5 5 5 5 5 f . . .
                    . . . f 5 5 5 5 5 f . . .
                    . . . f 5 5 5 5 5 f . . .
                    . . . f 5 5 5 5 5 f . . .
                    . . . f 5 5 5 5 5 f . . .
                    . . . f 5 5 5 5 5 f . . .
                    . . . f 5 5 5 5 5 f . . .
                    . . . . f 4 4 4 5 f . . .
                    . . . . f 5 5 5 f . . . .
                    . . . . f f f f f . . . .
                    """),
                img("""
                    . . . . f f f f f . . . .
                    . . . . f 5 5 5 f . . . .
                    . . . f 5 4 4 4 5 f . . .
                    . . f 5 5 5 5 5 5 5 f . .
                    . . f 5 5 5 5 5 5 5 f . .
                    . . f 5 5 5 5 5 5 5 f . .
                    . . f 5 5 5 5 5 5 5 f . .
                    . . f 5 5 5 5 5 5 5 f . .
                    . . f 5 5 5 5 5 5 5 f . .
                    . . f 5 5 5 5 5 5 5 f . .
                    . . . f 5 4 4 4 5 f . . .
                    . . . . f 5 5 5 f . . . .
                    . . . . f f f f f . . . .
                    """),
                img("""
                    . . . . f f f f f . . . .
                    . . . f 5 5 5 5 5 f . . .
                    . . f 5 5 4 4 4 5 5 f . .
                    . f 5 5 5 5 5 5 5 5 5 f .
                    . f 5 5 4 5 5 5 5 5 5 f .
                    . f 5 5 4 5 5 5 5 5 5 f .
                    . f 5 5 4 5 5 5 5 5 5 f .
                    . f 5 5 4 5 5 5 5 5 5 f .
                    . f 5 5 4 5 5 5 5 5 5 f .
                    . f 5 5 5 5 5 5 5 5 5 f .
                    . . f 5 5 4 4 4 5 5 f . .
                    . . . f 5 5 5 5 5 f . . .
                    . . . . f f f f f . . . .
                    """)],
            200,
            True)
        tiles.place_on_tile(coin, value2)
        tiles.set_tile_at(value2, assets.tile("""
            transparency16
            """))
    for value22 in tiles.get_tiles_by_type(assets.tile("""
        Ghost spanner
        """)):
        flower2 = sprites.create(img("""
                . . . . . . . . . . . . . . . .
                . . . . . . . . . . . . . . . .
                . . . . . . . . . . . . . . . .
                . . . . . . . . . . . . . . . .
                . . . . . . . . . . . . . . . .
                . . . . . . . . . . . . . . . .
                . . . 1 f . . f 1 . . . . . . .
                . . . f 1 f f 1 f . . . . . . .
                . . . . f 1 1 f . . . . . . . .
                . . . . . 7 . . . . . . . . . .
                . 7 7 . . 7 . . . 7 7 . . . . .
                . 7 7 7 . 7 . . 7 7 7 . . . . .
                . 6 7 7 7 7 . 7 7 7 . . . . . .
                . 6 6 7 7 7 7 7 7 6 . . . . . .
                . . . . 6 7 7 7 6 . . . . . . .
                . . . . . 7 7 6 . . . . . . . .
                """),
            SpriteKind.flower)
        tiles.place_on_tile(flower2, value22)
        tiles.set_tile_at(value22, assets.tile("""
            transparency16
            """))
flower2: Sprite = None
coin: Sprite = None
Ghost: Sprite = None
Hero: Sprite = None
current_level = 0
scene.set_background_color(9)
scene.set_background_image(img("""
    6666666666666666666666666666666666666666666666666666666666666666666666666666666666666666666666666666666666666666666666666666666666666666666666666666666666666666
    6666666666666666666666666666666666666666666666666666666666666666666666666666666666666666666666666666666666666666666666666666666666666666666666666666666666666666
    6666666666666666666666666666666666666666666666666666666666666666666666666666666666666666666666666666666666666666666666666666666666666666666666666666666666666666
    6666666666666666666666666666666666666666666666666666666666666666666666666666666666666666666666666666666666666666666666666666666666666666666666666666666666666666
    6666666666666666666666666666666666666666666666666666666666666666666666666666666666666666666666666666666666666666666666666666666666666666666666666666666666666666
    6666666666666666666666666666666666666666666666666666666666666666666666666666666666666666666666666666666666666666666666666666666666666666666666666666666666666666
    666666666666666666666666666666666666666666666666666666666666666666666666666666666666666666666666666666666666666661ddd6666666666666666666666666666666666666666666
    666666666666666666666666666666666666666666666666666666666666666666666666666666666666666666666666666666666666d111111111116666666666666666666666666666666666666666
    6666666666666666666666666666666666666666666666666666666666666666666666666666666666666666666666666666666666611111111111111166666666666666666666666666666666666666
    6666666666666666666666666666666666666666666666666666666666666666666666666666666666666666666666666666666dd1111111111111111111666666666666666666666666666666666666
    6666666666666666666666666666666666666666666666666666666666666666666666666666666666666666666666666666d11111111111111111111111111666666666666666666666666666666666
    6666666666666666666666666666666666666666666666666666666666666666666666666666666666666666666666666d11111111111111111111111111111116666666666666666666666666666666
    6666666666666666666666666666666666666666666666666666666666666666666666666666666666666666666666d111111111111111111111111111111111111111111d6666666666666666666666
    6666666666666666666666666666666666666666666666666666666666666666666666666666666666666666666111111111111111111111111111111111111111111111111111ddd666666666666666
    66666666666666666666666666666666666666666666666666666666666666666666666666666666666666611111111111111111111111111111111111111111d1111111111111111dddddd66666dddd
    66666666666666666666666666666666666666666666666666666666666666666666666666666666666111111dddd11111111111111111111111111111111111111111111dd1111111ddddddddddddd1
    6666666666666666666666666666666666666666666666666666666666666666666666666666666dd111111ddd111111111111111111111111111d11111111dd111dd11111111111111111111dddd111
    666666666666666666666666666666666666666666666666666666666666666666666666111111111111111111111111111111111111111d111d1111ddddddddd111111111ddddd111ddddddddd11111
    66666666666666666666666666666666666666666666666666666666666666666666911111111111111d1111111111dddddd11111dddd1ddddddddddddddddddddd1111dd111111111ddddddd1111111
    666666611111d66666666666666666666666666666666666666666666d1111111111d111d11111111111111111111111dddd1111dddddddddddddddddddddddddd111111111111dddddddddd11111111
    66666111111111166666666666666666666666666666666dd1111dddd11111111111ddddd11111111111111111111111111111ddddddddddddddddddddddddddd111111dddddddddddddddd11111111b
    666111111111111111666666666666666666666dd111111d11111ddddddddddddddddddddddddddddddddddddd11111111111ddddddddddddddddddddddddddddd11ddddddddddddddddd11111bbbbbb
    1ddd1dd11111ddd1111111666666666dd11111111111111dddddddddddd11111111ddddddddddddddddddddddddddd1111111dddddddddddddddddddddddddddddddddddddddddddddd11111bbbbbbbb
    ddddddddd11dddddd11111111111dd1111111111dddddddddddddd1111111111111111ddddddddddddddddddddddddddd111111ddddddddddddddddddddddddddddddddddddddddddbbb1bbbbbbbbbbb
    dddddddddddddddddddddd1111111d1dddddddddddddddddd1111111111111111111111111dddddddddddddddddddddddddd11111111ddddddddddddddddddddddddddddddddddbbbbbbbbbbbbbbbbbb
    111111ddddddddddddddddddddddddddddddddddddddb111111111111111111111111111111111dddddddddddddddddddddddddd111111dddddddddddddddddddddddddddddbbbbbbbbbbbbbbbbbbbbb
    1111111111dddddddddddddddddddddddddddddddb111111111111111111111111111111111b1111ddddddddddddddddddddddddddddd1ddddddddddddddddddddddddddbbbbbbbbbbbbbbbbbbbbb11b
    1111111111111dddddddddddddddddddddddddb1111111111111111111111bbb11111111111111111111ddddddddddddddddddddddddddddddddddddddddddddddddbbbbbbbbbbbbbbbbbbbbb1111111
    1111111bbb111111ddddddddddddddddddddbb1111111111111111bbbbbb111bb111111111111111111111bbbddddddddddddddddddddddddddddddddddddddddbbbbbbbbbbbbbbbbbb1111111111111
    bbbb111bbbbbb11111ddddddddddddddbbb11111111b111bbb11bbbbbbbbb1bbbbbbbbb1111bb1111b111111111bbddddddddddddddddddddddddddddddddbbbbbbbbbbbbbbbbbbbb111111111111111
    bbbbbbbbbbbbbbbb1111bddddddbbbbbbbb1111bbb111bbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbb1111b1111111bbbbbbbbdddddddddddddddddddddddbbbbbbbbbbbbbbbbbbbbb11111111111111111
    bbbbbbbbbbbbbbbbbb1bbbbbbbbbbbbbbbbbbbbbbb11bbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbb11bbbbbbbbbbbbbbbbbbbbbbdddddddbbbbbbbbbbbbbbbbbbbbbbbbbbbbc1111111111111111111
    bbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbcc1111111111111111111c11
    bbbbbbbb1b11bbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbcccc11111111111111111111111111
    bbbbb11111111111b11bbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbccccc11111111111c11111111111111111111
    bbb11111111111111111bbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbb11111111111bbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbccccccccc11111111111c11111c111111cc11c11111c
    bb1111111111111111111111bbbbbbbbbbbbbbbbbbbbbbbbbb111111111111111bbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbb111111ccccccccccc1111c111c11111111c1111cccc11cc11111c
    bb11111111111111111111111111bb1bbbbbbbbbbbbbbbcc1111111111111111111bbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbb111111111111ccccccccccccc11111111c111c1111cccc11cc111111c
    b11111c1111111111111111111111c1111111bbbc111111111111111111111cc111111cbbbbbbbbbbbbbbbbbbbbbbbbb111111111111111111cc1ccccccccc11111cccccc111111ccccc11ccc11111cc
    b1111ccc1111111111111111111111cc111111ccccccccc111111111111111ccccccc11111cbbbbbbbbbbbbbbbbbbbbc111111cc11111111ccccccccccccccc1cccccccc11c111ccccc111cc11111ccc
    1111dccc111111111111111111111111cccc11cccccccccc11111cccccccccccccccccc111111cccccbbbbbbcccccccccccccc111111ccccccccccccccccccccccccccc111111ccccccc1ccc11111ccc
    1cccc1111111111111111111c111111111cccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccc1111cccccccccccccccccccc
    cccc11111111111111111111111111111111ccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccc1cccccccccccccccccccccc
    ccc111111111111111111111111111111c111ccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccc
    11c11111c11111c1c1111cc1111111c111c11111cccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccc
    1111111ccc111cc1cc111cc111111111111cc111111ccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccc
    111c11ccc1111cc1cc11ccccc111ccc11111cccc1111cccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccc
    11cccccccc11cc11cc11cccccc111ccccc11cccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccc
    ccccccccccccccc1ccc11ccccccc11cccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccc
    ccccccccccccccc1cccc1cccccccc11ccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccc
    cccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccc
    cccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccc
    cccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccc
    cccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccc
    ccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccc6cccccccccccccccccccc
    cccccccccccccccccccccccccc66cccccccccccccccc6ccccccccccccccccccccccccccccccccccccccccccc666c6cccccccccccc66666ccccccccccccccccc6ccccccc6ccc66ccccc6ccccccccccccc
    6cc6c6666c6c6666c666cc66c666666666666666c666666cccc6666c66666666666666666666666cc6666666666666666666666666666666666666666666666666666cc666666666666666666666c666
    666666666666666666666666e6666666666666666666ee6666666666666666666666666666666666666666eeeee6ee66666666666eeeee66666e66e66ee6666666e666e66666666eeee6666e66666666
    6666e66e6e6ee666e66666666666666666ee6666666eee6666666eeee66eee66eee66666eee66eee666666ee66ee66eeeee76eeee6e66ee66666666eeee66e66666666e666666666eeeee6666ee66666
    666e666666666666666e666666666666668888888888888888888888888888888888888888888888888888888888888888886ee666e66ee66666666eee666eeee6eee66666666666ee6e666ee6666666
    6666666e66666eee66666666688888888888888888888888888888888888888888888888888888888888888888888888888888868888888888888888888888888888868888888e6666666666666e666e
    66666666666666e66666666e88888888888888888888888888888888888888888888888888888888888888888888888888888888888888888888888888888888888888888888888866666e666666666e
    66666666666666666ee66668888888888888888888888888888888888888888888888888888888888888888888888888888888888888888888888888888888888888888888888888886666e66666e66e
    66666666666e6666666666e8888888888888888888888888888888888888888888888888888888888888888888888888888888888888888888888888888888888888888888888888888e66666e666666
    6666e66ee666666ee6e88888888888888888888888888888888888888888888888888888888888888888888888888888888888888888888888888888888888888888888888888888888866666666e666
    666666666666ee8888888888888888888888888888888888888888888888888888888888888888888888888888888888888888888888888888888888888888888888888888888888888868888666666e
    66e6666666e88888888888888888888888888888888888888888888888888888888888888888888888888888888888888888888888888888888888888888888888888888888888888888888888666666
    6e6666e668888888888888888888888888888888888888888888888888888888888888888888888888888888888888888888888888888888888888888888888888888888888888888888888888866666
    6e666e668888888888888888888888888888888888888888888888888888888888888888888888888888888888888888888888888888888888888888888888888888888888888888888888888888866e
    66666e8888888888888888888888888888888888888888888888888888888888888888888888888888888888888888888888888888888888888888888888888888888888888888888888888888888666
    6666688888888888888888888888888888888888888888888888888888888888888888888888888888888888888888888888888888888888888888888888888888888888888888888888888888888666
    6666688888888888888888888888888888888888888888888888888888888888888888888888888888888888888888888888888888888888888888888888888888888888888888888888888888888666
    66e6888888888888888888888888888888888888888888888888888888888888888888888888888888888888888888888888888888888888888888888888888888888888888888888888888888888666
    ee66888888888888888888888888888888888888888888888888888888888888888888888888888888888888888888888888888888888888888888888888888888888888888888888888888888888e66
    666e888888888888888888888888888888888888888888888888888888888888888888888888888888888888888888888888888888888888888888888888888888888888888888888888888888888666
    66666888888888888888888888888888888888888888888888888888888888888888888888888888888888888888888888888888888888888888888888888888888888888888888888888888668e66ee
    ee66888888888888888888888888888888888888888888888888888888888888888888888888888888888888888888888888888888888888888888888888888888888888888888888888888866666e66
    e6666888888888888888888888888888888888888888888888888888888888888888888888888888888888888888888888888888888888888888888888888888888888888888888888888888666ee666
    e666866888888888888888888888888888888888888888888888888888888888888888888888888888888888888888888888888888888888888888888888888888888888888688888886886666666666
    666e66688888888888888888888888888888888888888888888888888888888888888888888888888888888888888888888888888888888888888888888888888888888888868888886667666666e666
    6666668868886888888888888888888888888888888888888888888888888888888888888888888888888888888888888888888888888888888888888888888888888888888666866e666666eee66666
    66e666e666886888888888888888888888888888888888888888888888888888888888888888888888888888888888888888888888888888888888888888888888888888666666666ee666e666666666
    66e6666666866888888888888888888888888888888888888888888888888888888888888888888888888888888888888888888888888888888888888888888888888886666666666666666666666666
    6666666666e66688888888888888888888888888888888888888888888888888888888888888888888888888888888888888888888888888888888888888888888886866eee666666e66666666666666
    e66666e66666668888888888888888888888888888888888888888888888888888888888888888888888888888888888888888888888888888888888888888888888686e666e6666e666e66666666666
    ee66666666666688888888888888888888888888888888888888888888888888888888888888888888888888888888888888888888888888888888888888888888866666666ee666e666e66666666666
    666666666666666688888888888888888888888888888888888888888888888888888888888888888888888888888888888888888888888888888888888888888886686ee666e6666e666e6666e6e66e
    6666666666e66666888888888888888888888888888888888888888888888888888888888888888888888888888888888888888888888888888888888888888888886666e666eee6666666e6e6666666
    6666666666e6666888888888888888888888888888888888888888888888888888888888888888888888888888888888888888888888888888888888888888888886e66666eee66ee6666666e6666666
    e66e66666e66688888888888888888888888888888888888888888888888888888888888888888888888888888888888888888888888888888888888888888888888888666666666eee6666eee666666
    e66666e6666668888888888888888888888888888888888888888888888888888888888888888888888888888888888888888888888888888888888888888888888888888888e66666666ee666ee6666
    66666e666688888888888888888888888888888888888888888888888888888888888888888888888888888888888888888888888888888888888888888888888888888888888888666666e666666666
    666e66688888888888888888888888888888888888888888888888888888888888888888888888888888888888888888888888888888888888888888888888888888888888888888888888888e66666e
    e6e6668888888888888888888888888888888888888888888888888888888888888888888888888888888888888888888888888888888888888888888888888888888888888888888888888888888666
    6666688888888888888888888888888888888888888888888888888888888888888888888888888888888888888888888888888888888888888888888888888888888888888888888888888888888886
    6888888888888888888888888888888888888888888888888888888888888888888888888888888888888888888888888888888888888888888888888888888888888888888888888888888888888888
    8888888888888888888888888888888888888888888888888888888888888888888888888888888888888888888888888888888888888888888888888888888888888888888888888888888888888888
    8888888888888888888888888888888888888888888888888888888888888888888888888888888888888888888888888888888888888888888888888888888888888888888888888888888888888888
    8888888888888888888888888888888888888888888888888888888888888888888888888888888888888888888888888888888888888888888888888888888888888888888888888888888888888888
    8888888888888888888888888888888888888888888888888888888888888888888888888888888888888888888888888888888888888888888888888888888888888888888888888888888888888888
    8888888888888888888888888888888888888888888888888888888888888888888888888888888888888888888888888888888888888888888888888888888888888888888888888888888888888888
    8888888888888888888888888888888888888888888888888888888888888888888888888888888888888888888888888888888888888888888888888888888888888888888888888888888888888888
    8888888888888888888888888888888888888888888888888888888888888888888888888888888888888888888888888888888888888888888888888888888888888888888888888888888888888888
    8888888888888888888888888888888888888888888888888888888888888888888888888888888888888888888888888888888888888888888888888888888888888888888888888888888888888888
    8888888888888888888888888888888888888888888888888888888888888888888888888888888888888888888888888888888888888888888888888888888888888888888888888888888888888888
    8888888888888888888888888888888888888888888888888888888888888888888888888888888888888888888888888888888888888888888888888888888888888888888888888888888888888888
    8888888888888888888888888888888888888888888888888888888888888888888888888888888888888888888888888888888888888888888888888888888888888888888888888888888888888888
    8888888888888888888888888888888888888888888888888888888888888888888888888888888888888888888888888888888888888888888888888888888888888888888888888888888888888888
    8888888888888888888888888888888888888888888888888888888888888888888888888888888888888888888888888888888888888888888888888888888888888888888888888888888888888888
    8888888888888888888888888888888888888888888888888888888888888888888888888888888888888888888888888888888888888888888888888888888888888888888888888888888888888888
    8888888888888888888888888888888888888888888888888888888888888888888888888888888888888888888888888888888888888888888888888888888888888888888888888888888888888888
    8888888888888888888888888888888888888888888888888888888888888888888888888888888888888888888888888888888888888888888888888888888888888888888888888888888888888888
    8888888888888888888888888888888888888888888888888888888888888888888888888888888888888888888888888888888888888888888888888888888888888888888888888888888888888888
    8888888888888888888888888888888888888888888888888888888888888888888888888888888888888888888888888888888888888888888888888888888888888888888888888888888888888888
    8888888888888888888888888888888888888888888888888888888888888888888888888888888888888888888888888888888888888888888888888888888888888888888888888888888888888888
    8888888888888888888888888888888888888888888888888888888888888888888888888888888888888888888888888888888888888888888888888888888888888888888888888888888888888888
    8888888888888888888888888888888888888888888888888888888888888888888888888888888888888888888888888888888888888888888888888888888888888888888888888888888888888888
    8888888888888888888888888888888888888888888888888888888888888888888888888888888888888888888888888888888888888888888888888888888888888888888888888888888888888888
    8888888888888888888888888888888888888888888888888888888888888888888888888888888888888888888888888888888888888888888888888888888888888888888888888888888888888888
    ee88888888888888888888888888888888888888888888888888888888888888888888888888888888888888888888888888888888888888888888888888888888888888888888888888888888888888
    """))
current_level = 0
Hero = sprites.create(img("""
        . . . . . . . . . . . . . . . .
        . . . . . f f f f f f . . . . .
        . . . f f e e e e f 2 f . . . .
        . . f f e e e e f 2 2 2 f . . .
        . . f e e e f f e e e e f . . .
        . . f f f f e e 2 2 2 2 e f . .
        . . f e 2 2 2 f f f f e 2 f . .
        . f f f f f f f e e e f f f . .
        . f f e 4 4 e b f 4 4 e e f . .
        . f e e 4 d 4 1 f d d e f f . .
        . . f e e e 4 d d d d f d d f .
        . . . . f e e 4 e e e f b b f .
        . . . . f 2 2 2 4 d d e b b f .
        . . . f f 4 4 4 e d d e b f . .
        . . . f f f f f f e e f f . . .
        . . . . f f . . . f f f . . . .
        """),
    SpriteKind.player)
controller.move_sprite(Hero, 100, 0)
startLevel()

def on_on_update():
    Hero.set_image(img("""
        . . . . . . . . . . . . . . . .
        . . . . . f f f f f f . . . . .
        . . . f f e e e e f 2 f . . . .
        . . f f e e e e f 2 2 2 f . . .
        . . f e e e f f e e e e f . . .
        . . f f f f e e 2 2 2 2 e f . .
        . . f e 2 2 2 f f f f e 2 f . .
        . f f f f f f f e e e f f f . .
        . f f e 4 4 e b f 4 4 e e f . .
        . f e e 4 d 4 1 f d d e f f . .
        . . f e e e 4 d d d d f d d f .
        . . . . f e e 4 e e e f b b f .
        . . . . f 2 2 2 4 d d e b b f .
        . . . f f 4 4 4 e d d e b f . .
        . . . f f f f f f e e f f . . .
        . . . . f f . . . f f f . . . .
        """))
    if Hero.vy < 0:
        Hero.set_image(img("""
            . . . . . f f f f f f . . . . .
            . . . f f e e e e f 2 f . . . .
            . . f f e e e e f 2 2 2 f . . .
            . . f e e e f f e e e e f . . .
            . . f f f f e e 2 2 2 2 e f . .
            . . f e 2 2 2 f f f f e 2 f . .
            . f f f f f f f e e e f f f . .
            . f f e 4 4 e b f 4 4 e e f . .
            . f e e 4 d 4 1 f d d e f f . .
            . f e e 4 4 4 d d d d f d d f .
            . . f e e e 4 4 e e e f b b f .
            . . . . f e e 2 4 d d e b b f .
            . . . . f 2 2 4 e d d e b f . .
            . . . f f 4 4 f f e e f f . . .
            . . . f f f f . . f f f . . . .
            . . . . f f . . . . . . . . . .
            """))
    elif Hero.vy > 0:
        Hero.set_image(img("""
            . . . . . f f f f f f . . . . .
            . . . f f e e e e f 2 f . . . .
            . . f f e e e e f 2 2 2 f . . .
            . . f e e e f f e e e e f . . .
            . . f f f f e e 2 2 2 2 e f . .
            . . f e 2 2 2 f f f f e 2 f . .
            . f f f f f f f e e e f f f . .
            . f f e 4 4 e b f 4 4 e e f . .
            . f e e 4 d 4 1 f d d e f f . .
            . . f e e e 4 d d d d f f f . .
            . . . . f e e 4 e d d f d d f .
            . . . . f 2 2 2 4 e e e b b f .
            . . . f f 4 4 4 e d d e b b f .
            . . . f f f f f f d d e b f . .
            . . . . f f . . . e e f f . . .
            . . . . . . . . . f f f . . . .
            """))
    elif Hero.x % 2 == 0:
        Hero.set_image(img("""
            . . . . . f f f f f f . . . . .
            . . . f f e e e e f 2 f . . . .
            . . f f e e e e f 2 2 2 f . . .
            . . f e e e f f e e e e f . . .
            . . f f f f e e 2 2 2 2 e f . .
            . . f e 2 2 2 f f f f e 2 f . .
            . f f f f f f f e e e f f f . .
            . f f e 4 4 e b f 4 4 e e f . .
            . f e e 4 d 4 1 f d d e f f . .
            . . f e e e 4 d d d d f d d f .
            . . . f f e e 4 e e e f b b f .
            . . . . f 2 2 2 4 d d e b b f .
            . . . . e 2 2 2 e d d e b f . .
            . . . . f 4 4 4 f e e f f . . .
            . . . . . f f f f f f . . . . .
            . . . . . . f f f . . . . . . .
            """))
    else:
        pass
    if Hero.vx < 0:
        Hero.image.flip_x()
game.on_update(on_on_update)

def on_forever():
    scene.camera_follow_sprite(Hero)
forever(on_forever)
