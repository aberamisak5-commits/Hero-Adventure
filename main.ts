namespace SpriteKind {
    export const Coin = SpriteKind.create()
}
sprites.onOverlap(SpriteKind.Player, SpriteKind.Coin, function (sprite, otherSprite) {
    info.changeScoreBy(1)
})
controller.A.onEvent(ControllerButtonEvent.Pressed, function () {
    if (Hero.vy == 0) {
        Hero.vy = -100
    }
})
scene.onOverlapTile(SpriteKind.Player, sprites.dungeon.hazardLava0, function (sprite, location) {
    game.gameOver(false)
})
scene.onOverlapTile(SpriteKind.Player, sprites.dungeon.chestClosed, function (sprite, location) {
    game.gameOver(true)
    game.setGameOverEffect(true, effects.confetti)
    game.setGameOverEffect(true, effects.smiles)
    game.setGameOverPlayable(true, music.melodyPlayable(music.powerUp), false)
})
scene.onOverlapTile(SpriteKind.Player, sprites.dungeon.chestOpen, function (sprite, location) {
    game.reset()
})
let coin: Sprite = null
let Hero: Sprite = null
scene.setBackgroundColor(9)
Hero = sprites.create(img`
    . . . . . . f f f f f f . . . . 
    . . . . f f e e e e f 2 f . . . 
    . . . f f e e e e f 2 2 2 f . . 
    . . . f e e e f f e e e e f . . 
    . . . f f f f e e 2 2 2 2 e f . 
    . . . f e 2 2 2 f f f f e 2 f . 
    . . f f f f f f f e e e f f f . 
    . . f f e 4 4 e b f 4 4 e e f . 
    . . f e e 4 d 4 1 f d d e f . . 
    . . . f e e e 4 d d d d f . . . 
    . . . . f f e e 4 4 4 e f . . . 
    . . . . . 4 d d e 2 2 2 f . . . 
    . . . . . e d d e 2 2 2 f . . . 
    . . . . . f e e f 4 5 5 f . . . 
    . . . . . . f f f f f f . . . . 
    . . . . . . . f f f . . . . . . 
    `, SpriteKind.Player)
controller.moveSprite(Hero, 100, 0)
tiles.setCurrentTilemap(tilemap`level1`)
Hero.ay = 250
for (let value of tiles.getTilesByType(assets.tile`myTile1`)) {
    coin = sprites.create(img`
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
        `, SpriteKind.Coin)
    tiles.placeOnTile(coin, value)
    tiles.setTileAt(value, assets.tile`transparency16`)
}
forever(function () {
    scene.cameraFollowSprite(Hero)
})
