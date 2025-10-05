# test_a3.py
from a3 import A3

# Define weights (you can adjust if needed)
weights = [0.10017878563292884, 0.11798258772047542, 0.31646923706945435, 0.4653693895771414]

# Create an instance of A3 and read dataset
obj = A3()
obj.read_dataset()

# Run all methods and print results
print("=== Testing a3.py ===\n")

energy_stats = obj.generate_energy_statistics(weights)
print(f"Energy Stats: {energy_stats}")

energy_sens = obj.calculate_energy_sensitivites(weights)
print(f"Energy Sensitivities: {energy_sens}")

power_stats = obj.generate_power_statistics(weights)
print(f"Power Stats: {power_stats}")

power_sens = obj.calculate_power_sensitivites(weights)
print(f"Power Sensitivities: {power_sens}")

print("\n✅ Test complete.")
