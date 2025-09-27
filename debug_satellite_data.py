import sys
import os
sys.path.append(os.path.dirname(os.path.abspath(__file__)) + '/CosmicWeatherEnterprise/Backend')

from Cosmicpls import SpaceWeatherInsuranceSystem

# Initialize the system
system = SpaceWeatherInsuranceSystem()
system.initialize_system()

# Test with both satellites
satellites = ["Starlink-1007", "Hubble Space Telescope"]

for satellite_name in satellites:
    print(f"\n=== {satellite_name} ===")
    try:
        satellite_info = system.satellite_db.get_satellite_by_name(satellite_name)
        if satellite_info:
            print(f"Orbit Type: {satellite_info['orbit_type']}")
            print(f"Shielding Factor: {satellite_info['shielding_factor']}")
            print(f"Mass: {satellite_info['mass_kg']} kg")
            print(f"Value: ${satellite_info['value_usd']:,}")
        else:
            print("Satellite not found")
    except Exception as e:
        print(f"Error: {e}")