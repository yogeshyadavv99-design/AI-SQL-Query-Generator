import pandas as pd
import matplotlib.pyplot as plt


def create_chart(dataframe, chart_type, x_column, y_column):

    if dataframe is None or dataframe.empty:
        return None, "No data available."

    if x_column not in dataframe.columns:
        return None, "Invalid category column."

    if y_column not in dataframe.columns:
        return None, "Invalid numerical column."

    if not pd.api.types.is_numeric_dtype(dataframe[y_column]):
        return None, "The selected Y-axis column must be numerical."

    chart_data = dataframe[[x_column, y_column]].dropna()

    if chart_data.empty:
        return None, "No valid data available for this chart."

    fig, ax = plt.subplots(figsize=(9, 5))

    labels = chart_data[x_column].astype(str)
    values = chart_data[y_column]

    if chart_type == "Bar Chart":

        ax.bar(labels, values)

        ax.set_xlabel(x_column)
        ax.set_ylabel(y_column)
        ax.set_title(f"{y_column} by {x_column}")

    elif chart_type == "Line Chart":

        ax.plot(labels, values, marker="o")

        ax.set_xlabel(x_column)
        ax.set_ylabel(y_column)
        ax.set_title(f"{y_column} by {x_column}")

    elif chart_type == "Pie Chart":

        if (values < 0).any() or values.sum() <= 0:
            plt.close(fig)
            return None, "Pie charts require non-negative values with a positive total."

        ax.pie(
            values,
            labels=labels,
            autopct="%1.1f%%",
            startangle=90
        )

        ax.set_title(f"{y_column} Distribution")

    else:

        plt.close(fig)
        return None, "Unsupported chart type."

    if chart_type != "Pie Chart":
        ax.tick_params(axis="x", rotation=30)

    fig.tight_layout()

    return fig, "Chart generated successfully."