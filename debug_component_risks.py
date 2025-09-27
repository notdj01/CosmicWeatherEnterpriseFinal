import sys
import os
sys.path.append(os.path.dirname(os.path.abspath(__file__)) + '/CosmicWeatherEnterprise/Backend')

from Cosmicpls import SpaceWeatherInsuranceSystem

# Initialize the system
system = SpaceWeatherInsuranceSystem()
system.initialize_system()

# Test with both satellites
satellites = ["Starlink-1007", "Hubble Space Telescope"]
kp_forecast = 6.0  # Test with a moderate Kp value

print(f"Testing component risk analysis with Kp forecast = {kp_forecast}")

for satellite_name in satellites:
    print(f"\n=== {satellite_name} ===")
    try:
        satellite_info = system.satellite_db.get_satellite_by_name(satellite_name)
        if satellite_info:
            print(f"Orbit Type: {satellite_info['orbit_type']}")
            print(f"Shielding Factor: {satellite_info['shielding_factor']}")
            
            # Calculate component risks
            component_risks = system.risk_modeler.analyze_component_risks(kp_forecast, satellite_info)
            
            print("\nComponent Risks:")
            for component_name, risk_data in component_risks.items():
                print(f"  {component_name}:")
                print(f"    Vulnerability: {risk_data['vulnerability']}")
                print(f"    Risk Level: {risk_data['risk_level']}")
                print(f"    Threshold: {risk_data['threshold']}")
        else:
            print("Satellite not found")
    except Exception as e:
        print(f"Error: {e}")
        import traceback
        traceback.print_exc()