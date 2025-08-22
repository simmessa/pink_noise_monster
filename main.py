# Pink noise monster main
# Courtesy of https://ades-blog.tiempo.llc/understanding-pink-noise-generation-in-python/

import numpy as np
from scipy.io import wavfile

def generate_pink_noise(n_samples, sample_rate):
    # Generate white noise (just a random time series, white noise is a random signal with a flat power spectral density across all frequencies.)
    white_noise = np.random.randn(n_samples)
    
    # Compute FFT of white noise, this gives us the frequency domain representation of the signal.
    white_fft = np.fft.rfft(white_noise)
    
    # Compute frequency bins, these represent the different frequencies in our signal, via rfftfreq
    freqs = np.fft.rfftfreq(n_samples, d=1/sample_rate)
    
    # Compute scaling factors for each frequency bin to create pink noise, the scaling factors decrease 
    # with increasing frequency, following a 1/f relationship. We exclude the DC component (bin 0) from scaling.
    scale = np.zeros_like(freqs)
    scale[1:] = 1 / np.sqrt(freqs[1:])  # Exclude DC component
    
    # Apply scaling to FFT of white noise, resulting in the pink noise FFT.
    pink_fft = white_fft * scale
    
    # Inverse FFT to obtain pink noise (the time-domain pink noise signal).
    pink_noise = np.fft.irfft(pink_fft)
    
    # Normalize to 16-bit range for audio data. Remember that python3 int are 32 bits, but we want 16 bits here so we divide half_max_int 
    # for max of abs the signal and multiply the signal
    # normalize: 
    # xnormalized = (x - xminimum) / max_range - min_range ???
    pink_noise = pink_noise * (32767 / np.max(np.abs(pink_noise)))
    
    return pink_noise.astype(np.int16)

# Generate pink noise
sample_rate = 44100
duration = 10  # seconds

#number of samples = sps * time
n_samples = sample_rate * duration

pink = generate_pink_noise(n_samples, sample_rate)

# Save pink noise to WAV file
wavfile.write('pink_noise.wav', sample_rate, pink)
print("Pink noise generated and saved to 'pink_noise.wav'.")

import pyaudio  
import wave  
  
#define stream chunk   
chunk = 1024  
  
#open a wav format music  
f = wave.open(r"pink_noise.wav","rb")  
#instantiate PyAudio  
p = pyaudio.PyAudio()  
#open stream  
stream = p.open(format = p.get_format_from_width(f.getsampwidth()),  
                channels = f.getnchannels(),  
                rate = f.getframerate(),  
                output = True)  
#read data  
data = f.readframes(chunk)  
  
#play stream  
while data:  
    stream.write(data)  
    data = f.readframes(chunk)  
  
#stop stream  
stream.stop_stream()  
stream.close()  
  
#close PyAudio  
p.terminate()  