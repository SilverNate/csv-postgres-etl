def clean_customer_data(df):

    df = df.dropna()

    df = df.drop_duplicates()

    return df