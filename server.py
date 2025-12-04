# server.py

import asyncio
import json
import random
import websockets

from models import Machine, Observer, PRODUCING, IDLE, STARVED

connected_clients = set()


async def register_client(websocket):
    # Add a new WebSocket client
    connected_clients.add(websocket)


async def unregister_client(websocket):
    # Remove a WebSocket client
    connected_clients.discard(websocket)


async def websocket_handler(websocket):
    await register_client(websocket)
    try:
        async for _ in websocket:
            pass
    finally:
        await unregister_client(websocket)


async def broadcast_state(machine_name, state):
    # Send the machine state to all connected WebSocket clients
    if not connected_clients:
        return

    message = json.dumps({
        "machine": machine_name,
        "state": state,
    })

    # Send the same message to every client
    await asyncio.gather(
        *(client.send(message) for client in connected_clients)
    )


class Dashboard(Observer):
    # Dashboard that watches machine states and sends them over WebSocket

    def __init__(self, name):
        super().__init__(name)

    def update(self, state, from_machine):
        # Called when a machine changes state
        print("Dashboard sending update: {} -> {}".format(from_machine, state))

        # Schedule the async broadcast on the event loop
        loop = asyncio.get_running_loop()
        loop.create_task(broadcast_state(from_machine, state))


async def simulate_machines(machines):
    # Change each machine's state every few seconds
    states = [PRODUCING, IDLE, STARVED]

    while True:
        for machine in machines:
            new_state = random.choice(states)
            machine.set_state(new_state)
            await asyncio.sleep(3)


async def main():
    # Create three machines
    machine_a = Machine("Machine A")
    machine_b = Machine("Machine B")
    machine_c = Machine("Machine C")
    machines = [machine_a, machine_b, machine_c]

    # Create one dashboard and attach it to all machines
    dashboard = Dashboard("Main dashboard")
    for m in machines:
        m.attach(dashboard)

    # Start the WebSocket server
    print("Starting WebSocket server on ws://localhost:6789 ...")
    async with websockets.serve(websocket_handler, "localhost", 6789):
        print("WebSocket server started. Starting machine simulation ...")
        # Run the simulation while the server is running
        await simulate_machines(machines)


if __name__ == "__main__":
    # Run the async main() function
    asyncio.run(main())
