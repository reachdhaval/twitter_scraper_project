def save_csv(df, filename):
    df.to_csv(filename, index=False)

def save_json(df, filename):
    df.to_json(filename, orient='records', lines=True)
