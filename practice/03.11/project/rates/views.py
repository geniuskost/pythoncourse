import httpx
from django.views.generic import TemplateView

NBU_URL = "https://bank.gov.ua/NBUStatService/v1/statdirectory/exchange"
CURRENCIES = ("USD", "EUR", "GBP", "PLN", "CHF")


class CurrencyAsyncTemplateView(TemplateView):
    """Контролер-клас з одним методом GET: курси валют НБУ."""

    template_name = "rates/rates.html"

    async def get(self, request, *args, **kwargs):
        context = {"rates": [], "error": None}

        try:
            async with httpx.AsyncClient(timeout=10) as client:
                response = await client.get(NBU_URL, params={"json": ""})
                response.raise_for_status()
            context["rates"] = [item for item in response.json() if item["cc"] in CURRENCIES]
        except (httpx.HTTPError, ValueError):
            context["error"] = "Не вдалося отримати курси, спробуйте пізніше."

        return self.render_to_response(context)
