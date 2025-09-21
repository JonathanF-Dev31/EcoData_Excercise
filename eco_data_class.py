import numpy as np
import pandas as pd
from multiprocessing import Pool
from indices import calculate_indices

class EcoDataExcercise:
    """
    A class to simulate environmental sensor data (Temperature, Humidity, CO2) 
    and compute environmental indices either sequentially or in parallel.

    Attributes
    ----------
    data_quantity : int
        Number of rows in the generated dataset.
    df : pandas.DataFrame
        DataFrame containing randomly generated environmental data.
    indices : list
        List of computed environmental indices.
    time_sequential : float
        Execution time for sequential computation (in seconds).
    time_parallel : float
        Execution time for parallel computation (in seconds).
    speedup : float
        Performance ratio (sequential time / parallel time).
    """

    def __init__(self, data_quantity):
        """
        Initializes the EcoDataExcercise with a dataset of given size.

        Parameters
        ----------
        data_quantity : int
            Number of rows to generate in the dataset.
        """
        self.data_quantity = data_quantity
        self.df = pd.DataFrame({
            'Temperature': np.random.uniform(-40, 85, data_quantity),  # Random temperature in °C
            'Humidity': np.random.uniform(0, 100, data_quantity),      # Random humidity in %
            'CO_2': np.random.randint(400, 5000, data_quantity),       # Random CO₂ concentration (ppm)
        })
        self.indices = []
        self.time_sequential = 0
        self.time_parallel = 0
        self.speedup = 0

    def calculate_indeces_sequentially(self):
        """
        Compute environmental indices sequentially for the entire dataset.
        
        Notes
        -----
        - Uses the external `calculate_indices` function.
        - Stores the result in the `indices` attribute.
        """
        self.indices = calculate_indices(self.df)        

    def calculate_indices_parallel(self, parts):
        """
        Compute environmental indices in parallel by splitting the dataset.

        Parameters
        ----------
        parts : int
            Number of parts (subsets) into which the DataFrame will be split 
            for parallel processing.

        Notes
        -----
        - The dataset is split into chunks.
        - Each chunk is processed in parallel using Python's multiprocessing Pool.
        - Results are flattened into a single list and stored in `indices`.
        """
        dfs = np.array_split(self.df, parts)  # Split dataset into chunks
        with Pool() as pool:
            results = pool.map(calculate_indices, dfs)  # Apply function in parallel
        self.indices = [i for sublist in results for i in sublist]  # Flatten results
