# Exploratory—not causal—comparisons
food_group = clean_df.groupby("food_security")[outcomes].mean().mul(100).round(1)
illness_group = clean_df.groupby("recent_illness")[outcomes].mean().mul(100).round(1)
service_group = clean_df.groupby("nutrition_service_visit")[outcomes].mean().mul(100).round(1)

display(food_group)
display(illness_group)
display(service_group)

# Example of an engagement-like summary: proportion screened/visited by community
coverage = clean_df.groupby("community")["nutrition_service_visit"].apply(lambda x: (x=="Yes").mean()*100).round(1)
display(coverage.rename("Nutrition service visit (%)").to_frame())
