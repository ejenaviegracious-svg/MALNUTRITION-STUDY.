import matplotlib.pyplot as plt

prevalence.plot(kind="bar", title="Illustrative prevalence of nutrition outcomes", ylabel="Percent (%)")
plt.xticks(rotation=0)
plt.tight_layout()
plt.show()

community_summary = clean_df.groupby("community")[outcomes].mean().mul(100)
community_summary.plot(kind="bar", title="Illustrative nutrition outcomes by community", ylabel="Percent (%)")
plt.xticks(rotation=0)
plt.tight_layout()
plt.show()

clean_df.groupby("food_security")["stunted"].mean().mul(100).sort_index().plot(kind="bar",
    title="Illustrative stunting prevalence by household food-security category", ylabel="Percent (%)")
plt.xticks(rotation=0)
plt.tight_layout()
plt.show()
