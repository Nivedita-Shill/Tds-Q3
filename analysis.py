import marimo

__generated_with = "0.1.0"
app = marimo.App()

@app.cell
def _():
    import marimo as mo
    import numpy as np
    import matplotlib.pyplot as plt
    
    # User Email: 24f1001642@ds.study.iitm.ac.in
    return mo, np, plt


@app.cell
def _(mo):
    # --- INTERACTIVE WIDGET ---
    # This cell defines the slider. It is the source of truth for the 'slope' variable.
    # Changing this slider will automatically re-run any cell that uses the 'slope' variable.
    
    slope_slider = mo.ui.slider(start=0.1, stop=5.0, step=0.1, value=2.0, label="Regression Slope (m)")
    
    mo.md(f"### 1. Control Parameters\n Adjust the slope to see how the data changes: {slope_slider}")
    return slope_slider,


@app.cell
def _(np, slope_slider):
    # --- DATA GENERATION (Dependent Cell) ---
    # This cell depends on 'slope_slider'. 
    # Whenever the slider moves, this code re-runs to generate new Y values.
    
    slope = slope_slider.value
    
    # Generate synthetic research data
    x = np.linspace(0, 10, 100)
    noise = np.random.normal(0, 1, 100)
    y = (slope * x) + noise  # y = mx + c (where c is noise here)
    
    return noise, slope, x, y


@app.cell
def _(mo, slope, x, y):
    # --- DYNAMIC OUTPUT & VISUALIZATION (Dependent Cell) ---
    # This cell depends on 'x', 'y', and 'slope'.
    # It updates the plot and the markdown text instantly.
    
    plt.figure(figsize=(8, 4))
    plt.scatter(x, y, alpha=0.6, label='Observed Data')
    plt.plot(x, slope * x, color='red', linestyle='--', label=f'True Slope: {slope}')
    plt.title(f"Relationship Analysis (Slope = {slope})")
    plt.xlabel("Variable X")
    plt.ylabel("Variable Y")
    plt.legend()
    plt.grid(True, alpha=0.3)
    
    # Capture the plot
    plot = plt.gca()
    
    # Dynamic Markdown analysis
    analysis_text = f"""
    ### 2. Dynamic Analysis
    
    Current parameters indicate a **positive linear relationship**. 
    
    * **Slope Coefficient:** {slope}
    * **Max Y Value:** {max(y):.2f}
    * **Data Points:** {len(x)}
    """
    
    # Display the markdown and the plot together
    mo.vstack([
        mo.md(analysis_text),
        plot
    ])
    return analysis_text, plot


if __name__ == "__main__":
    app.run()
