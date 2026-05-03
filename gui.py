import sys

from PyQt5.QtWidgets import (
    QApplication,
    QGridLayout,
    QGroupBox,
    QHBoxLayout,
    QLabel,
    QLineEdit,
    QMainWindow,
    QMessageBox,
    QPushButton,
    QTextEdit,
    QVBoxLayout,
    QWidget,
)

from main import comp, parse


class ComplexCalculatorGUI(QMainWindow):
    def __init__(self):
        super().__init__()
        self.setWindowTitle("Complex Number Calculator")
        self.setMinimumWidth(500)
        self._build_ui()

    def _build_ui(self):
        central = QWidget()
        self.setCentralWidget(central)

        main_layout = QVBoxLayout(central)

        input_group = QGroupBox("Enter Complex Numbers (format: a+bi)")
        input_layout = QGridLayout()
        input_group.setLayout(input_layout)

        self.first_input = QLineEdit()
        self.first_input.setPlaceholderText("Example: 3+4i")
        self.second_input = QLineEdit()
        self.second_input.setPlaceholderText("Example: 1+2i")

        input_layout.addWidget(QLabel("First complex number:"), 0, 0)
        input_layout.addWidget(self.first_input, 0, 1)
        input_layout.addWidget(QLabel("Second complex number:"), 1, 0)
        input_layout.addWidget(self.second_input, 1, 1)

        main_layout.addWidget(input_group)

        buttons_layout = QHBoxLayout()
        self.add_button = QPushButton("Add")
        self.sub_button = QPushButton("Subtract")
        self.mul_button = QPushButton("Multiply")
        self.div_button = QPushButton("Divide")
        self.conj_button = QPushButton("Conjugate (First)")
        self.clear_button = QPushButton("Clear Output")

        buttons_layout.addWidget(self.add_button)
        buttons_layout.addWidget(self.sub_button)
        buttons_layout.addWidget(self.mul_button)
        buttons_layout.addWidget(self.div_button)
        buttons_layout.addWidget(self.conj_button)
        buttons_layout.addWidget(self.clear_button)
        main_layout.addLayout(buttons_layout)

        self.result_box = QTextEdit()
        self.result_box.setReadOnly(True)
        self.result_box.setPlaceholderText("Result will appear here...")
        main_layout.addWidget(self.result_box)

        self.add_button.clicked.connect(self._add)
        self.sub_button.clicked.connect(self._subtract)
        self.mul_button.clicked.connect(self._multiply)
        self.div_button.clicked.connect(self._divide)
        self.conj_button.clicked.connect(self._conjugate_first)
        self.clear_button.clicked.connect(self._clear_output)

    def _parse_complex(self, text):
        try:
            real, imag = parse(text.strip())
            return comp(real, imag)
        except Exception:
            self._show_error(
                "Invalid input format. Use the form a+bi (example: 3+4i)."
            )
            return None

    def _format_result(self, value):
        sign = "+" if value.imag >= 0 else "-"
        imag_abs = abs(value.imag)
        return f"{value.real} {sign} {imag_abs}i"

    def _append_result(self, operation, result):
        self.result_box.append(f"{operation}: {self._format_result(result)}")

    def _get_both(self):
        first = self._parse_complex(self.first_input.text())
        if first is None:
            return None, None
        second = self._parse_complex(self.second_input.text())
        if second is None:
            return None, None
        return first, second

    def _add(self):
        first, second = self._get_both()
        if first is None:
            return
        self._append_result("Add", first.add(second))

    def _subtract(self):
        first, second = self._get_both()
        if first is None:
            return
        self._append_result("Subtract", first.sub(second))

    def _multiply(self):
        first, second = self._get_both()
        if first is None:
            return
        self._append_result("Multiply", first.multi(second))

    def _divide(self):
        first, second = self._get_both()
        if first is None:
            return
        try:
            self._append_result("Divide", first.div(second))
        except ZeroDivisionError:
            self._show_error("Cannot divide by 0+0i.")

    def _conjugate_first(self):
        first = self._parse_complex(self.first_input.text())
        if first is None:
            return
        self._append_result("Conjugate (First)", first.conj())

    def _clear_output(self):
        self.result_box.clear()

    def _show_error(self, message):
        QMessageBox.critical(self, "Input Error", message)


def main():
    app = QApplication(sys.argv)
    window = ComplexCalculatorGUI()
    window.show()
    sys.exit(app.exec_())


if __name__ == "__main__":
    main()
