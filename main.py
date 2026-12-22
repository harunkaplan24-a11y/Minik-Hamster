import sys, random
from PySide6.QtCore import Qt, QTimer, QPoint
from PySide6.QtGui import QAction, QPainter, QColor, QPen, QFont, QIcon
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
        self.resize(150, 130)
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

        if self.mood == "normal" and not self.hidden_by_user and self.frame % 3 == 0:
            self.xpos += random.choice([-2, -1, 0, 1, 2])
            self.xpos = max(0, min(self.screen_rect.width() - self.width(), self.xpos))
            self.move(self.xpos, self.ypos)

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
        p = QPainter(self)
        p.setRenderHint(QPainter.Antialiasing)
        p.translate(0, 3)
        p.setPen(Qt.NoPen)
        p.setBrush(QColor(0, 0, 0, 35))
        p.drawEllipse(28, 105, 96, 15)

        p.setBrush(QColor("#e7b77d"))
        p.drawEllipse(22, 39, 108, 75)
        p.setBrush(QColor("#d99a65"))
        p.drawEllipse(31, 17, 34, 36)
        p.drawEllipse(87, 17, 34, 36)
        p.setBrush(QColor("#f3b3a8"))
        p.drawEllipse(39, 25, 18, 20)
        p.drawEllipse(95, 25, 18, 20)
        p.setBrush(QColor("#f8e4c8"))
        p.drawEllipse(39, 43, 75, 62)
        p.setBrush(QColor("#efaaa0"))
        p.drawEllipse(36, 72, 22, 13)
        p.drawEllipse(96, 72, 22, 13)

        p.setPen(QPen(QColor("#49352c"), 3))
        if self.mood == "sulk":
            p.drawLine(53, 66, 63, 69)
            p.drawLine(87, 69, 97, 66)
            p.setPen(QPen(QColor("#49352c"), 2))
            p.drawArc(65, 82, 23, 16, 20 * 16, 140 * 16)
        elif self.hungry:
            p.setBrush(QColor("#30251f"))
            p.setPen(Qt.NoPen)
            p.drawEllipse(53, 60, 8, 11)
            p.drawEllipse(89, 60, 8, 11)
            p.setBrush(QColor("#49352c"))
            p.drawEllipse(69, 79, 15, 18)
        else:
            p.setBrush(QColor("#30251f"))
            p.setPen(Qt.NoPen)
            p.drawEllipse(53, 60, 8, 11)
            p.drawEllipse(89, 60, 8, 11)
            p.setPen(QPen(QColor("#49352c"), 2))
            p.drawArc(65, 76, 23, 18, 200 * 16, 140 * 16)

        p.setPen(Qt.NoPen)
        p.setBrush(QColor("#d77f82"))
        p.drawEllipse(72, 73, 9, 7)

        # Komik bıyık seçenekleri
        if self.mustache != "Yok":
            p.setPen(QPen(QColor("#49352c"), 4 if self.mustache == "Kalın bıyık" else 2))
            if self.mustache == "Kıvrık bıyık":
                p.drawArc(55, 74, 24, 15, 200 * 16, 145 * 16)
                p.drawArc(75, 74, 24, 15, 195 * 16, 145 * 16)
                p.drawLine(57, 82, 52, 77)
                p.drawLine(97, 82, 102, 77)
            elif self.mustache == "Dedem bıyığı":
                p.drawArc(54, 77, 29, 13, 185 * 16, 170 * 16)
                p.drawArc(73, 77, 29, 13, 185 * 16, 170 * 16)
            elif self.mustache == "Minik bıyık":
                p.drawLine(65, 82, 86, 82)
            else:
                p.drawArc(54, 77, 30, 15, 185 * 16, 170 * 16)
                p.drawArc(72, 77, 30, 15, 185 * 16, 170 * 16)

        # Kıyafetler
        if self.outfit == "Kırmızı atkı":
            p.setPen(QPen(QColor("#b52b35"), 8, Qt.SolidLine, Qt.RoundCap))
            p.drawLine(45, 94, 105, 94)
            p.drawLine(91, 95, 86, 111)
        elif self.outfit == "Papyon":
            p.setPen(Qt.NoPen)
            p.setBrush(QColor("#b52b35"))
            p.drawPolygon([QPoint(70, 91), QPoint(59, 85), QPoint(59, 97)])
            p.drawPolygon([QPoint(81, 91), QPoint(92, 85), QPoint(92, 97)])
            p.setBrush(QColor("#f0c34e"))
            p.drawEllipse(68, 87, 15, 9)
        elif self.outfit in ("Mavi kazak", "Yılbaşı kostümü"):
            p.setPen(Qt.NoPen)
            p.setBrush(QColor("#477eb5") if self.outfit == "Mavi kazak" else QColor("#b52b35"))
            p.drawRoundedRect(39, 91, 76, 19, 8, 8)
            p.setPen(QPen(QColor("#ffffff"), 2))
            if self.outfit == "Yılbaşı kostümü":
                p.drawLine(77, 93, 77, 108)
                p.drawLine(45, 100, 109, 100)
        elif self.outfit == "Pelerin":
            p.setPen(Qt.NoPen)
            p.setBrush(QColor("#7b3fa1"))
            p.drawPolygon([QPoint(35, 80), QPoint(25, 111), QPoint(120, 111), QPoint(111, 80)])

        # Şapkalar
        if self.hat == "🎅 Yılbaşı şapkası":
            p.setPen(Qt.NoPen)
            p.setBrush(QColor("#c92d38"))
            p.drawPolygon([QPoint(39, 35), QPoint(72, 2), QPoint(108, 35)])
            p.setBrush(QColor("#ffffff"))
            p.drawRoundedRect(35, 32, 78, 9, 4, 4)
            p.drawEllipse(66, 0, 13, 13)
        elif self.hat == "Silindir şapka":
            p.setPen(Qt.NoPen)
            p.setBrush(QColor("#292929"))
            p.drawRoundedRect(53, 5, 47, 34, 5, 5)
            p.drawRect(45, 34, 63, 6)
            p.setBrush(QColor("#b52b35"))
            p.drawRect(54, 29, 45, 5)
        elif self.hat == "Kovboy şapkası":
            p.setPen(Qt.NoPen)
            p.setBrush(QColor("#9a6337"))
            p.drawEllipse(35, 26, 82, 15)
            p.drawRoundedRect(54, 10, 45, 25, 8, 8)
            p.setBrush(QColor("#d9ad62"))
            p.drawRect(56, 29, 41, 4)
        elif self.hat == "Bere":
            p.setPen(Qt.NoPen)
            p.setBrush(QColor("#4d8b65"))
            p.drawPie(40, 7, 75, 48, 0, 180 * 16)
            p.drawRoundedRect(39, 34, 78, 8, 4, 4)
            p.drawEllipse(72, 3, 12, 12)
        elif self.hat == "Taç":
            p.setPen(QPen(QColor("#b88719"), 2))
            p.setBrush(QColor("#f2c94c"))
            p.drawPolygon([QPoint(45, 35), QPoint(49, 13), QPoint(65, 27), QPoint(76, 7), QPoint(88, 27), QPoint(105, 13), QPoint(109, 35)])

        if self.mood == "happy":
            p.setPen(QPen(QColor("#e0a52d"), 3))
            p.drawLine(15, 39, 22, 31)
            p.drawLine(127, 31, 135, 39)
            p.setPen(QPen(QColor("#76513a"), 1))
            p.setFont(QFont("Arial", 9, QFont.Bold))
            p.drawText(22, 12, "YUM!")
        elif self.hungry:
            p.setPen(QPen(QColor("#d77f35"), 3))
            p.drawText(18, 14, "ACIKTIM!")
            if self.frame < self.tap_until:
                # Pati hareketi / ekrana vurma efekti
                p.setPen(QPen(QColor("#d77f35"), 4))
                offset = 8 if (self.frame // 5) % 2 else 0
                p.drawLine(118, 91 - offset, 143, 76 - offset)
                p.drawLine(137, 76 - offset, 143, 76 - offset)
                p.drawLine(143, 76 - offset, 141, 83 - offset)
        elif self.mood == "sulk":
            p.setPen(QPen(QColor("#7795ad"), 2))
            p.drawLine(34, 62, 39, 69)
            p.drawLine(111, 62, 116, 69)

        if self.mood == "happy" and self.food:
            p.setPen(QPen(QColor("#76513a"), 1))
            p.setFont(QFont("Arial", 8))
            p.drawText(20, 127, self.food)
        p.end()

if __name__ == "__main__":
    app = QApplication(sys.argv)
    app.setQuitOnLastWindowClosed(False)
    pet = Hamster()
    sys.exit(app.exec())
