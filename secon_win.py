from PyQt5.QtWidgets import QWidget, QLabel , QPushButton , QVBoxLayout, QHBoxLayout , QLineEdit
from PyQt5.QtCore import Qt
from inst import txt_title, win_width, win_height, win_x , win_y , txt_name, txt_hintname, txt_age , txt_hintage, txt_starttest1, txt_hinttest1 , txt_test1


class TestWin(QWidget):
    def __init__(self) :
        super().__init__()
        self.set_appear()
        self.initUI()
        self.connection()
        self.show()


    def set_appear(self) :
        self.setWindowTitle(txt_title)
        self.resize(win_width,win_height)
        self.move(win_x,win_y)


    def initUI(self) :
        self.name_label = QLabel(txt_name)
        self.name_input = QLineEdit()
        self.name_input.setPlaceholderText(txt_hintname)

        self.age_label = QLabel(txt_age)
        self.age_input = QLineEdit()
        self.age_input.setPlaceholderText(txt_hintage)

        self.test1_label = QLabel(txt_test1)
        self.test1_button = QPushButton(txt_starttest1)
        self.test1_input = QLineEdit()
        self.test1_input.setPlaceholderText(txt_hinttest1)

        i_layout = QVBoxLayout()
        i_layout.addWidget(self.name_label)    
        i_layout.addWidget(self.name_input)

        i_layout.addWidget(self.age_label)
        i_layout.addWidget(self.age_input)
        i_layout.addWidget(self.test1_label)
        i_layout.addWidget(self.test1_button)
        i_layout.addWidget(self.test1_input)
        self.setLayout(i_layout)


    def connection(self) :
        #self.button.clicked.connect(self.next_click)
        pass


    def next_click(self) :
        #print('Boton')
        pass