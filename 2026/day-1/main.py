import polars as pl

input = pl.read_csv("input.csv", has_header=False)

counts = input.to_series().value_counts().sort("count", descending=True)

print(counts)

count_list = pl.Series(counts.select("column_0")).to_list()
top_3 = count_list[:3]
print(top_3)

answer = top_3[0] * top_3[1] * top_3[2]

print(answer)

bottom_3 = count_list[-3:]
answer_2 = bottom_3[0] * bottom_3[1] * bottom_3[2]
