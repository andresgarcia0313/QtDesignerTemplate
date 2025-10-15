import sys
# Importa la clase principal de la aplicación y la clase para cargar el archivo .ui
from PyQt6.QtWidgets import QApplication, QMainWindow 
from PyQt6 import uic

# Define la clase de tu ventana
class VentanaPrincipal(QMainWindow):
    def __init__(self):
        super().__init__()
        uic.loadUi("main-window.ui", self)
        self.pushButton.clicked.connect(self.texto)
        
    def texto(self):
        self.label.setText("Texto cambiado")
        
if __name__ == "__main__":
    app = QApplication(sys.argv)
    window = VentanaPrincipal()
    window.show()
    sys.exit(app.exec())