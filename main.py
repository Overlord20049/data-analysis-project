import pandas as pd
import matplotlib.pyplot as plt

data = pd.read_csv("data.csv")

print("\n--- First 5 Rows ---")
print(data.head())

print("\n--- Description ---")
print(data.describe())

# Graph 1
data["math score"].hist()
plt.title("Math Score Distribution")
plt.show()

# Graph 2
avg_scores = data.groupby("gender")[["math score", "reading score", "writing score"]].mean()
avg_scores.plot(kind="bar")
plt.title("Average Scores by Gender")
plt.show()

# Graph 3
plt.figure()   # 👈 ADD THIS LINE (VERY IMPORTANT)
plt.scatter(data["reading score"], data["writing score"])
plt.title("Reading vs Writing Score")
plt.xlabel("Reading Score")
plt.ylabel("Writing Score")
plt.show()
