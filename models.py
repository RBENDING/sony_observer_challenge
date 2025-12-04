# models.py

# Defining the three possible machine states
PRODUCING = "PRODUCING"
IDLE = "IDLE"
STARVED = "STARVED"


class Subject:

    def __init__(self):
        # Default state is IDLE
        self.state = IDLE
        self.observers = []

    def attach(self, observer):
        # Attaching an observer
        self.observers.append(observer)

    def set_state(self, new_state):
        # Change the state and notify all observers
        self.state = new_state
        self.notify_all_observers()

    def notify_all_observers(self):
        # Call update on every observer
        for observer in self.observers:
            observer.update(self.state, self.name)


class Machine(Subject):

    def __init__(self, name):
        # Use Subject setup, then store the machine name
        super().__init__()
        self.name = name


class Observer:

    def __init__(self, name):
        self.name = name

    def update(self, state, from_machine):
        # This will be overridden in child classes
        pass


class Employee(Observer):
    # Employee that observes machines

    def __init__(self, name, role):
        # Store the name in the parent class, then the role here
        super().__init__(name)
        self.role = role

    def update(self, state, from_machine):
        # Print a message when a machine state changes
        print(
            "Employee {} ({}) notified: Machine '{}' changed state to {}."
            .format(self.name, self.role, from_machine, state)
        )
