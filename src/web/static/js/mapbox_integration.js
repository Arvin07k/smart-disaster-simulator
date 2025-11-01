// This file contains JavaScript code for integrating Mapbox functionalities into the web application.

document.addEventListener('DOMContentLoaded', function() {
    // Initialize Mapbox
    mapboxgl.accessToken = 'YOUR_MAPBOX_ACCESS_TOKEN';
    const map = new mapboxgl.Map({
        container: 'map', // ID of the container in the HTML
        style: 'mapbox://styles/mapbox/streets-v11', // Map style
        center: [-74.5, 40], // Starting position [lng, lat]
        zoom: 9 // Starting zoom level
    });

    // Add navigation control (the +/- zoom buttons)
    map.addControl(new mapboxgl.NavigationControl());

    // Function to add markers for resources
    function addMarker(lng, lat, description) {
        const marker = new mapboxgl.Marker()
            .setLngLat([lng, lat])
            .setPopup(new mapboxgl.Popup().setHTML(description)) // Add popups
            .addTo(map);
    }

    // Example: Add a marker for an ambulance
    addMarker(-74.5, 40, '<strong>Ambulance</strong><p>Available for dispatch</p>');

    // Function to update the map with new resource locations
    function updateMap(resources) {
        resources.forEach(resource => {
            addMarker(resource.lng, resource.lat, `<strong>${resource.type}</strong><p>${resource.status}</p>`);
        });
    }

    // Example: Simulate resource updates
    setTimeout(() => {
        const newResources = [
            { lng: -74.6, lat: 40.1, type: 'Food Supply', status: 'Available' },
            { lng: -74.4, lat: 39.9, type: 'Rescue Team', status: 'In Action' }
        ];
        updateMap(newResources);
    }, 5000);
});