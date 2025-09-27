import requests
import json

# Test the API with two different satellites
satellites = ["Starlink-1007", "Hubble Space Telescope"]

for satellite in satellites:
    print(f"\n=== Testing {satellite} ===")
    try:
        response = requests.post(
            "http://localhost:5000/api/risk-assessment",
            json={"satellite_name": satellite}
        )
        
        if response.status_code == 200:
            data = response.json()
            # Check if component risks are in the response
            if 'impact_assessment' in data and '24h' in data['impact_assessment']:
                component_risks = data['impact_assessment']['24h'].get('component_risks', {})
                print(f"Component risks found: {len(component_risks)} components")
                for component_name, component_data in component_risks.items():
                    print(f"  {component_name}: {component_data.get('vulnerability', 'N/A')} vulnerability")
            else:
                print("No component risks found in response")
        else:
            print(f"Error: {response.status_code} - {response.text}")
    except Exception as e:
        print(f"Exception: {e}")