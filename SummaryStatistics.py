# Review structure, missing values and summary statistics
print(df.shape)
display(df.info())
display(df.describe(include="all").T)
print("Missing values per column:")
display(df.isna().sum())

# Demonstration of basic cleaning: remove duplicate IDs and retain plausible ages
clean_df = df.drop_duplicates(subset="child_id").copy()
clean_df = clean_df[clean_df["age_months"].between(0, 59)]
print("Cleaned records:", len(clean_df))
