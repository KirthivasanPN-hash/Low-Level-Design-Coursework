from enum import Enum

class TaskStatus(Enum):
    PENDING = 1
    INPROGRESS = 2
    COMPLETE = 3


class Task:
    def __init__(self, id, title, descrpt, due_date, priority, assigned_user):
        self.id = id
        self.title = title
        self.descrpt = descrpt
        self.status = TaskStatus.PENDING
        self.due_date = due_date
        self.priority = priority
        self.assigned_user = assigned_user

    # getters
    def get_id(self):
        return self.id

    def get_title(self):
        return self.title

    def get_description(self):
        return self.descrpt

    def get_status(self):
        return self.status

    def get_due_date(self):
        return self.due_date

    def get_priority(self):
        return self.priority

    def get_assigned_user(self):
        return self.assigned_user

    # setters:
    def set_id(self,id):
        self.id = id

    def set_title(self, title):
        self.title = title


    def set_description(self, descrpt):
        self.descrpt = descrpt

    def set_status(self, status):
        self.status = status

    def set_due_date(self, due_date):
        self.due_date = due_date
    def set_priority(self,priority):
        self.priority = priority

    def set_assigned_user(self,assigned_user):
        self.assigned_user = assigned_user


class User:
    def __init__(self, userid, email, name):
        self.userid = userid
        self.email = email
        self.name = name

    def get_name(self):
        return self.name

    def get_id(self):
        return self.userid

    def get_email(self):
        return self.email

    def set_name(self, name):
        self.name = name

    def set_id(self, userid):
        self.userid = userid

    def set_email(self, email):
        self.email = email


##

from collections import defaultdict
class TaskManager:
    _instance = None
    def __new__(cls):
        if cls._instance is None:
            cls._instance = super().__new__(cls)
            cls._instance.tasks = defaultdict()
            cls._instance.users = defaultdict()

        return cls._instance

    @classmethod
    def get_instance(cls):
        return cls()

    def create_task(self, task:Task):
        if task.get_id() not in self.tasks:
            self.tasks[task.get_id()] = []
        self.tasks[task.get_id()].append(task)
        self.assign_user(task.get_assigned_user(), task)

    def update_task(self, update:Task):
        existing = self.tasks[update.get_id()][0]
        if existing:
            existing.set_title(update.get_title())
            existing.set_description(update.get_description())
            existing.set_status(update.get_status())
            existing.set_priority(update.get_priority())
            existing.set_due_date(update.get_due_date())
            prev = existing.get_assigned_user()
            updated = update.get_assigned_user()
            if prev!= updated:
                self.remove_user(prev, existing)
                self.assign_user(update, existing)

    def delete_task(self, del_task: Task):
        self.tasks[del_task.get_id()].remove(del_task)
        self.users[del_task.get_assigned_user()].remove(del_task)

    def search_task(self, keyword):
        matching = []
        for task_list in self.tasks.values():
            for task in task_list:
                if keyword in task.get_title() or keyword in task.get_description():
                    matching.append(task)
        return matching

    def assign_user(self, user, task):
        if user not in self.users:
            self.users[user] = []
        self.users[user].append(task)

    def remove_user(self, user, task):
        if user in self.users and task in self.users[user]:
            self.users[user].remove(task)


from datetime import datetime
class TaskManagerDemo:
    @staticmethod
    def run():
        task_manager = TaskManager.get_instance()
        u1 = User("1", "karl2008@gmail.com", "Karl Spilberg")
        u2 = User("2", "Christopher2020@gmail.com", "Christopher Nolan")

        task1 = Task("1", "Task Management", "Simple Trello app", datetime.now(), 1, u1)
        task2 = Task("2", "Task Management using Singleton pattern", "LLD", datetime.now(), 2, u2)

        task_manager.create_task(task1)
        task_manager.create_task(task2)

        task2.set_description(task1.get_description())
        task_manager.update_task(task2)

        search_results = task_manager.search_task("Task")
        print("Search results:")
        for t in search_results:
            print(t.get_title())
            print(t.get_description())


if __name__ == '__main__':
    TaskManagerDemo.run()
