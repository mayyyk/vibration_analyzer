import pandas as pd
import numpy as np

def analyze_vibrations(file_path):
    column_names = ['Time', 'RPM', 'Axis_1', 'Axis_2', 'Axis_3']
    
    try:
        # Using 'python' engine for robust whitespace handling
        df = pd.read_csv(file_path, sep='\s+', names=column_names, engine='python')
    except Exception as e:
        return f"Error loading file: {e}"

    avg_rpm = df['RPM'].mean() # determine rotational speed

    rms_values = { # calculate RMS
        'Axis 1': df['Axis_1'].std(),
        'Axis 2': df['Axis_2'].std(),
        'Axis 3': df['Axis_3'].std()
    }

    max_axis = max(rms_values, key=rms_values.get) # finding maximum RMS with the axis 
    max_rms_val = rms_values[max_axis]

    print("-" * 30)
    print("VIBRATION ANALYSIS RESULTS")
    print("-" * 30)
    print(f"Average rotational speed: {avg_rpm:.2f} RPM")
    print("-" * 30)
    print("RMS values for individual axes:")
    for axis, val in rms_values.items():
        print(f"  {axis}: {val:.4f}")
    print("-" * 30)
    print(f"HIGHEST VIBRATIONS:")
    print(f"  Axis: {max_axis}")
    print(f"  Value: {max_rms_val:.4f}")
    print("-" * 30)

# Execute the function
if __name__ == "__main__":
    analyze_vibrations('vibrations.txt')