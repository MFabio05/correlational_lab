import os
import numpy as np
import pandas as pd
import yfinance as yf
import statsmodels.api as sm
import plotly.express as px
import plotly.io as pio
from flask import Flask, render_template, request, redirect
from cs50 import SQL
from statsmodels.stats.stattools import durbin_watson, jarque_bera
from statsmodels.stats.diagnostic import het_breuschpagan

app = Flask(__name__)

db = SQL("sqlite:///correlation.db")

def run_quant_model(target, independents, period="1y"):
    # Descargar datos de Yahoo Finance
    all_tickers = [target] + independents
    raw_data = yf.download(all_tickers, period=period)['Close']
    
    # Calcular retornos logarítmicos
    returns = np.log(raw_data).diff().dropna()

    # Preparar datos para regresión
    y = returns[target]
    X = returns[independents]
    X = sm.add_constant(X)    

    # Ajustar modelo OLS
    model = sm.OLS(y, X).fit()
    
    # Extraer coeficientes, p-valores y significancia
    coefficients_data = {}
    for var in model.params.index:
        coefficients_data[var] = {
            "coef": round(model.params[var], 4),
            "pvalue": round(model.pvalues[var], 4),
            "significativo": bool(model.pvalues[var] < 0.05)
        }

    # R-cuadrado del modelo
    r2 = round(model.rsquared, 4)

    # Cálculo de diagnósticos adicionales
    diagnostics = {
        "r2_adj": round(model.rsquared_adj, 4),
        "f_pvalue": round(model.f_pvalue, 4),
        "dw_stat": round(durbin_watson(model.resid), 2) 
    }
    
    # Prueba de heterocedasticidad
    _, bp_pvalue, _, _ = het_breuschpagan(model.resid, model.model.exog)
    diagnostics["bp_pvalue"] = round(bp_pvalue, 4)

    # Prueba de normalidad de residuos 
    _, jb_pvalue, _, _ = jarque_bera(model.resid)
    diagnostics["jb_pvalue"] = round(jb_pvalue, 4)

    # Matriz de correlación de retornos
    corr_matrix = returns.corr()
    fig = px.imshow(corr_matrix, text_auto=True, title=f"Matriz de Correlación de Retornos Logarítmicos", color_continuous_scale='RdBu_r', aspect="auto")
    graph_html = pio.to_html(fig, full_html=False)

    return coefficients_data, r2, diagnostics, graph_html


@app.route("/")
def index():
    return render_template("index.html")

@app.route("/analyze", methods=["POST"])
def analyze():
    target = request.form.get("target").upper()
    period = request.form.get("period")
    independents = request.form.getlist("independents")
    independents = [t.upper() for t in independents if t]

    if not target or not independents:
        return "Error: Datos insuficientes."

    try:
        coefficients_data, r2, diagnostics, graph_html = run_quant_model(target, independents, period)
        
        indeps_str = ", ".join(independents)
        db.execute("INSERT INTO history (target, indep_list, r_squared) VALUES (?, ?, ?)", target, indeps_str, r2)
        return render_template("result.html", target=target, coefficients=coefficients_data, r2=r2, diagnostics=diagnostics, graph=graph_html)

    except Exception as e:
        return f"Error en el análisis: {e}"

@app.route("/history")
def history():
    rows = db.execute("SELECT * FROM history ORDER BY date DESC")
    return render_template("history.html", rows=rows)

@app.route("/delete", methods=["POST"])
def delete():
    id = request.form.get("id")
    db.execute("DELETE FROM history WHERE id = ?", id)
    return redirect("/history")

@app.route("/view/<int:id>")
def view(id):
    analysis = db.execute("SELECT * FROM history WHERE id = ?", id)
    if not analysis:
        return "Análisis no encontrado", 404
    
    target = analysis[0]["target"]
    independents = analysis[0]["indep_list"].split(", ")

    try:
        coefficients_data, r2, diagnostics, graph_html = run_quant_model(target, independents)
        return render_template("result.html", target=target, coefficients=coefficients_data, r2=r2, diagnostics=diagnostics, graph=graph_html)

    except Exception as e:
        return f"Error al recrear el análisis: {e}"

if __name__ == "__main__":
    app.run(debug=True)