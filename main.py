import sys, random
from PySide6.QtCore import Qt, QTimer, QPoint, QByteArray, QRectF
from PySide6.QtGui import QAction, QPainter, QColor, QPen, QFont, QIcon
from PySide6.QtSvg import QSvgRenderer
from hamster_art import build_hamster_svg
from PySide6.QtWidgets import (
    QApplication, QWidget, QMenu, QSystemTrayIcon, QStyle
)

FOODS = ["Havuç", "Marul", "Ay çekirdeği", "Elma", "Mısır", "Bisküvi"]
TICK_MS = 70
HUNGER_AFTER_MS = 30 * 60 * 1000

class Hamster(QWidget):
    def __init__(self):
        super().__init__()
        self.setWindowFlags(Qt.FramelessWindowHint | Qt.WindowStaysOnTopHint | Qt.Tool)
        self.setAttribute(Qt.WA_TranslucentBackground)
        self.resize(180, 190)
        self.screen_rect = QApplication.primaryScreen().availableGeometry()
        self.xpos = max(0, self.screen_rect.width() // 2)
        self.ypos = self.screen_rect.height() - self.height() - 4
        self.move(self.xpos, self.ypos)

        self.mood = "normal"
        self.food = ""
        self.hat = "Yok"
        self.outfit = "Yok"
        self.mustache = "Yok"
        self.frame = 0
        self.mood_until = 0
        self.dragging = False
        self.drag_offset = QPoint()
        self.hidden_by_user = False
        self.hungry = False
        self.hunger_frames = 0
        self.last_alert_frame = 0
        self.tap_until = 0
        self.walk_direction = 1
        self.walk_tick = 0

        self.tray = QSystemTrayIcon(self)
        self.tray.setIcon(self.style().standardIcon(QStyle.SP_ComputerIcon))
        self.tray.setToolTip("Minik Hamster - arka planda çalışıyor")
        tray_menu = QMenu()
        show_action = tray_menu.addAction("Hamsterı göster")
        show_action.triggered.connect(self.show_pet)
        hide_action = tray_menu.addAction("Hamsterı gizle")
        hide_action.triggered.connect(self.hide_pet)
        tray_menu.addSeparator()
        exit_action = tray_menu.addAction("Programdan tamamen çık")
        exit_action.triggered.connect(QApplication.quit)
        self.tray.setContextMenu(tray_menu)
        self.tray.activated.connect(self.tray_activated)
        self.tray.show()

        self.timer = QTimer(self)
        self.timer.timeout.connect(self.tick)
        self.timer.start(TICK_MS)
        self.show()

    def tray_activated(self, reason):
        if reason == QSystemTrayIcon.DoubleClick:
            self.show_pet()

    def show_pet(self):
        self.hidden_by_user = False
        self.show()
        self.raise_()
        self.activateWindow()

    def hide_pet(self):
        self.hidden_by_user = True
        self.hide()
        self.tray.showMessage(
            "Minik Hamster",
            "Arka planda çalışıyorum. Acıkınca sana haber vereceğim. 🐹",
            QSystemTrayIcon.Information,
            3500
        )

    def become_hungry(self):
        self.hungry = True
        self.mood = "hungry"
        self.food = ""
        self.last_alert_frame = self.frame
        self.tap_until = self.frame + 100
        self.hidden_by_user = False
        self.move_to_attention_position()
        self.show()
        self.raise_()
        QApplication.beep()
        self.tray.showMessage(
            "Hamster acıktı! 🐹",
            "Biraz yemek verir misin?",
            QSystemTrayIcon.Information,
            5000
        )

    def move_to_attention_position(self):
        self.xpos = max(0, self.screen_rect.width() // 2 - self.width() // 2)
        self.ypos = self.screen_rect.height() - self.height() - 4
        self.move(self.xpos, self.ypos)

    def tick(self):
        self.frame += 1
        self.hunger_frames += 1

        if not self.hungry and self.hunger_frames * TICK_MS >= HUNGER_AFTER_MS:
            self.become_hungry()

        # Acıkınca belirli aralıklarla tekrar sesli uyarı verir.
        if self.hungry and self.frame - self.last_alert_frame >= int(120000 / TICK_MS):
            self.last_alert_frame = self.frame
            QApplication.beep()
            self.tap_until = self.frame + 65

        if self.mood in ("sulk", "happy") and self.frame >= self.mood_until:
            self.mood = "hungry" if self.hungry else "normal"

        if self.mood == "normal" and not self.hidden_by_user:
            # Rastgele sıçramak yerine küçük adımlarla yürür; ekrana gelince yön değiştirir.
            self.walk_tick += 1
            if self.walk_tick % 2 == 0:
                self.xpos += self.walk_direction * 1.6
                min_x = self.screen_rect.x()
                max_x = min_x + self.screen_rect.width() - self.width()
                if self.xpos <= min_x or self.xpos >= max_x:
                    self.walk_direction *= -1
                    self.xpos = max(min_x, min(max_x, self.xpos))
                self.move(round(self.xpos), self.ypos)

        # Acıkınca küçük bir patiyle ekrana vuruyormuş gibi hareket eder.
        if self.hungry and self.frame < self.tap_until:
            self.update()
        else:
            self.update()

    def set_accessory(self, kind, value):
        setattr(self, kind, value)
        self.update()

    def feed(self, food):
        self.food = food
        self.hungry = False
        self.hunger_frames = 0
        self.mood = "happy"
        self.mood_until = self.frame + 35
        self.tap_until = 0
        self.show()
        self.update()

    def refuse(self):
        self.mood = "sulk"
        self.mood_until = self.frame + int(60000 / TICK_MS)
        self.update()

    def contextMenuEvent(self, event):
        menu = QMenu(self)
        feed_menu = menu.addMenu("🍎 Besle")
        for food in FOODS:
            act = feed_menu.addAction(food)
            act.triggered.connect(lambda checked=False, f=food: self.feed(f))
        dress_menu = menu.addMenu("🎩 Süsle")
        hats = dress_menu.addMenu("Şapkalar")
        for hat in ["Yok", "🎅 Yılbaşı şapkası", "Silindir şapka", "Kovboy şapkası", "Bere", "Taç"]:
            act = hats.addAction(hat)
            act.triggered.connect(lambda checked=False, h=hat: self.set_accessory("hat", h))
        clothes = dress_menu.addMenu("Kıyafetler")
        for outfit in ["Yok", "Kırmızı atkı", "Papyon", "Mavi kazak", "Pelerin", "Yılbaşı kostümü"]:
            act = clothes.addAction(outfit)
            act.triggered.connect(lambda checked=False, o=outfit: self.set_accessory("outfit", o))
        mustaches = dress_menu.addMenu("Komik bıyıklar")
        for mustache in ["Yok", "Kıvrık bıyık", "Kalın bıyık", "Dedem bıyığı", "Minik bıyık"]:
            act = mustaches.addAction(mustache)
            act.triggered.connect(lambda checked=False, m=mustache: self.set_accessory("mustache", m))
        menu.addSeparator()
        no = menu.addAction("Vazgeç")
        no.triggered.connect(self.refuse)
        menu.addSeparator()
        hide_action = menu.addAction("Kapat")
        hide_action.triggered.connect(self.hide_pet)
        menu.exec(event.globalPos())

    def closeEvent(self, event):
        # Pencere kapatılırsa uygulama sonlanmaz; sistem tepsisinde kalır.
        event.ignore()
        self.hide_pet()

    def mousePressEvent(self, event):
        if event.button() == Qt.LeftButton:
            self.dragging = True
            self.drag_offset = event.globalPosition().toPoint() - self.frameGeometry().topLeft()
            if self.hungry:
                self.feed("Sevildi")
            elif self.mood == "normal":
                self.mood = "happy"
                self.mood_until = self.frame + 12

    def mouseMoveEvent(self, event):
        if self.dragging:
            p = event.globalPosition().toPoint() - self.drag_offset
            self.move(p)
            self.xpos, self.ypos = p.x(), p.y()

    def mouseReleaseEvent(self, event):
        self.dragging = False

    def paintEvent(self, event):
        # Render the layered hamster artwork instead of the old primitive cartoon.
        svg = build_hamster_svg(
            mood=self.mood,
            hat=self.hat,
            outfit=self.outfit,
            mustache=self.mustache,
            frame=self.frame,
            food=self.food,
            tapping=self.hungry and self.frame < self.tap_until
        )
        renderer = QSvgRenderer(QByteArray(svg.encode("utf-8")))
        painter = QPainter(self)
        painter.setRenderHint(QPainter.Antialiasing)
        renderer.render(painter, QRectF(0, 0, self.width(), self.height()))
        painter.end()

if __name__ == "__main__":
    app = QApplication(sys.argv)
    app.setQuitOnLastWindowClosed(False)
    pet = Hamster()
    sys.exit(app.exec())
