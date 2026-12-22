import sys, random, math
from PySide6.QtCore import Qt, QTimer, QPoint
from PySide6.QtGui import QAction, QPainter, QColor, QPen, QBrush, QFont
from PySide6.QtWidgets import QApplication, QWidget, QMenu, QMessageBox

FOODS = ["Havuç", "Marul", "Ay çekirdeği", "Elma", "Mısır", "Bisküvi"]

class Hamster(QWidget):
    def __init__(self):
        super().__init__()
        self.setWindowFlags(Qt.FramelessWindowHint | Qt.WindowStaysOnTopHint | Qt.Tool)
        self.setAttribute(Qt.WA_TranslucentBackground)
        self.resize(150, 130)
        screen = QApplication.primaryScreen().availableGeometry()
        self.screen_rect = screen
        self.xpos = max(0, screen.width() // 2)
        self.ypos = screen.height() - self.height() - 4
        self.move(self.xpos, self.ypos)
        self.mood = "normal"
        self.food = ""
        self.frame = 0
        self.sulk_until = 0
        self.dragging = False
        self.drag_offset = QPoint()
        self.timer = QTimer(self)
        self.timer.timeout.connect(self.tick)
        self.timer.start(70)
        self.show()

    def tick(self):
        self.frame += 1
        if self.mood == "sulk" and self.frame >= self.sulk_until:
            self.mood = "normal"
        elif self.mood == "happy" and self.frame >= self.sulk_until:
            self.mood = "normal"
        elif self.mood == "eating" and self.frame >= self.sulk_until:
            self.mood = "normal"
        if self.mood == "normal" and self.frame % 3 == 0:
            self.xpos += random.choice([-2, -1, 0, 1, 2])
            self.xpos = max(0, min(self.screen_rect.width()-self.width(), self.xpos))
            self.move(self.xpos, self.ypos)
        self.update()

    def feed(self, food):
        self.food = food
        self.mood = "happy"
        self.sulk_until = self.frame + 24
        self.update()

    def refuse(self):
        self.mood = "sulk"
        self.sulk_until = self.frame + int(60000 / 70)
        self.update()

    def contextMenuEvent(self, event):
        menu = QMenu(self)
        feed_menu = menu.addMenu("🍎 Besle")
        for food in FOODS:
            act = feed_menu.addAction(food)
            act.triggered.connect(lambda checked=False, f=food: self.feed(f))
        menu.addSeparator()
        no = menu.addAction("Vazgeç")
        no.triggered.connect(self.refuse)
        menu.addSeparator()
        quit_action = menu.addAction("Kapat")
        quit_action.triggered.connect(QApplication.quit)
        menu.exec(event.globalPos())

    def mousePressEvent(self, event):
        if event.button() == Qt.LeftButton:
            self.dragging = True
            self.drag_offset = event.globalPosition().toPoint() - self.frameGeometry().topLeft()
            if self.mood == "normal":
                self.mood = "happy"
                self.sulk_until = self.frame + 12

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
        # shadow
        p.setPen(Qt.NoPen); p.setBrush(QColor(0,0,0,35))
        p.drawEllipse(28, 105, 96, 15)
        # feet and body
        p.setBrush(QColor("#e7b77d")); p.drawEllipse(22, 39, 108, 75)
        # ears
        p.setBrush(QColor("#d99a65")); p.drawEllipse(31, 17, 34, 36); p.drawEllipse(87, 17, 34, 36)
        p.setBrush(QColor("#f3b3a8")); p.drawEllipse(39, 25, 18, 20); p.drawEllipse(95, 25, 18, 20)
        # face patch
        p.setBrush(QColor("#f8e4c8")); p.drawEllipse(39, 43, 75, 62)
        # cheeks
        p.setBrush(QColor("#efaaa0")); p.drawEllipse(36, 72, 22, 13); p.drawEllipse(96, 72, 22, 13)
        p.setPen(QPen(QColor("#49352c"), 3))
        if self.mood == "sulk":
            p.drawLine(53, 66, 63, 69); p.drawLine(87, 69, 97, 66)
            p.setPen(QPen(QColor("#49352c"), 2)); p.drawArc(65, 82, 23, 16, 20*16, 140*16)
        else:
            p.setBrush(QColor("#30251f")); p.setPen(Qt.NoPen)
            p.drawEllipse(53, 60, 8, 11); p.drawEllipse(89, 60, 8, 11)
            p.setPen(QPen(QColor("#49352c"), 2)); p.drawArc(65, 76, 23, 18, 200*16, 140*16)
        # nose
        p.setPen(Qt.NoPen); p.setBrush(QColor("#d77f82")); p.drawEllipse(72, 73, 9, 7)
        # food / excitement marks
        p.setPen(QPen(QColor("#e0a52d"), 3))
        if self.mood == "happy":
            p.drawLine(15, 39, 22, 31); p.drawLine(127, 31, 135, 39)
            p.setPen(QPen(QColor("#76513a"), 1))
            p.setFont(QFont("Arial", 9, QFont.Bold))
            p.drawText(22, 12, "YUM!")
        elif self.mood == "sulk":
            p.setPen(QPen(QColor("#7795ad"), 2))
            p.drawLine(34, 62, 39, 69); p.drawLine(111, 62, 116, 69)
        if self.mood == "happy" and self.food:
            p.setPen(QPen(QColor("#76513a"), 1)); p.setFont(QFont("Arial", 8))
            p.drawText(20, 127, self.food)
        p.end()

if __name__ == "__main__":
    app = QApplication(sys.argv)
    pet = Hamster()
    sys.exit(app.exec())
