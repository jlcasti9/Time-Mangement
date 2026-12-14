import sys
from PyQt6 import QtWidgets, QtGui, QtCore


class MainWindow(QtWidgets.QMainWindow):
    def __init__(self):
        super().__init__()

        self.setWindowTitle("Minimalistic GUI")
        self.setGeometry(100, 100, 800, 600)

        # Create central widget and set as main window widget
        central_widget = QtWidgets.QWidget(self)
        self.setCentralWidget(central_widget)

        # Create grid layout for central widget
        grid_layout = QtWidgets.QGridLayout(central_widget)

        # Create left panel with buttons
        left_panel = QtWidgets.QVBoxLayout()
        grid_layout.addLayout(left_panel, 0, 0, 4, 1)

        home_button = QtWidgets.QPushButton("Home")
        home_button.clicked.connect(self.show_home)
        left_panel.addWidget(home_button)

        data_analysis_button = QtWidgets.QPushButton("Data Analysis")
        data_analysis_button.clicked.connect(self.show_data_analysis)
        left_panel.addWidget(data_analysis_button)

        reports_button = QtWidgets.QPushButton("Reports")
        reports_button.clicked.connect(self.show_reports)
        left_panel.addWidget(reports_button)

        settings_button = QtWidgets.QPushButton("Settings")
        settings_button.clicked.connect(self.show_settings)
        left_panel.addWidget(settings_button)

        information_button = QtWidgets.QPushButton("Information")
        information_button.clicked.connect(self.show_information)
        left_panel.addWidget(information_button)

        help_button = QtWidgets.QPushButton("Help")
        help_button.clicked.connect(self.show_help)
        left_panel.addWidget(help_button)

        # Create stacked widget for changing content
        self.stacked_widget = QtWidgets.QStackedWidget(central_widget)
        grid_layout.addWidget(self.stacked_widget, 0, 1, 4, 3)

        # Create home widget
        self.home_widget = QtWidgets.QWidget()
        self.stacked_widget.addWidget(self.home_widget)

        home_grid_layout = QtWidgets.QGridLayout(self.home_widget)
        home_grid_layout.addWidget(QtWidgets.QCalendarWidget(), 0, 0, 3, 4)

        home_tasks_label = QtWidgets.QLabel("Tasks")
        home_grid_layout.addWidget(home_tasks_label, 3, 0, 1, 1)

        home_tasks_list = QtWidgets.QListWidget()
        home_tasks_list.addItems(["Task 1", "Task 2", "Task 3"])
        home_grid_layout.addWidget(home_tasks_list, 3, 1, 1, 3)

        # Create data analysis widget
        self.data_analysis_widget = QtWidgets.QWidget()
        self.stacked_widget.addWidget(self.data_analysis_widget)

        data_analysis_grid_layout = QtWidgets.QGridLayout(
            self.data_analysis_widget)
        data_analysis_label = QtWidgets.QLabel("Data Analysis")
        data_analysis_grid_layout.addWidget(data_analysis_label, 0, 0, 1, 1)
        data_analysis_grid_layout.addWidget(
            QtWidgets.QCalendarWidget(), 1, 0, 3, 4)

        # Create reports widget
        self.reports_widget = QtWidgets.QWidget()
        self.stacked_widget.addWidget(self.reports_widget)

        reports_grid_layout = QtWidgets.QGridLayout(self.reports_widget)

        reports_tasks_label = QtWidgets.QLabel("Tasks")
        reports_grid_layout.addWidget(reports_tasks_label, 0, 0, 1, 1)

        reports_tasks_list = QtWidgets.QListWidget()
        reports_tasks_list.addItems(["Task 1", "Task 2", "Task 3"])
        reports_grid_layout.addWidget(reports_tasks_list, 1, 0, 1, 1)

        # Create settings widget
        self.settings_widget = QtWidgets.QWidget()
        self.stacked_widget.addWidget(self.settings_widget)

        settings_grid_layout = QtWidgets.QGridLayout(self.settings_widget)
        settings_label = QtWidgets.QLabel("Settings")
        settings_grid_layout.addWidget(settings_label, 0, 0, 1, 1)

        # Create information widget
        self.information_widget = QtWidgets.QWidget()
        self.stacked_widget.addWidget(self.information_widget)

        information_grid_layout = QtWidgets.QGridLayout(
            self.information_widget)
        information_label = QtWidgets.QLabel("Information")
        information_grid_layout.addWidget(information_label, 0, 0, 1, 1)

        # Create help widget
        self.help_widget = QtWidgets.QWidget()
        self.stacked_widget.addWidget(self.help_widget)

        help_grid_layout = QtWidgets.QGridLayout(self.help_widget)
        help_label = QtWidgets.QLabel("Help")
        help_grid_layout.addWidget(help_label, 0, 0, 1, 1)

    def show_home(self):
        self.stacked_widget.setCurrentIndex(0)

    def show_data_analysis(self):
        self.stacked_widget.setCurrentIndex(1)

    def show_reports(self):
        self.stacked_widget.setCurrentIndex(2)

    def show_settings(self):
        self.stacked_widget.setCurrentIndex(3)

    def show_information(self):
        self.stacked_widget.setCurrentIndex(4)

    def show_help(self):
        self.stacked_widget.setCurrentIndex(5)


if __name__ == "__main__":
    app = QtWidgets.QApplication(sys.argv)
    main_window = MainWindow()
    main_window.show()
    sys.exit(app.exec())
