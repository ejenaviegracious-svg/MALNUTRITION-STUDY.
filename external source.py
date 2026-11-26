import requests

indicator_code = "SH.STA.MALN.ZS"
country_code = "NGA"
api_url = f"https://api.worldbank.org/v2/country/{country_code}/indicator/{indicator_code}?format=json&per_page=100"

try:
    response = requests.get(api_url, timeout=20)
    response.raise_for_status()
    payload = response.json()
    wb_records = payload[1] if len(payload) > 1 and payload[1] else []
    wb_df = pd.DataFrame([
        {"year": item.get("date"), "value": item.get("value"), "country": item.get("country", {}).get("value"),
         "indicator": item.get("indicator", {}).get("value")}
        for item in wb_records if item.get("value") is not None
    ])
    wb_df["year"] = pd.to_numeric(wb_df["year"], errors="coerce")
    wb_df = wb_df.sort_values("year")
    display(wb_df.tail(15))
    if not wb_df.empty:
        wb_df.plot(x="year", y="value", kind="line", marker="o",
                   title="Nigeria: Underweight prevalence among children under five (World Bank series)",
                   ylabel="Percent (%)")
        plt.tight_layout()
        plt.show()
except Exception as error:
    print("External retrieval unsuccessful in this environment:", error)
    print("When run in an internet-enabled notebook, retry and record the retrieval date and API source.")
