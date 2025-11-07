import numpy as np

# Function 1: Read values from a file into an array
# This function reads numerical values from a text file and stores them in a NumPy array.
def read_values_from_file(filename):
  
  with open(filename, 'r' ) as file:
      values = [float(line.strip()) for line in file]

  return np.array(values)
values_file = r"C:\Users\Mo\Downloads\values.txt"  # full path to your file
values = read_values_from_file(values_file)
print(values)




# Function 2: Read Oscillatory Wave Data and Compute Statistics
# This function reads a file containing wave data with length and amplitude values into a NumPy array.
# It also computes the mean and maximum amplitude.
def read_oscillatory_wave_data(filename):

    data = np.loadtxt(filename, delimiter=',')  #assumin csv format with length, amplitude columns
    lengths = data[:,0]  # not used in calculations
    amplitudes = data[:,1] 
    mean_amplitude = np.mean(amplitudes)
    max_amplitude = np.max(amplitudes)
    return data, mean_amplitude, max_amplitude
wave_file = r"c:\Users\Mo\Downloads\test_oscillatory_wave.csv"
data, mean_amp, max_amp = read_oscillatory_wave_data(wave_file)
print("Mean amplitude:", mean_amp)
print("Max amplitude:", max_amp)




# Function 3: Read Standing Wave Data and Compute Wave Speed
# This function reads a file containing standing wave data with length and tension values into a NumPy array.
# It also computes the wave speed using v = sqrt(T/μ), where μ = mass per unit length (assumed to be 1 for simplicity).
def read_standing_wave_data(filename):
   

    data = np.loadtxt(filename, delimiter=',', dtype=float)  #assuming csv format
    tensions = data[:,1]
    mu=1  #assuming mass per unit length μ=1 for simplicity
    wave_speeds = np.sqrt(tensions / mu )  

    return wave_speeds 

standing_file = r"C:\Users\Mo\Downloads\test_standing_wave.csv"
speeds = read_standing_wave_data(standing_file)
print("Wave speeds:", speeds)