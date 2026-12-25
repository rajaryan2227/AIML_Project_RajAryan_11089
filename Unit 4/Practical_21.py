# Uncertain reasoning with confidence factors (CF), as in MYCIN-style rules
# Each rule has a confidence factor between 0 and 1.
 
def combine(cf1, cf2):
    # Combine two confidence factors that support the same conclusion
    if cf1 >= 0 and cf2 >= 0:
        return cf1 + cf2 * (1 - cf1)
    return cf1 + cf2
 
# Rule 1: IF fever THEN flu       (CF 0.6)
# Rule 2: IF cough THEN flu       (CF 0.5)
# Rule 3: IF sore throat THEN flu (CF 0.4)
 
rules = {"fever": 0.6, "cough": 0.5, "sore throat": 0.4}
 
observed = ["fever", "cough"]          # symptoms the user confirms
print("Observed symptoms:", observed)
 
cf_flu = 0.0
for symptom in observed:
    cf_rule = rules[symptom]
    print(f"Rule: IF {symptom} THEN flu  (CF = {cf_rule})")
    cf_flu = combine(cf_flu, cf_rule)
    print("   Combined CF for flu so far:", round(cf_flu, 2))
 
print("\nFinal confidence that the patient has flu:", round(cf_flu, 2))
if cf_flu >= 0.7:
    print("Conclusion: flu is likely")
elif cf_flu >= 0.4:
    print("Conclusion: flu is possible")
else:
    print("Conclusion: flu is unlikely")

