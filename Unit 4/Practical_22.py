# Weather prediction from observations (Naive Bayes style probabilistic model)
# Each record: (humidity, temperature, weather)
data = [
    ("High", "Hot", "Rain"), ("High", "Mild", "Rain"), ("High", "Cool", "Rain"),
    ("Normal", "Cool", "Sun"), ("Normal", "Mild", "Sun"), ("Low", "Hot", "Sun"),
    ("High", "Hot", "Sun"), ("Normal", "Hot", "Sun"), ("Low", "Cool", "Rain"),
    ("High", "Mild", "Sun"),
]
 
def count(f):
    return sum(1 for r in data if f(r))
 
def predict(humidity, temperature):
    scores = {}
    for weather in ("Rain", "Sun"):
        total = count(lambda r: r[2] == weather)
        p_w = total / len(data)                      # P(weather)
        p_h = count(lambda r: r[2] == weather and r[0] == humidity) / total
        p_t = count(lambda r: r[2] == weather and r[1] == temperature) / total
        scores[weather] = p_w * p_h * p_t             # unnormalised score
    s = sum(scores.values())
    return {w: round(v / s, 3) for w, v in scores.items()}
 
print("Observed: humidity = High, temperature = Hot")
probs = predict("High", "Hot")
for w, p in probs.items():
    print(f"P({w} | High humidity, Hot) = {p}")
print("Predicted weather:", max(probs, key=probs.get))
