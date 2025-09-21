import pandas as pd

def calculate_indices(df):
    """
    Calculate environmental comfort indices for each row in a DataFrame.

    The index is computed as a weighted sum of Temperature, Humidity, and CO₂ values:
        index = (Temperature * 0.4) + (Humidity * 0.3) + (CO₂ * 0.3)

    Parameters
    ----------
    df : pandas.DataFrame
        A DataFrame containing the columns:
        - 'Temperature' : float
        - 'Humidity' : float
        - 'CO_2' : int or float

    Returns
    -------
    list of float
        A list containing the computed environmental indices, one for each row.
    """
    indices = []
    for i in range(len(df)):
        # Extract values from each row
        temperature = df.iloc[i]['Temperature']
        humidity = df.iloc[i]['Humidity']
        co2 = df.iloc[i]['CO_2']

        # Compute weighted index
        index = (temperature * 0.4) + (humidity * 0.3) + (co2 * 0.3)

        # Store as float for consistency
        indices.append(float(index))

    return indices
