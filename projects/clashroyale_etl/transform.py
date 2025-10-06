def transform_data(df):
    df.columns = [c.strip().lower().replace(" ","_") for c in df.columns]
    df = df.drop_duplicates()

    df["wr_efficiency"] = df["win_rate"] / df["elixircost"]
    df["usage_old"] = df["usage"] - df["usage_change"]
    print(f"Data cleaned and new shape implemented: {df.shape}")
    return df
    