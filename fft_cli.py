#!/usr/bin/env python3
"""Fast Fourier Transform."""
import sys, cmath, math
def fft(x):
    n=len(x)
    if n<=1: return x
    even,odd=fft(x[::2]),fft(x[1::2])
    T=[cmath.exp(-2j*cmath.pi*k/n)*odd[k] for k in range(n//2)]
    return [even[k]+T[k] for k in range(n//2)]+[even[k]-T[k] for k in range(n//2)]
# Generate test signal
n=64; freq1,freq2=3,7
signal=[math.sin(2*math.pi*freq1*t/n)+0.5*math.sin(2*math.pi*freq2*t/n) for t in range(n)]
spectrum=fft(signal)
mags=[abs(s)/n*2 for s in spectrum[:n//2]]
print("FFT Spectrum (top frequencies):")
top=sorted(enumerate(mags),key=lambda x:-x[1])[:5]
for i,m in top:
    if m>0.01: print(f"  freq={i}: magnitude={m:.4f}")
print(f"\nExpected peaks at freq={freq1} and freq={freq2}")
