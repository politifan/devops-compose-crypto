import json
import logging
import os
import tomllib
from datetime import datetime, timezone
from urllib.parse import urlencode
from urllib.request import urlopen

from flask import Flask, render_template_string

with open(os.environ["MARKET_CONFIG"], "rb") as file:
    config = tomllib.load(file)

source = config["source"]
pairs = config["pairs"]
timeout = config["timeout_seconds"]
title = config["title"]
if source not in ("live", "demo") or not pairs or not 1 <= timeout <= 15:
    raise ValueError("Check source, pairs and timeout_seconds in config.toml")

app = Flask(__name__)
app.logger.setLevel(logging.INFO)


def collect_prices():
    if source == "demo":
        return [(pair, f"{100 * index}.00") for index, pair in enumerate(pairs, 1)]

    query = urlencode({"pair": ",".join(pairs)})
    with urlopen(f"https://api.kraken.com/0/public/Ticker?{query}", timeout=timeout) as response:
        payload = json.load(response)
    if payload["error"] or not payload["result"]:
        raise ValueError(f"Kraken returned {payload['error']}")
    return [(pair, ticker["c"][0]) for pair, ticker in payload["result"].items()]


@app.get("/health")
def health():
    return {"status": "ok"}


@app.route("/", methods=["GET", "POST"])
def index():
    from flask import request

    prices = []
    error = ""
    if request.method == "POST":
        try:
            prices = collect_prices()
        except (OSError, ValueError, KeyError, IndexError, TypeError) as exc:
            app.logger.warning("Market request failed: %s", exc)
            error = "Источник котировок недоступен. Повторите запрос позже."

    return render_template_string(
        """<!doctype html><html lang="ru"><meta charset="utf-8">
        <meta name="viewport" content="width=device-width, initial-scale=1">
        <title>{{ title }}</title>
        <main style="max-width:42rem;margin:3rem auto;padding:1rem;font:18px system-ui">
        <h1>{{ title }}</h1>
        {% if demo %}<p>Демонстрационные данные</p>{% endif %}
        <form method="post"><button>Собрать котировки</button></form>
        {% if error %}<p role="alert">{{ error }}</p>{% endif %}
        {% if prices %}<p>Получено {{ timestamp }} UTC</p>
        <table cellpadding="8"><thead><tr><th>Тикер</th><th>Последняя цена, USD</th></tr></thead>
        <tbody>{% for pair, price in prices %}<tr><td>{{ pair }}</td><td>{{ price }}</td></tr>{% endfor %}</tbody>
        </table>{% endif %}
        </main></html>""",
        title=title, demo=source == "demo", prices=prices, error=error,
        timestamp=datetime.now(timezone.utc).strftime("%Y-%m-%d %H:%M:%S"),
    ), 502 if error else 200
