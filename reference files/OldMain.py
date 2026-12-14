import tkinter
import tkinter.messagebox
import customtkinter
import goals
import reminders
import rewards
import calendar
import userdata
import tasks
import settings

# Modes: "System" (standard), "Dark", "Light"
customtkinter.set_appearance_mode("System")
# Themes: "blue" (standard), "green", "dark-blue"
customtkinter.set_default_color_theme("dark-blue")
userdata.init()

# Create the main window


class App(customtkinter.CTk):
    def __init__(self):
        super().__init__()

        # configure the main window
        self.title("ADHD Task Management App")
        self.geometry(f"{1100}x{580}")
        self.resizable(True, True)

        # configure grid layout (4x4)
        self.grid_columnconfigure(1, weight=1)
        self.grid_columnconfigure((2, 3), weight=0)
        self.grid_rowconfigure((0, 1, 2), weight=1)

        # Create sidebar frame and add it to the main window
        sidebar_frame = customtkinter.CTkFrame(self)
        sidebar_frame.grid(row=0, column=0, rowspan=4, sticky="nsew")

        # Place 4 buttons on the sidebar, "Create new task or goal", "View Calendar", "Track progress over time", and "Settings"
        create_new_task_or_goal_button = customtkinter.CTkButton(
            sidebar_frame, text="Create new task or goal", command=self.create_new_task_or_goal)
        create_new_task_or_goal_button.pack(fill="x", expand=True)

        view_calendar_button = customtkinter.CTkButton(
            sidebar_frame, text="View Calendar", command=self.view_in_calendar)
        view_calendar_button.pack(fill="x", expand=True)

        track_progress_over_time_button = customtkinter.CTkButton(
            sidebar_frame, text="Track progress over time", command=self.track_progress_over_time)
        track_progress_over_time_button.pack(fill="x", expand=True)

        settings_button = customtkinter.CTkButton(
            sidebar_frame, text="Settings", command=self.settings)
        settings_button.pack(fill="x", expand=True)

        # Set the four buttons on the side bar to be close to the center of the sidebar
        create_new_task_or_goal_button.place(
            relx=0.5, rely=0.2, anchor="center")
        view_calendar_button.place(relx=0.5, rely=0.4, anchor="center")
        track_progress_over_time_button.place(
            relx=0.5, rely=0.6, anchor="center")
        settings_button.place(relx=0.5, rely=0.8, anchor="center")

        # Create a frame to hold the current tasks and goals
        current_tasks_and_goals_frame = customtkinter.CTkFrame(self)
        current_tasks_and_goals_frame.grid(
            row=0, column=1, columnspan=2, sticky="nsew")

    # Initialize variables
    current_tasks = []
    current_goals = []
    current_reminders = []
    current_rewards = []
    completed_tasks = []
    completed_goals = []
    current_alarms = []
    current_points = 0
    # Load data from userdata.py
    current_tasks = userdata.current_tasks
    current_goals = userdata.current_goals
    current_reminders = userdata.current_reminders
    current_rewards = userdata.current_rewards
    completed_tasks = userdata.completed_tasks
    completed_goals = userdata.completed_goals
    current_alarms = userdata.current_alarms
    current_points = userdata.current_points

    # Function to open settings window
    def settings(self):
        settings.open_settings_window()

    # Function that creates new window to create new task or goal

    def create_new_task_or_goal(self):
        # Create new window to choose between creating a new task or goal
        create_new_task_or_goal_window = customtkinter.CTk()
        create_new_task_or_goal_window.title("Create new task or goal")
        create_new_task_or_goal_window.geometry("300x200")
        create_new_task_or_goal_window.resizable(False, False)

        # Create label to ask user to choose between creating a new task or goal
        create_new_task_or_goal_label = customtkinter.CTkLabel(
            create_new_task_or_goal_window, text="Would you like to create a new task or goal?")
        create_new_task_or_goal_label.pack()

        # Create button to create new task
        create_new_task_button = customtkinter.CTkButton(
            create_new_task_or_goal_window, text="Create new task", command=lambda: tasks.create_new_task_window(create_new_task_or_goal_window))
        create_new_task_button.pack()

        # Create button to create new goal
        create_new_goal_button = customtkinter.CTkButton(
            create_new_task_or_goal_window, text="Create new goal", command=lambda: goals.create_new_goal_window(create_new_task_or_goal_window))
        create_new_goal_button.pack()

        # Add a small amount of padding to the buttons
        create_new_task_button.place(relx=0.5, rely=0.4, anchor="center")
        create_new_goal_button.place(relx=0.5, rely=0.6, anchor="center")

        # open the window
        create_new_task_or_goal_window.mainloop()

    # Function that creates new window to view tasks and goals in calendar

    def view_in_calendar(self):
        pass

    # Functions to create new window and track progress over time
    def track_progress_over_time(self):
        pass


if __name__ == "__main__":
    app = App()
    app.mainloop()
