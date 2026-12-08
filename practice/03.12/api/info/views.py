import requests
from rest_framework.decorators import api_view
from rest_framework.response import Response

FACT_URL = 'https://uselessfacts.jsph.pl/api/v2/facts/random'
NBU_URL = 'https://bank.gov.ua/NBUStatService/v1/statdirectory/exchange?json'
BITCOIN_URL = 'https://api.coingecko.com/api/v3/simple/price?ids=bitcoin&vs_currencies=usd,eur,uah'


def get_json(url):
    response = requests.get(url, timeout=10)
    response.raise_for_status()
    return response.json()


def unavailable():
    return Response({'detail': 'Сторонній сервіс тимчасово недоступний.'}, status=502)


@api_view(['GET'])
def fact(request):
    """Випадковий цікавий факт (стороннє API)."""
    try:
        data = get_json(FACT_URL)
        return Response({'fact': data['text'], 'source': data.get('source_url')})
    except (requests.RequestException, ValueError, KeyError):
        return unavailable()


@api_view(['GET'])
def exchange(request):
    """Курси долара, євро (НБУ) та біткоїна (CoinGecko)."""
    try:
        rates = {item['cc']: item for item in get_json(NBU_URL)}
        bitcoin = get_json(BITCOIN_URL)['bitcoin']
        return Response({
            'date': rates['USD']['exchangedate'],
            'USD_UAH': rates['USD']['rate'],
            'EUR_UAH': rates['EUR']['rate'],
            'BTC': {'USD': bitcoin['usd'], 'EUR': bitcoin['eur'], 'UAH': bitcoin['uah']},
        })
    except (requests.RequestException, ValueError, KeyError):
        return unavailable()
