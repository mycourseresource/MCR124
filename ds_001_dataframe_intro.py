# Start by importing the pandas library into our script as the alias pd
import pandas as pd

"""
pandas is an open source, BSD-licensed (Berkeley Software Distribution - from
the University of California, Berkeley) library providing high-performance,
easy-to-use data structures and data analysis tools for the Python programming
language.
pandas is build with the NumPy and Matplotlib, two other very popular
data science libraries available for Python.
"""


# Let's start with a Python list of Python dictionaries of fruit and veg.
food = [
    {"no": 1, "type": "Fruit", "name": "Apple", "colour": "Red", "price": .6},
    {"no": 2, "type": "Veg", "name": "Carrot", "colour": "Orange", "price": .2},
    {"no": 3, "type": "Fruit", "name": "Grape", "colour": "Green", "price": 0.02},
    {"no": 4, "type": "Fruit", "name": "Orange", "colour": "Orange", "price": 2}
    ]

"""
Python lists are created with the [] brackets. List items are separated with
a comma.
Python dictionaries are created with the {} brackets. Dictionary items store
data values in key:value pairs, separated with a comma.
"""


# Output the data value assigned to the food variable to the console.
print(food)


# Make use of pandas and create a DataFrame based on the food variable value.
df = pd.DataFrame(food)


# Output the df DataFrame object to the console.
print(df)

"""
Observe the Python dictionary keys as column headers, and a numeric row index
starting at 0. What do you notice about the values in the price column?
"""


# Output information about the DataFrame to the console: pandas info() method
df.info()

"""
The pandas info() method will print several lines to the console:
1. <class 'pandas.core.frame.DataFrame'>
   => This tells you the datatype of df: It’s a pandas DataFrame object
2. RangeIndex: 4 entries, 0 to 3
   => Your DataFrame has 4 rows. The index is the default RangeIndex.
      Row labels go from 0 → 3
3. Data columns (total 5 columns)
   => You have 5 columns in total.
4. Column Breakdown:
   => For each column, pandas shows:
      #: Column position (index)
      Column: Column name
      Non-Null Count: How many values are NOT missing
      Dtype: Data type of that column
5. dtypes: float64(1), int64(1), object(3)
   => Summary count of column types:
      One float column
      One integer column
      Three object (usually string) columns
6. memory usage: 288.0+ bytes
   => Approximate RAM used by this DataFrame.
"""


# Output the numbers of rows and columns to the console: pandas shape property
print(df.shape)

"""
The pandas shape property (attribute) is a tuple:
  => (number_of_rows, number_of_columns)
     A tuple is similar to a list. However items can be read but not changed.
"""


# Output basic statistics to the console: pandas describe() method
print(df.describe())

"""
The pandas describe()method ummarizes basic statistics of numeric columns in a
DataFrame. It provides a quick view of the data distribution.
    count: Number of non-missing values (4 for both)
    mean: Average value (sum / count)
    std: Standard deviation (spread of values)
    min: Minimum value
    25%: 1st quartile (25th percentile)
    50%: Median (50th percentile)
    75%: 3rd quartile (75th percentile)
    max: Maximum value
Why don't you also try: print(df.describe(include='all'))? Your observations?
"""

