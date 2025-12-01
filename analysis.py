import marimo as mo
import pandas as pd

# Email: 23f3004253@ds.study.iitm.ac.in

_value = mo.ui.slider(1, 100, label="Parameter")
slider = _value

data = pd.DataFrame({'x': range(slider.value), 'y': range(slider.value, slider.value + slider.value)})
mo.md(f"# Analysis\n\nData shape: {data.shape}")

print(data.describe())
