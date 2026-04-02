# Multi-Quant Correlation Lab
#### Video Demo: https://www.youtube.com/watch?v=aaxzYBlvMWk
#### Description:

This project is essentially the construction of a web application designed to create, execute, and evaluate both simple and multiple econometric models. At its core, the application allows users to define a dependent variable (the target asset or metric they want to explain) and select multiple explanatory independent variables that they believe influence the target. From there, the application fetches the required financial data, processes the complex statistical math behind the scenes, and displays a detailed, interactive report showing the results. This allows the user to act as a true quantitative analyst, interpreting how effective the model is and whether the variables truly have a statistically significant relationship.

The inspiration for this project originated directly from a final assignment I had to complete for my university. For that class, I had to build 10 different econometric models, extract the results, and explain them in a Google Docs document. Obviously, I was using traditional, pre-installed statistical software to do this, where you simply click a few buttons and the program spits out the results. While working on that repetitive assignment, the idea occurred to me: why not create my own application that builds econometric models automatically? 

This project bridges the gap between theory and software engineering. It is something I genuinely want to be good at because I want to become a Quant in the financial industry, and I believe this project is the crucial first step toward achieving that goal. I still have a long way to go, but the fact that I am already successfully connecting econometrics with programming is something that excites me a lot and gave me a massive amount of strength and motivation to solve this big problem.

### Project Architecture

The application is built using a modern tech stack consisting of Python, Flask, SQLite, HTML, CSS (Bootstrap), and JavaScript. 

* `app.py`: This is the core backend and the heart of the application. It handles all the Flask routing, manages the database connections, and contains the main mathematical engine (the `run_quant_model` function) that downloads financial data via the Yahoo Finance API, transforms it into log returns, and runs the rigorous statistical tests using the `statsmodels` library.
* `correlation.db`: A SQLite database configured to persistently store the user's research history. It keeps track of the dates, the target assets, the lists of independent variables, and the R-squared results of every model ever run.
* `templates/index.html`: The main frontend interface. This is where users input their time horizon and stock tickers. It uses custom JavaScript to dynamically add input fields, allowing the user to test an unlimited number of independent variables without breaking the page layout.
* `templates/result.html`: The interactive report dashboard. It displays a dynamic correlation heatmap generated with Plotly, the T-test coefficients, and the Gauss-Markov diagnostic results. It uses Jinja2 templating to format the data dynamically, applying conditional CSS classes (like green or red text) based on whether the p-values indicate statistical significance or not.
* `templates/history.html`: A table view connected to the SQLite database. It allows users to review past models they have run, click a button to view their full reports again without having to re-download the data, or delete old models from their records.

### Development Process

What cost me the most work to do, without a doubt, was programming the function that handled the entire econometric framework. I spent three full days trying to figure it out, mainly because I didn't want Artificial Intelligence to do everything for me. Obviously, I needed AI assistance because I had never used libraries like `statsmodels`, `pandas`, or `yfinance` at this level before, but I strictly used it only as a support tool to understand the syntax and the errors, not to write the core logic for me.

It was incredibly complicated to translate those mathematical operations into pure code. Normally, these operations are done in pre-built software (like EViews or Stata) where you just click a button and get the results. Replicating that exact behavior, understanding how to format matrices, adding the constant for the regression, and extracting the exact p-values from the model objects was much more difficult and challenging than I anticipated. The rest of the project (the HTML, the database, the Flask routes) was actually quite simple to build and wasn't complicated at all, but the math engine was a true test of my logic.

### Personal Pride

The part I feel the most proud of is the fact that I was able to combine my two great loves: finance and technological development/programming. Building a tool that I can actually use for my own financial analysis is incredibly rewarding.

Furthermore, something I focused on heavily during the development of this project was not repeating myself with the code. I strictly adhered to the DRY (Don't Repeat Yourself) principle. By isolating the heavy mathematical lifting and data fetching into a single, modular Python function, the Flask routes remained incredibly clean. Whether a user is generating a brand-new analysis from the index page or viewing a historical one from the database, the exact same engine is called. This architectural decision makes the application highly maintainable, efficient, and is something I am extremely proud of as a developer.

### Future Improvements

While the application is fully functional, I plan to continue improving it in the future as I learn more about quantitative finance. Potential features could include implementing the Variance Inflation Factor (VIF) to mathematically detect multicollinearity, adding the ability to export the HTML reports to PDF format, or incorporating more advanced machine learning models beyond standard Ordinary Least Squares (OLS) regressions.

### How to Run

1.  Clone the repository and navigate to the project folder in your terminal.
2.  Install the required dependencies by running:
    ```bash
    pip install Flask pandas numpy yfinance statsmodels plotly cs50
    ```
3.  Start the Flask local development server:
    ```bash
    flask run
    ```
4.  Open the provided localhost URL in your web browser to start building and evaluating your own econometric models.