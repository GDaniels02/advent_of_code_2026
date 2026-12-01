import pandas as pd
input_df = pd.read_csv("day_1\\day_1_input.txt",header=None)
answer = 1
for index in input_df.value_counts().iloc[-3:].index:
    answer *= index[0]
print(answer)