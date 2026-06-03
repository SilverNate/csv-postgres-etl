def load_to_postgres(df, engine):

    df.to_sql(
        name="customers",
        con=engine,
        if_exists="replace",
        index=False
    )