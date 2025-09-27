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
            # Check the Kp forecast value
            if 'impact_assessment' in data and '24h' in data['impact_assessment']:
                forecast_kp = data['impact_assessment']['24h'].get('forecast_kp', 'N/A')
                print(f"Forecast Kp: {forecast_kp}")
                
                # Check component risks
                component_risks = data['impact_assessment']['24h'].get('component_risks', {})
                print(f"Component risks found: {len(component_risks)} components")
                for component_name, component_data in component_risks.items():
                    vulnerability = component_data.get('vulnerability', 'N/A')
                    risk_level = component_data.get('risk_level', 'N/A')
                    print(f"  {component_name}: {vulnerability} vulnerability ({risk_level} risk)")
            else:
                print("No impact assessment found in response")
        else:
            print(f"Error: {response.status_code} - {response.text}")
    except Exception as e:
        print(f"Exception: {e}")