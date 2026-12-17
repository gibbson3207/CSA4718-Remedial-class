pA, pB = 0.6, 0.4

dA, dB = 0.02, 0.05

p_def = pA*dA + pB*dB

print("P(Machine A | defective):", pA*dA/p_def)
print("P(Machine B | defective):", pB*dB/p_def)
