from PyQt5.QtWidgets import QWidget, QApplication, QLabel , QPushButton , QVBoxLayout
from PyQt5.QtCore import Qt
from inst import txt_title, win_width, win_height, win_x , win_y , txt_hello , txt_next, txt_instruction
from secon_win import TestWin


class MainWin(QWidget):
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
        self.hello_txt = QLabel('¡Bienvenido al Programa de detección de estado de salud!')
        self.instruccion = QLabel('Esta aplicación le permite usar la prueba de Ruffier para realizar un diagnóstico inicial de su salud.\n'
                   'La prueba de Ruffier es un conjunto de ejercicios físicos diseñado para evaluar su rendimiento cardíaco durante el esuferzo físico.\n'
                   'El sujeto se tumba en posición supina durante 5 minutos y se toma la frecuencia del pulso durante 15 segundos; \n'
                   'luego, dentro de 45 segundos, el sujeto realiza 30 sentadillas.\n'
                   'Cuando el ejercicio termina, el sujeto se tumba y se toman sus pulsaciones de nuevo durante 15 segundos\n'
                   'y luego durante los últimos 15 segundos del primer minuto del periodo de recuperación.\n'
                   '¡Importante! Si no se siente bien durante la prueba (mareos,\n'
                   'tinnitus, falta de respiración, etc.), detenga la prueba y consulte con un médico.' )
        self.button = QPushButton('Iniciar')
        self.layout = QVBoxLayout()
        self.layout.addWidget(self.hello_txt)            
        self.layout.addWidget(self.instruccion)
        self.layout.addWidget(self.button, alignment= Qt.AlignCenter)
        self.setLayout(self.layout)

    def connection(self) :
        self.button.clicked.connect(self.next_click)



    def next_click(self) :
        self.hide()
        self.tw = TestWin()

app = QApplication([])
win = MainWin()

app.exec_()