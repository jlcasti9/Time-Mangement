import sys
from PyQt6.QtWidgets import QApplication, QMainWindow, QPushButton, QWidget, QLabel, QLineEdit, QVBoxLayout, QGridLayout
from PyQt6.QtCore import Qt
from PyQt6.QtGui import QFont, QIcon
import userdata
import Task
import Goal


class MainWindow(QMainWindow):
    def __init__(self):
        super().__init__()
        self.setWindowTitle("ADHD Time Management GUI")
        self.setGeometry(100, 100, 800, 600)
        self.setStyleSheet("background-color: #010101;")
        userdata.init()

        # Create a central widget for the main window
        widget = QWidget()
        self.setCentralWidget(widget)

        # Create a vertical layout for the central widget
        layout = QVBoxLayout()
        widget.setLayout(layout)

        # Add some spacing between the buttons
        layout.addSpacing(50)

        # Create a label and button for the main window and center them
        label = QLabel("ADHD Task Management App")
        label.setFont(QFont("Arial", 20))
        label.setStyleSheet("color: white;")
        label.setAlignment(Qt.AlignmentFlag.AlignCenter)
        layout.addWidget(label)

        # Add some spacing between the buttons
        layout.addSpacing(50)

        # New Task Button
        self.new_task_window = None
        self.new_task_button = QPushButton("New Task")
        self.new_task_button.setStyleSheet(
            '''QPushButton{color: white; background-color: #171717; border-radius: 10px;}
            QPushButton:pressed{background-color: qlineargradient(x1:0, y1:0, x2:0, y2:1, stop:0 #dadbde, stop:1 #f6f7fa); border-radius: 10px;}
            ''')
        self.new_task_button.setFixedSize(200, 50)
        self.new_task_button.setFont(QFont("Times", 14))
        layout.addWidget(self.new_task_button,
                         alignment=Qt.AlignmentFlag.AlignCenter)
        self.new_task_button.clicked.connect(self.create_new_task)

        # New Goal Button
        self.new_goal_window = None
        self.new_goal_button = QPushButton("New Goal")
        self.new_goal_button.setStyleSheet(
            '''QPushButton{color: white; background-color: #171717; border-radius: 10px;}
            QPushButton:pressed{background-color: qlineargradient(x1:0, y1:0, x2:0, y2:1, stop:0 #dadbde, stop:1 #f6f7fa); border-radius: 10px;}
            ''')
        self.new_goal_button.setFixedSize(200, 50)
        self.new_goal_button.setFont(QFont("Times", 14))
        layout.addWidget(self.new_goal_button,
                         alignment=Qt.AlignmentFlag.AlignCenter)
        self.new_goal_button.clicked.connect(self.create_new_goal)

        # Display Tasks Button
        self.display_tasks_window = None
        self.display_tasks_button = QPushButton("Display Tasks")
        self.display_tasks_button.setStyleSheet(
            '''QPushButton{color: white; background-color: #171717; border-radius: 10px;}
            QPushButton:pressed{background-color: qlineargradient(x1:0, y1:0, x2:0, y2:1, stop:0 #dadbde, stop:1 #f6f7fa); border-radius: 10px;}
            ''')
        self.display_tasks_button.setFixedSize(200, 50)
        self.display_tasks_button.setFont(QFont("Times", 14))
        layout.addWidget(self.display_tasks_button,
                         alignment=Qt.AlignmentFlag.AlignCenter)
        self.display_tasks_button.clicked.connect(self.display_tasks)

        # Add some spacing between the buttons
        layout.addSpacing(50)

        # Reset Data Button
        self.reset_button = QPushButton("Reset Data")
        self.reset_button.setStyleSheet(
            '''QPushButton{color: white; background-color: #171717; border-radius: 10px;}
            QPushButton:pressed{background-color: qlineargradient(x1:0, y1:0, x2:0, y2:1, stop:0 #dadbde, stop:1 #f6f7fa); border-radius: 10px;}
            ''')
        self.reset_button.setFixedSize(100, 50)
        self.reset_button.setFont(QFont("Arial", 11))
        layout.addWidget(self.reset_button,
                         alignment=Qt.AlignmentFlag.AlignCenter | Qt.AlignmentFlag.AlignBottom)
        self.reset_button.clicked.connect(self.reset_data)

    def create_new_task(self):
        # Create a new window to input task information
        self.new_task_window = NewTaskWindow()
        self.new_task_window.setGeometry(self.frameGeometry().center().x(
        ) - 200, self.frameGeometry().center().y() - 150, 400, 300)
        self.new_task_window.show()

    def display_tasks(self):
        # if userdata.current_tasks is empty then display a message saying there are no tasks
        if len(userdata.current_tasks) == 0:
            self.no_tasks_window = NoTasksWindow()
            self.no_tasks_window.setGeometry(self.frameGeometry().center().x(
            ) - 200, self.frameGeometry().center().y() - 150, 400, 300)
            self.no_tasks_window.show()
        else:
            self.display_tasks_window = DisplayTasksWindow()
            self.display_tasks_window.setGeometry(self.frameGeometry().center().x(
            ) - 200, self.frameGeometry().center().y() - 150, 400, 300)
            self.display_tasks_window.show()

    def create_new_goal(self):
        self.new_goal_window = NewGoalWindow()
        self.new_goal_window.setGeometry(self.frameGeometry().center().x(
        ) - 200, self.frameGeometry().center().y() - 150, 400, 300)
        self.new_goal_window.show()

    def reset_data(self):
        self.resetwindow = ResetWindow()
        self.resetwindow.setGeometry(self.frameGeometry().center().x(
        ) - 200, self.frameGeometry().center().y() - 150, 400, 300)
        self.resetwindow.show()

# Create a new window to confirm that the user wants to reset the data


class ResetWindow(QWidget):
    def __init__(self):
        super().__init__()
        self.setWindowTitle("Reset Data")
        self.setGeometry(100, 100, 400, 300)
        self.setStyleSheet("background-color: #010101;")
        self.setWindowIcon(QIcon("images/icon.png"))

        # Create a label and button for the reset window
        label = QLabel("Are you sure you want to reset your data?")
        label.setStyleSheet("color: white;")
        label.setFont(QFont("Arial", 12))
        label.setAlignment(Qt.AlignmentFlag.AlignCenter)
        self.reset_button = QPushButton("Reset")
        self.reset_button.setStyleSheet(
            '''QPushButton{color: white; background-color: red; border-radius: 10px;}
            QPushButton:pressed{background-color: qlineargradient(x1:0, y1:0, x2:0, y2:1, stop:0 #dadbde, stop:1 #f6f7fa); border-radius: 10px;}
            ''')
        self.reset_button.setFixedSize(200, 50)
        self.reset_button.setFont(QFont("Arial", 11))

        # Create a vertical layout for the reset window
        layout = QVBoxLayout()
        layout.addWidget(label)
        layout.addWidget(self.reset_button,
                         alignment=Qt.AlignmentFlag.AlignCenter)
        self.setLayout(layout)

        # Connect the reset button to the reset_data function
        self.reset_button.clicked.connect(self.reset_data)

    def reset_data(self):
        userdata.reset()
        self.close()

# Create a new window to input task information


class NewTaskWindow(QWidget):
    def __init__(self):
        super().__init__()
        self.setWindowTitle("Create New Task")
        self.setGeometry(100, 100, 400, 300)
        self.setStyleSheet("background-color: #010101;")
        self.setWindowIcon(QIcon("images/icon.png"))

        # Create labels and line edits for the new task window
        name_label = QLabel("Name:")
        name_label.setStyleSheet("color: white;")
        self.name_line_edit = QLineEdit()
        self.name_line_edit.setPlaceholderText("Enter task name")
        self.name_line_edit.setStyleSheet("color: white;")

        desc_label = QLabel("Description:")
        desc_label.setStyleSheet("color: white;")
        self.desc_line_edit = QLineEdit()
        self.desc_line_edit.setPlaceholderText("Enter task description")
        self.desc_line_edit.setStyleSheet("color: white;")

        start_label = QLabel("Start Date:")
        start_label.setStyleSheet("color: white;")
        self.start_line_edit = QLineEdit()
        self.start_line_edit.setPlaceholderText("Enter task start date")
        self.start_line_edit.setStyleSheet("color: white;")

        # Create a button to save the new task information
        save_button = QPushButton("Save")
        save_button.setFixedSize(100, 50)
        save_button.setStyleSheet(
            "color: white; background-color: #171717; border-radius: 10px;")
        save_button.setFont(QFont("Times", 14))

        # Create a vertical layout for the new task window
        layout = QVBoxLayout()
        layout.addWidget(name_label)
        layout.addWidget(self.name_line_edit)
        layout.addWidget(desc_label)
        layout.addWidget(self.desc_line_edit)
        layout.addWidget(start_label)
        layout.addWidget(self.start_line_edit)
        layout.addWidget(save_button, alignment=Qt.AlignmentFlag.AlignCenter)

        self.setLayout(layout)

        # Connect the save button to the save_task function
        save_button.clicked.connect(self.save_task)

    def save_task(self):
        # Create new task object from the information in the line edits
        name = self.name_line_edit.text()
        description = self.desc_line_edit.text()
        start_date = self.start_line_edit.text()
        end_date = ""
        status = False
        new_task = Task.Task(name, description, start_date, end_date, status)
        # Store the new task in the global task list and save the list
        userdata.current_tasks.append(new_task)
        userdata.save()
        # Close the new task window
        self.close()

# Create a new window to display all tasks and their information


class DisplayTasksWindow(QWidget):
    def __init__(self):
        super().__init__()
        self.setWindowTitle("Display Tasks")
        self.setGeometry(100, 100, 400, 300)
        self.setStyleSheet("background-color: #010101;")
        self.setWindowIcon(QIcon("images/icon.png"))

        # Create a vertical layout for the display tasks window
        layout = QVBoxLayout()
        self.setLayout(layout)

        # Create a label for each task and add it to the layout

        for task in userdata.current_tasks:
            # Display name, description, start date, end date, and status
            task_label = QLabel(
                f"Name: {task.name}\nDescription: {task.description}\nStart Date: {task.start_date}\nEnd Date: {task.end_date}\nStatus: {task.status}")
            task_label.setStyleSheet(
                "color: white;border: 1px solid white; border-radius: 10px; padding: 10px;")
            layout.addWidget(task_label)

# Create a new window to say there are no tasks to display


class NoTasksWindow(QWidget):
    def __init__(self):
        super().__init__()
        self.setWindowTitle("No Tasks")
        self.setGeometry(100, 100, 400, 300)
        # Set the background color of the no tasks window to black
        self.setStyleSheet("background-color: #010101;")
        self.setWindowIcon(QIcon("images/icon.png"))

        # Create a vertical layout for the no tasks window
        layout = QVBoxLayout()
        self.setLayout(layout)
        # center the label
        layout.setAlignment(Qt.AlignmentFlag.AlignCenter)

        # Create a label for the no tasks window
        no_tasks_label = QLabel("There are no tasks to display")
        # Set the font size of the label to Times 20
        no_tasks_label.setFont(QFont("Times", 20))
        # Set the label text color to white
        no_tasks_label.setStyleSheet("color: white;")
        layout.addWidget(no_tasks_label)

# Create a new window to input goal information


class NewGoalWindow(QWidget):
    def __init__(self):
        super().__init__()
        self.setWindowTitle("Create New Goal")
        self.setGeometry(100, 100, 400, 300)
        self.setStyleSheet("background-color: #010101;")
        self.setWindowIcon(QIcon("images/icon.png"))

        # Create labels and line edits for the new goal window
        name_label = QLabel("Name:")
        name_label.setStyleSheet("color: white;")
        self.name_line_edit = QLineEdit()
        self.name_line_edit.setPlaceholderText("Enter goal name")
        self.name_line_edit.setStyleSheet("color: white;")

        desc_label = QLabel("Description:")
        desc_label.setStyleSheet("color: white;")
        self.desc_line_edit = QLineEdit()
        self.desc_line_edit.setPlaceholderText("Enter goal description")
        self.desc_line_edit.setStyleSheet("color: white;")

        start_label = QLabel("Start Date:")
        start_label.setStyleSheet("color: white;")
        self.start_line_edit = QLineEdit()
        self.start_line_edit.setPlaceholderText("Enter goal start date")
        self.start_line_edit.setStyleSheet("color: white;")

        end_label = QLabel("End Date:")
        end_label.setStyleSheet("color: white;")
        self.end_line_edit = QLineEdit()
        self.end_line_edit.setPlaceholderText("Enter goal end date")
        self.end_line_edit.setStyleSheet("color: white;")

        # Create a button to save the new goal information
        save_button = QPushButton("Save")
        save_button.setFixedSize(100, 50)
        save_button.setFont(QFont("Times", 14))
        save_button.setStyleSheet(
            "color: white; background-color: #171717; border-radius: 10px;")

        # Create a vertical layout for the new goal window
        layout = QVBoxLayout()
        layout.addWidget(name_label)
        layout.addWidget(self.name_line_edit)
        layout.addWidget(desc_label)
        layout.addWidget(self.desc_line_edit)
        layout.addWidget(start_label)
        layout.addWidget(self.start_line_edit)
        layout.addWidget(end_label)
        layout.addWidget(self.end_line_edit)
        layout.addWidget(save_button, alignment=Qt.AlignmentFlag.AlignCenter)

        self.setLayout(layout)

        # Connect the save button to the save_goal function
        save_button.clicked.connect(self.save_goal)

    def save_goal(self):
        # Create new goal object from the information in the line edits
        name = self.name_line_edit.text()
        description = self.desc_line_edit.text()
        start_date = self.start_line_edit.text()
        end_date = self.end_line_edit.text()
        status = False
        new_goal = Goal.Goal(name, description, start_date, end_date, status)
        # Store the new goal in the global goal list and save the list
        userdata.current_goals.append(new_goal)
        userdata.save()
        # Close the new goal window
        self.close()


if __name__ == "__main__":
    app = QApplication(sys.argv)
    window = MainWindow()
    window.setStyleSheet("background-color: #010101;")
    window.setWindowIcon(QIcon("images/icon.png"))
    window.show()
    sys.exit(app.exec())
