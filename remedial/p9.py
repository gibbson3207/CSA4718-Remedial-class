prevalence = 0.01
sensitivity = 0.95
specificity = 0.90

positive = sensitivity*prevalence + (1-specificity)*(1-prevalence)

posterior = sensitivity*prevalence/positive

print("P(disease | positive):", posterior)
