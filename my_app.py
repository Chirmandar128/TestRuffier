from PyQt5.QtWidgets import QWidget, QApplication

from inst import txt_title, win_width, win_height, win_x , win_y


class MainWin(QWidget):
    def __init__(self) :
        super().__init__()
        self.set_appear
        self.initUI()
        self.connection()
        self.show()


    def set_appear(self) :
        self.setWindowTitle(txt_title)
        self.resize(win_width,win_height)
        self.move(win_x,win_y)
        1

    def initUI(self) :
        1

    def connection(self) :
        1

app = QApplication([])
win = MainWin()

app.exec_()