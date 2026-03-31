import pandas as pd

def data_frame_maker(name, gender, email):
    df = pd.DataFrame({
        "Name": name,
        "Gender": gender,
        "Email": email
    })
    return df
