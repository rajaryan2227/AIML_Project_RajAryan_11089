# Burglary-Alarm Bayesian Network (probability tables)
# Variables: Burglary (B), Earthquake (E), Alarm (A)
P_B = 0.001
P_E = 0.002
P_A_given = {  # P(Alarm = True | B, E)
    (True, True): 0.95,
    (True, False): 0.94,
    (False, True): 0.29,
    (False, False): 0.001,
}
 
def joint(b, e, a):
    pb = P_B if b else 1 - P_B
    pe = P_E if e else 1 - P_E
    pa = P_A_given[(b, e)] if a else 1 - P_A_given[(b, e)]
    return pb * pe * pa
 
# Joint probability of one full assignment
print("P(B=T, E=F, A=T) =", round(joint(True, False, True), 6))
 
# Posterior P(Burglary = True | Alarm = True), by summing over Earthquake
num = sum(joint(True, e, True) for e in (True, False))
den = sum(joint(b, e, True) for b in (True, False) for e in (True, False))
print("P(Alarm = True)            =", round(den, 6))
print("P(Burglary | Alarm = True) =", round(num / den, 4))
