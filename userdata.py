import dill

current_tasks = []
current_goals = []
completed_tasks = []
completed_goals = []
current_reminders = []
current_rewards = []
current_alarms = []
current_points = 0


def init():
    global current_tasks
    global current_goals
    global completed_tasks
    global completed_goals
    global current_reminders
    global current_rewards
    global current_alarms
    global current_points
    # Try to load data from Data\User Data\ folder
    try:
        load()
    except:
        print("No data found, creating new data")
        save()

# Save data in Data\User Data\ folder


def save():
    global current_tasks
    global current_goals
    global completed_tasks
    global completed_goals
    global current_reminders
    global current_rewards
    global current_points
    global current_alarms
    with open("Data/User Data/current_tasks.pkl", "wb") as f:
        dill.dump(current_tasks, f)
    with open("Data/User Data/current_goals.pkl", "wb") as f:
        dill.dump(current_goals, f)
    with open("Data/User Data/completed_tasks.pkl", "wb") as f:
        dill.dump(completed_tasks, f)
    with open("Data/User Data/completed_goals.pkl", "wb") as f:
        dill.dump(completed_goals, f)
    with open("Data/User Data/current_reminders.pkl", "wb") as f:
        dill.dump(current_reminders, f)
    with open("Data/User Data/current_rewards.pkl", "wb") as f:
        dill.dump(current_rewards, f)
    with open("Data/User Data/current_points.pkl", "wb") as f:
        dill.dump(current_points, f)
    with open("Data/User Data/current_alarms.pkl", "wb") as f:
        dill.dump(current_alarms, f)

# Load data from Data\User Data\ folder


def load():
    global current_tasks
    global current_goals
    global completed_tasks
    global completed_goals
    global current_reminders
    global current_rewards
    global current_points
    global current_alarms
    with open("Data/User Data/current_tasks.pkl", "rb") as f:
        current_tasks = dill.load(f)
    with open("Data/User Data/current_goals.pkl", "rb") as f:
        current_goals = dill.load(f)
    with open("Data/User Data/completed_tasks.pkl", "rb") as f:
        completed_tasks = dill.load(f)
    with open("Data/User Data/completed_goals.pkl", "rb") as f:
        completed_goals = dill.load(f)
    with open("Data/User Data/current_reminders.pkl", "rb") as f:
        current_reminders = dill.load(f)
    with open("Data/User Data/current_rewards.pkl", "rb") as f:
        current_rewards = dill.load(f)
    with open("Data/User Data/current_points.pkl", "rb") as f:
        current_points = dill.load(f)
    with open("Data/User Data/current_alarms.pkl", "rb") as f:
        current_alarms = dill.load(f)

# reset data


def reset():
    global current_tasks
    global current_goals
    global completed_tasks
    global completed_goals
    global current_reminders
    global current_rewards
    global current_points
    global current_alarms
    current_tasks = []
    current_goals = []
    completed_tasks = []
    completed_goals = []
    current_reminders = []
    current_rewards = []
    current_points = 0
    current_alarms = []
    save()
