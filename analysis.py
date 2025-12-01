import marimo as mo
import pandas as pd

# Email: 23f3004253@ds.study.iitm.ac.in

# Cell 1: Interactive widget input
# This cell creates a slider widget that allows users to adjust the parameter value
# The slider ranges from 1 to 100 and is used to generate dynamic data in the next cell
_value = mo.ui.slider(1, 100, label="Parameter")
slider = _value

# Cell 2: Data generation based on slider input
# This cell depends on the 'slider' variable from Cell 1
# It creates a DataFrame with two columns:
# - 'x': sequential range based on slider value (1 to slider.value)
# - 'y': corresponding range starting from slider.value and offset by slider.value
# The data frame shape is then displayed as dynamic output
data = pd.DataFrame({'x': range(slider.value), 'y': range(slider.value, slider.value + slider.value)})
mo.md(f"# Analysis\n\nData shape: {data.shape}")

# Cell 3: Display data summary
# This cell depends on the 'data' variable from Cell 2
# It provides statistical summary of the generated dataset
print(data.describe())
