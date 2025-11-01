// This file contains the main JavaScript logic for the web application, handling user interactions.

document.addEventListener('DOMContentLoaded', function() {
    const startSimulationButton = document.getElementById('start-simulation');
    const simulationResults = document.getElementById('simulation-results');

    startSimulationButton.addEventListener('click', function() {
        fetch('/api/start_simulation', {
            method: 'POST',
            headers: {
                'Content-Type': 'application/json'
            }
        })
        .then(response => response.json())
        .then(data => {
            simulationResults.innerHTML = JSON.stringify(data, null, 2);
        })
        .catch(error => {
            console.error('Error starting simulation:', error);
            simulationResults.innerHTML = 'Error starting simulation. Please try again.';
        });
    });
});