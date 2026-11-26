outcomes = ["stunted", "wasted", "underweight"]
prevalence = clean_df[outcomes].mean().mul(100).round(1)
prevalence_df = prevalence.rename("Prevalence (%)").to_frame()
display(prevalence_df)

# Stratified summaries
age_bins = [0, 6, 12, 24, 36, 48, 60]
age_labels = ["0–5", "6–11", "12–23", "24–35", "36–47", "48–59"]
clean_df["age_group"] = pd.cut(clean_df["age_months"], bins=age_bins, right=False, labels=age_labels)

age_summary = clean_df.groupby("age_group", observed=False)[outcomes].mean().mul(100).round(1)
display(age_summary)
