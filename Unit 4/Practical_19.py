# Bayes' Theorem for a diagnostic test
prior = 0.01          # P(Disease): 1% of people have the disease
sensitivity = 0.90    # P(Positive | Disease)
false_pos = 0.05      # P(Positive | No Disease)
 
# Total probability of a positive test
p_positive = sensitivity * prior + false_pos * (1 - prior)
 
# Bayes' Theorem: P(Disease | Positive)
posterior = (sensitivity * prior) / p_positive
 
print("P(Disease)                 =", prior)
print("P(Positive | Disease)      =", sensitivity)
print("P(Positive | No Disease)   =", false_pos)
print("P(Positive)                =", round(p_positive, 4))
print("P(Disease | Positive)      =", round(posterior, 4))
print("Chance of disease after a positive test:", round(posterior * 100, 1), "%")
