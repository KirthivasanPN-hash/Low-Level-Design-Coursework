# High level modules should not depend on low level modules

# ----- Bad code open for modification ----

class MySQLDatabase:
    def save(self, data: str):
        print(f"Saving '{data}' into MySQL database")

class ReportService:
    def __init__(self):
        self.db = MySQLDatabase()   # ❌ tightly coupled

    def generate_report(self, content: str):
        print(f"Generated report: {content}")
        self.db.save(content)       # depends on concrete MySQL



# ----- Bad code open for modification ----
from abc import ABC, abstractmethod

# Abstraction
class Database(ABC):
    @abstractmethod
    def save(self, data: str):
        pass

# Low-level implementations
class MySQLDatabase(Database):
    def save(self, data: str):
        print(f"Saving '{data}' into MySQL database")

class PostgreSQLDatabase(Database):
    def save(self, data: str):
        print(f"Saving '{data}' into PostgreSQL database")

# High-level module depends only on Database (abstraction)
class ReportService:
    def __init__(self, db: Database):   # inject dependency
        self.db = db

    def generate_report(self, content: str):
        print(f"Generated report: {content}")
        self.db.save(content)

### -- Good example ###

from abc import ABC, abstractmethod

# Abstraction
class Database(ABC):
    @abstractmethod
    def save(self, data: str):
        pass

# Low-level implementations
class MySQLDatabase(Database):
    def save(self, data: str):
        print(f"Saving '{data}' into MySQL database")

class PostgreSQLDatabase(Database):
    def save(self, data: str):
        print(f"Saving '{data}' into PostgreSQL database")

# High-level module depends only on Database (abstraction)
class ReportService:
    def __init__(self, db: Database):   # inject dependency
        self.db = db

    def generate_report(self, content: str):
        print(f"Generated report: {content}")
        self.db.save(content)
