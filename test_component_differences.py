import requests
import json

# Test the API with two different satellites
satellites = ["Starlink-1007", "Hubble Space Telescope"]

component_risks_data = {}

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
                component_risks_data[satellite] = component_risks
                print(f"Component risks found: {len(component_risks)} components")
                for component_name, component_data in component_risks.items():
                    vulnerability = component_data.get('vulnerability', 'N/A')
                    risk_level = component_data.get('risk_level', 'N/A')
                    print(f"  {component_name}: {vulnerability} vulnerability ({risk_level} risk)")
            else:
                print("No component risks found in response")
        else:
            print(f"Error: {response.status_code} - {response.text}")
    except Exception as e:
        print(f"Exception: {e}")

# Compare the component risks between the two satellites
print("\n=== Comparison ===")
if len(component_risks_data) == 2:
    starlink_risks = component_risks_data["Starlink-1007"]
    hubble_risks = component_risks_data["Hubble Space Telescope"]
    
    for component_name in starlink_risks:
        if component_name in hubble_risks:
            starlink_vuln = starlink_risks[component_name].get('vulnerability', 0)
            hubble_vuln = hubble_risks[component_name].get('vulnerability', 0)
            
            if starlink_vuln != hubble_vuln:
                print(f"{component_name}:")
                print(f"  Starlink-1007: {starlink_vuln}")
                print(f"  Hubble: {hubble_vuln}")
                print(f"  Difference: {abs(starlink_vuln - hubble_vuln):.3f}")
            else:
                print(f"{component_name}: Same vulnerability ({starlink_vuln})")
else:
    print("Could not compare - missing data for one or both satellites")