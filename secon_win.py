from PyQt5.QtWidgets import QWidget, QLabel , QPushButton , QVBoxLayout, QHBoxLayout , QLineEdit
from PyQt5.QtCore import Qt
from inst import *
from final_win import *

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

        self.test2_label = QLabel(txt_test2)
        self.test2_button = QPushButton(txt_starttest2)


        self.test3_label = QLabel(txt_test3)
        self.test3_button = QPushButton(txt_starttest3)
        self.test3_input1 = QLineEdit()
        self.test3_input1.setPlaceholderText(txt_hinttest3)
        self.test3_input2 = QLineEdit()
        self.test3_input2.setPlaceholderText(txt_hinttest3)

        self.button = QPushButton(txt_next2)

        i_layout = QVBoxLayout()
        i_layout.addWidget(self.name_label)    
        i_layout.addWidget(self.name_input)

        i_layout.addWidget(self.age_label, alignment= Qt.AlignLeft)
        i_layout.addWidget(self.age_input, alignment= Qt.AlignLeft)
        i_layout.addWidget(self.test1_label , alignment= Qt.AlignLeft)
        i_layout.addWidget(self.test1_button,alignment= Qt.AlignLeft)
        i_layout.addWidget(self.test1_input, alignment= Qt.AlignLeft)
        i_layout.addWidget(self.test2_label, alignment= Qt.AlignLeft)
        i_layout.addWidget(self.test2_button, alignment= Qt.AlignLeft)
        i_layout.addWidget(self.test3_label, alignment= Qt.AlignLeft)
        i_layout.addWidget(self.test3_button, alignment= Qt.AlignLeft)
        i_layout.addWidget(self.test3_input1, alignment= Qt.AlignLeft)
        i_layout.addWidget(self.test3_input2, alignment= Qt.AlignLeft)
        i_layout.addWidget(self.button, alignment= Qt.AlignCenter)




        self.txt_tiempo = QLabel('00:00:00')
        d_layout = QVBoxLayout()
        d_layout.addWidget(self.txt_tiempo)


        main_layout = QHBoxLayout()
        main_layout.addLayout(i_layout)
        main_layout.addLayout(d_layout)
        self.setLayout(main_layout)


    def connection(self) :
        self.button.clicked.connect(self.next_click)

    def next_click(self) :
        self.hide()
        self.fw = FinalWin()