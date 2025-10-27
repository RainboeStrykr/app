import multiprocessing
import random

def generate_temperatures(region):
    temps = [random.uniform(20.0, 40.0) for _ in range(5)]
    print(f"Region {region} temperatures: {temps}")
    return temps

if __name__ == "__main__":
    with multiprocessing.Pool(4) as pool:
        results = pool.map(generate_temperatures, range(1, 5))
    
    # Combine all readings
    all_temps = [temp for region in results for temp in region]
    avg_temp = sum(all_temps) / len(all_temps)

    print("\nAll Temperatures:", all_temps)
    print("Average Temperature:", avg_temp)
