import yfinance as yf

def pegar_cotacao(par_moeda):
    """
    Busca a cotação atual de um par de moedas no Yahoo Finance
    Exemplo de par_moeda: 'USDBRL=X'
    """
    try:
        ticker = yf.Ticker(par_moeda)
        dados = ticker.history(period="1d")

        cotacao = dados["Close"].iloc[-1]
        return round(float(cotacao), 4)

    except Exception as erro:
        print(f"Erro ao buscar cotação de {par_moeda}: {erro}")
        return None
