import sys
import os
sys.path.append(os.path.dirname(os.path.abspath(__file__)) + '/CosmicWeatherEnterprise/Backend')

from Cosmicpls import SpaceWeatherInsuranceSystem

# Initialize the system
system = SpaceWeatherInsuranceSystem()
system.initialize_system()

# Test with both satellites
satellites = ["Starlink-1007", "Hubble Space Telescope"]
test_kp_values = [1.0, 3.0, 5.0, 7.0]  # Different space weather conditions

print("Component Risk Analysis Differences")
print("=" * 50)

for kp_value in test_kp_values:
    print(f"\nKp Index: {kp_value}")
    print("-" * 30)
    
    results = {}
    for satellite_name in satellites:
        satellite_info = system.satellite_db.get_satellite_by_name(satellite_name)
        if satellite_info:
            # Calculate component risks with the specific Kp value
            component_risks = system.risk_modeler.analyze_component_risks(kp_value, satellite_info)
            results[satellite_name] = component_risks
            
            print(f"\n{satellite_name}:")
            print(f"  Orbit: {satellite_info['orbit_type']}")
            print(f"  Shielding Factor: {satellite_info['shielding_factor']}")
            for component_name, risk_data in component_risks.items():
                print(f"    {component_name}: {risk_data['vulnerability']:.3f} ({risk_data['risk_level']})")
    
    # Show differences
    if len(results) == 2:
        print(f"\nDifferences (Starlink - Hubble):")
        starlink_risks = results["Starlink-1007"]
        hubble_risks = results["Hubble Space Telescope"]
        
        for component_name in starlink_risks:
            starlink_vuln = starlink_risks[component_name]['vulnerability']
            hubble_vuln = hubble_risks[component_name]['vulnerability']
            difference = starlink_vuln - hubble_vuln
            
            if abs(difference) > 0.001:  # Only show significant differences
                print(f"  {component_name}: {difference:+.3f}")
            else:
                print(f"  {component_name}: No significant difference")