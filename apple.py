#panda Example
import pandas as pd
data={
    "Name":["A","B","C"],
    "marks":[80,78,90]
}
df=pd.DataFrame(data)
print(df)
print("\nDescription:\n",df.describe())
