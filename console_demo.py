"""
Console demonstration for Task 1 (Observer pattern).

Run with:
    python console_demo.py
"""

from models import Machine, Employee, PRODUCING, IDLE, STARVED


def main():
    # Machines
    machine_a = Machine("Machine A")
    machine_b = Machine("Machine B")
    machine_c = Machine("Machine C")

    # Employees
    alice = Employee("Alice", "Technician")
    bob = Employee("Bob", "Production Manager")

    # Observers
    # Alice watches all machines, Bob only watches machines A and B
    for m in (machine_a, machine_b, machine_c):
        m.attach(alice)

    for m in (machine_a, machine_b):
        m.attach(bob)

    # Change machine states
    print("=== Changing states ===")
    machine_a.set_state(PRODUCING)
    machine_b.set_state(IDLE)
    machine_c.set_state(STARVED)
    machine_a.set_state(IDLE)


if __name__ == "__main__":
    main()
