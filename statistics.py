import pandas as pd
import matplotlib.pyplot as plt
df=pd.read_csv("statistics.csv")
print(df)
data={
    "Name":["John","Mary","Paul"],"Marks":[80,75,90]
}
df=pd.DataFrame(data)
print(df)
