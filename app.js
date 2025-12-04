// app.js

// Colours for each state
const stateColors = {
    PRODUCING: "green",
    IDLE: "goldenrod", // yellow-ish
    STARVED: "red",
};

// Get references to the elements on the page
const statusElement = document.getElementById("status");
const tableBody = document.querySelector("#machines-table tbody");

// Open a WebSocket connection to the Python server
const socket = new WebSocket("ws://localhost:6789");

// When the connection is successfully opened
socket.onopen = () => {
    statusElement.textContent = "Connected to WebSocket server.";
};

// When the connection is closed
socket.onclose = () => {
    statusElement.textContent = "Disconnected from WebSocket server.";
};

// If there is an error with the WebSocket
socket.onerror = (error) => {
    console.error("WebSocket error:", error);
    statusElement.textContent = "WebSocket error - check the browser console.";
};

// When a message is received from the server
socket.onmessage = (event) => {
    // The server sends JSON like: {"machine": "Machine A", "state": "PRODUCING"}
    const data = JSON.parse(event.data);
    const machineName = data.machine;
    const state = data.state;

    // Find the row in the table for this machine
    let row = tableBody.querySelector(`tr[data-machine="${machineName}"]`);

    // If the row does not exist, create it.
    if (!row) {
        row = document.createElement("tr");
        row.setAttribute("data-machine", machineName);

        const nameCell = document.createElement("td");
        nameCell.textContent = machineName;

        const stateCell = document.createElement("td");
        stateCell.classList.add("state-cell");
        stateCell.textContent = "IDLE";

        row.appendChild(nameCell);
        row.appendChild(stateCell);
        tableBody.appendChild(row);
    }

    // Update the machine state text and color
    const stateCell = row.querySelector(".state-cell");
    stateCell.textContent = state;
    stateCell.style.color = stateColors[state] || "black";
};
