"""
Módulo de Machine Learning: treina um modelo de previsão de receita mensal
e projeta os próximos meses.
"""
import numpy as np
import pandas as pd
from sklearn.ensemble import RandomForestRegressor
from sklearn.linear_model import LinearRegression
from sklearn.model_selection import train_test_split
from sklearn.metrics import mean_absolute_error, mean_squared_error, r2_score


def preparar_serie_mensal(df: pd.DataFrame) -> pd.DataFrame:
    """Agrega o dataset em receita mensal e cria variáveis de tempo."""
    mensal = df.groupby("AnoMes", as_index=False)["Valor_Total"].sum().sort_values("AnoMes")
    mensal = mensal.reset_index(drop=True)
    mensal["t"] = np.arange(len(mensal))  # índice sequencial de tempo
    mensal["Mes_do_Ano"] = pd.to_datetime(mensal["AnoMes"]).dt.month
    return mensal


def treinar_modelo(mensal: pd.DataFrame, modelo: str = "Random Forest"):
    """Treina o modelo escolhido e retorna o modelo + métricas."""
    X = mensal[["t", "Mes_do_Ano"]]
    y = mensal["Valor_Total"]

    if len(mensal) < 6:
        return None, {"aviso": "Dados insuficientes para um treino confiável (mínimo recomendado: 6 meses)."}

    test_size = 0.25 if len(mensal) >= 8 else 0.2
    X_train, X_test, y_train, y_test = train_test_split(X, y, test_size=test_size, shuffle=False)

    if modelo == "Regressão Linear":
        reg = LinearRegression()
    else:
        reg = RandomForestRegressor(n_estimators=300, random_state=42, max_depth=6)

    reg.fit(X_train, y_train)
    preds = reg.predict(X_test)

    metricas = {
        "MAE": mean_absolute_error(y_test, preds),
        "RMSE": mean_squared_error(y_test, preds) ** 0.5,
        "R2": r2_score(y_test, preds) if len(y_test) > 1 else float("nan"),
    }

    # Retreina com todos os dados para gerar a previsão final
    reg.fit(X, y)
    return reg, metricas


def prever_proximos_meses(reg, mensal: pd.DataFrame, n_meses: int = 3) -> pd.DataFrame:
    """Gera previsão para os próximos N meses a partir do modelo treinado."""
    ultimo_t = mensal["t"].max()
    ultima_data = pd.to_datetime(mensal["AnoMes"].iloc[-1])

    futuros = []
    for i in range(1, n_meses + 1):
        data_futura = ultima_data + pd.DateOffset(months=i)
        futuros.append({
            "AnoMes": data_futura.strftime("%Y-%m"),
            "t": ultimo_t + i,
            "Mes_do_Ano": data_futura.month,
        })

    df_futuro = pd.DataFrame(futuros)
    df_futuro["Valor_Total"] = reg.predict(df_futuro[["t", "Mes_do_Ano"]])
    df_futuro["Tipo"] = "Previsão"
    return df_futuro
