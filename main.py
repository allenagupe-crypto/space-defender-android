
from kivy.app import App
from kivy.uix.widget import Widget
from kivy.uix.label import Label
from kivy.uix.button import Button
from kivy.uix.floatlayout import FloatLayout
from kivy.graphics import Color, Ellipse, Rectangle
from kivy.clock import Clock
from random import randint, uniform

class SpaceGame(Widget):
    def __init__(self, **kwargs):
        super().__init__(**kwargs)
        self.player_x = 0.5
        self.bullets = []
        self.enemies = []
        self.score = 0
        self.health = 3
        self.game_over = False
        self.message = Label(
            text="SPACE DEFENDER",
            font_size="25sp",
            pos_hint={"center_x": 0.5, "center_y": 0.9}
        )
        self.add_widget(self.message)
        Clock.schedule_interval(self.update, 1/60)
        Clock.schedule_interval(self.spawn_enemy, 1.2)

    def on_touch_down(self, touch):
        if touch.y < self.height * 0.25:
            self.player_x = touch.x / self.width
            self.shoot()
        else:
            self.player_x = touch.x / self.width
        return True

    def shoot(self):
        if not self.game_over:
            self.bullets.append([self.player_x * self.width,
                                 self.height * 0.15])

    def spawn_enemy(self, dt):
        if not self.game_over:
            self.enemies.append([
                randint(30, max(31, int(self.width - 30))),
                self.height
            ])

    def update(self, dt):
        self.canvas.clear()
        with self.canvas:
            Color(0.02, 0.02, 0.12)
            Rectangle(pos=self.pos, size=self.size)

            Color(1, 1, 1)
            for _ in range(25):
                Ellipse(
                    pos=(randint(0, int(self.width)),
                         randint(0, int(self.height))),
                    size=(2, 2)
                )

            Color(0.1, 0.8, 1)
            Ellipse(
                pos=(self.player_x * self.width - 22,
                     self.height * 0.07),
                size=(44, 45)
            )

            Color(1, 0.9, 0.1)
            for bullet in self.bullets[:]:
                bullet[1] += 9
                Ellipse(pos=bullet, size=(7, 15))
                if bullet[1] > self.height:
                    self.bullets.remove(bullet)

            Color(1, 0.2, 0.25)
            for enemy in self.enemies[:]:
                enemy[1] -= 2
                Ellipse(pos=enemy, size=(35, 35))

                if enemy[1] < 0:
                    self.enemies.remove(enemy)
                    self.health -= 1

            for bullet in self.bullets[:]:
                for enemy in self.enemies[:]:
                    if (abs(bullet[0] - enemy[0]) < 30 and
                        abs(bullet[1] - enemy[1]) < 30):
                        if bullet in self.bullets:
                            self.bullets.remove(bullet)
                        if enemy in self.enemies:
                            self.enemies.remove(enemy)
                        self.score += 10
                        break

        if self.health <= 0:
            self.game_over = True

        if self.game_over:
            self.message.text = (
                "GAME OVER\nScore: " + str(self.score) +
                "\nRestart the app to play again"
            )
        else:
            self.message.text = (
                "SPACE DEFENDER\nScore: " + str(self.score) +
                "   Health: " + str(self.health)
            )


class SpaceDefenderApp(App):
    def build(self):
        root = FloatLayout()
        game = SpaceGame()
        root.add_widget(game)
        return root

if __name__ == "__main__":
    SpaceDefenderApp().run()
Add Space Defender Android game.
