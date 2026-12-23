def calcular_custo(gramas, preco_kg=100.0, horas=2.0, watts=150, kwh=0.90):
    custo_filamento = (gramas / 1000) * preco_kg
    custo_energia = (watts / 1000) * horas * kwh
    total = custo_filamento + custo_energia
    return {
        "filamento": round(custo_filamento, 2),
        "energia": round(custo_energia, 2),
        "total": round(total, 2),
    }


if __name__ == "__main__":
    print(calcular_custo(gramas=85, preco_kg=110, horas=3.5))
