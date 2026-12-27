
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

# Calculate Signal-to-Noise Ratio (SNR)
snr = signal_variance / noise_variance

print("Signal-to-Noise Ratio:", snr)
# Calculate Signal Share
signal_share = signal_variance / (signal_variance + noise_variance)

print("Signal Share:", signal_share)
print("Signal Share Percentage:", signal_share * 100)

# Generate higher noise
high_noise = noise * 2

# Calculate new actual marks
actual_marks_high_noise = signal + high_noise

# Calculate higher noise variance
high_noise_variance = np.var(high_noise)

# Calculate new SNR
high_noise_snr = signal_variance / high_noise_variance

print("\nHigh Noise Variance:", high_noise_variance)
print("SNR with High Noise:", high_noise_snr)

# Compare both SNR values
print("\nOriginal SNR:", snr)
print("New SNR:", high_noise_snr)

# Final Decision
if snr > high_noise_snr:
    print("Decision: Higher noise reduces SNR.")
else:
    print("Decision: SNR has not decreased.")