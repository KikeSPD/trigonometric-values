import math

# Get angle from user in degrees
angle_deg = float(input("Enter an angle in degrees: "))

# Convert degrees to radians
angle_rad = math.radians(angle_deg)

# Calculate trigonometric values
sin_val = math.sin(angle_rad)
cos_val = math.cos(angle_rad)
tan_val = math.tan(angle_rad)

# Display results
print(f"\nTrigonometric values for {angle_deg}°:")
print(f"sin({angle_deg}) = {sin_val:.4f}")
print(f"cos({angle_deg}) = {cos_val:.4f}")
print(f"tan({angle_deg}) = {tan_val:.4f}")
