"""
moht_create_a_real-t.py

A real-time automation script dashboard using Python.

Features:
    1. Automated script execution using threads.
    2. Real-time monitoring of script execution status.
    3. User-friendly dashboard for script management.

Requirements:
    1. Python 3.x
    2. PyQt5 for GUI
    3. threading for concurrent script execution

Author: Moht
"""

import sys
from PyQt5.QtWidgets import QApplication, QWidget, QVBoxLayout, QPushButton, QTextEdit, QFileDialog
import threading
import time

class ScriptDashboard(QWidget):
    def __init__(self):
        super().__init__()

        self.initUI()

    def initUI(self):
        self.setGeometry(300, 300, 400, 300)
        self.setWindowTitle("Real-Time Automation Script Dashboard")

        self.layout = QVBoxLayout()
        self.setLayout(self.layout)

        self.scriptTextEdit = QTextEdit()
        self.layout.addWidget(self.scriptTextEdit)

        self.executeButton = QPushButton("Execute Script")
        self.executeButton.clicked.connect(self.executeScript)
        self.layout.addWidget(self.executeButton)

        self.statusTextEdit = QTextEdit()
        self.statusTextEdit.setReadOnly(True)
        self.layout.addWidget(self.statusTextEdit)

        self.stopButton = QPushButton("Stop Script")
        self.stopButton.clicked.connect(self.stopScript)
        self.layout.addWidget(self.stopButton)

        self.loadButton = QPushButton("Load Script")
        self.loadButton.clicked.connect(self.loadScript)
        self.layout.addWidget(self.loadButton)

        self.show()

    def executeScript(self):
        script = self.scriptTextEdit.toPlainText()
        if script:
            self.thread = threading.Thread(target=self.runScript, args=(script,))
            self.thread.start()

    def runScript(self, script):
        try:
            exec(script)
            self.updateStatus("Script executed successfully.")
        except Exception as e:
            self.updateStatus("Error executing script: " + str(e))

    def stopScript(self):
        self.thread.do_run = False

    def loadScript(self):
        filename, _ = QFileDialog.getOpenFileName(self, "Load Script", "", "Python scripts (*.py)")
        if filename:
            with open(filename, "r") as file:
                script = file.read()
                self.scriptTextEdit.setText(script)

    def updateStatus(self, message):
        self.statusTextEdit.append(message)

if __name__ == "__main__":
    app = QApplication(sys.argv)
    dashboard = ScriptDashboard()
    sys.exit(app.exec_())