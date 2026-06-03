import pandas as pd

from app.transform.customer_transformer import (
    clean_customer_data
)

def test_remove_duplicate():

    df = pd.DataFrame({
        "name": ["A", "A"]
    })

    result = clean_customer_data(df)

    assert len(result) == 1