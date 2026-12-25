
import numpy as np

# Generate study hours for 10 students
study_hours = np.arange(1, 11)

print("Study Hours:")
print(study_hours)

# Generate signal (expected marks)
signal = 40 + 5 * study_hours

print("Expected Marks:")
print(signal)

rng = np.random.default_rng(42)

noise = rng.normal(0, 5, size=10)

print("Noise:")
print(noise)

# Calculate actual marks
actual_marks = signal + noise

print("Actual Marks:")
print(actual_marks)

# Calculate variance
signal_variance = np.var(signal)
noise_variance = np.var(noise)

print("Signal Variance:", signal_variance)
print("Noise Variance:", noise_variance)
