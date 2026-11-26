# Basic Python operations
study_name = "Malnutrition Study"
sample_size = 120
study_year = 2026

print(study_name)
print("Illustrative sample size:", sample_size)
print("Study year:", study_year)

# Numeric operations
prevalence_example = 36
population_example = 100
estimated_cases = population_example * prevalence_example / 100
print(f"Illustrative cases: {estimated_cases:.0f}")

# Lists, dictionaries, loops and conditional logic
indicators = ["stunting", "wasting", "underweight"]
thresholds = {"stunting": -2, "wasting": -2, "underweight": -2}

for indicator in indicators:
    print(indicator.title(), "z-score threshold:", thresholds[indicator])

def prevalence_percent(cases, denominator):
    return 100 * cases / denominator if denominator else None

print("Prevalence example:", prevalence_percent(36, 100), "%")
