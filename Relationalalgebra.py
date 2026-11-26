# Build two related tables (relations)
child_relation = clean_df[["child_id", "age_months", "sex", "community", "stunted", "wasted", "underweight"]].copy()
context_relation = clean_df[["child_id", "food_security", "diet_diversity_score", "recent_illness", "nutrition_service_visit"]].copy()

# Selection (σ): select children aged 6-23 months
selected_children = child_relation[(child_relation["age_months"] >= 6) & (child_relation["age_months"] < 24)]

# Projection (π): select a subset of attributes
projected_children = child_relation[["child_id", "age_months", "community"]]

# Join (⋈): combine child and context relations using child_id
joined_relation = child_relation.merge(context_relation, on="child_id", how="inner")

# Union (∪): combine two compatible subsets (split by community)
relation_a = projected_children[projected_children["community"] == "Community A"]
relation_b = projected_children[projected_children["community"] == "Community B"]
union_relation = pd.concat([relation_a, relation_b]).drop_duplicates()

display(selected_children.head())
display(projected_children.head())
display(joined_relation.head())
display(union_relation.head())
