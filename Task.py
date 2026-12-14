# Class to create a new task object with a name and a description and a status (True or False) and a start date and an end date (both dates should be datetime objects)

import datetime


class Task:
    def __init__(self, name: str, description: str, start_date, end_date, status: bool):
        self.name = name
        self.description = description
        self.start_date = start_date
        self.end_date = end_date
        self.status = status

    def __str__(self):
        return self.name

    def get_name(self):
        return self.name

    def get_description(self):
        return self.description

    def get_start_date(self):
        return self.start_date

    def get_end_date(self):
        return self.end_date

    def get_status(self):
        return self.status

    def set_name(self, name):
        self.name = name

    def set_description(self, description):
        self.description = description

    def set_start_date(self, start_date):
        self.start_date = start_date

    def set_end_date(self, end_date):
        self.end_date = end_date

    def set_status(self, status):
        self.status = status
