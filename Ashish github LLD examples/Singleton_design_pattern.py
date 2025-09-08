'''
singleton pattern is a creation design guarantees a class with one instance
from pure_eval.utils import safe_name

# Responsible for instantiating itself making sure it creates not more than one instance

# Thread safe singleton similar to lazy singleton but difference is thread safe_name

'''



class LazySingleton:
    _instance = None

    def __new__(cls): #spl method that controls before object creation run before init
        if cls._instance is None:
            print("Creating a new instance")
            cls._instance = super(Singleton, cls).__new__(cls)
        return cls._instance



class EagerSingleton:
    _instance = None


    def __init__(self):
        if not EagerSingleton._instance:
            print("Creating a new instance")
            EagerSingleton._instance = self
        else:
            raise Exception("Use get_instance() to access the singleton")

        def get_instance(cls):
            return cls._instance

EagerSingleton()

singleton = EagerSingleton()
print(singleton)
