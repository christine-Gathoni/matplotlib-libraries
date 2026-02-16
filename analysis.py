import pandas as pd
import matplotlib.pyplot as plt
df=pd.read_csv("data analysis.csv")
print(df)
plt.bar(df["STUDENT NAME"], df["MARKS"])
plt.xlabel("STUDENT NAME")
plt.ylabel("MARKS")
plt.title("STUDENT NAME Bar Chart")
plt.show()
