import json
import os
import tomllib
from urllib.request import Request, urlopen

from flask import Flask, render_template_string, request

with open(os.environ["MARKET_CONFIG"], "rb") as file:
    config = tomllib.load(file)

app = Flask(__name__)


@app.get("/health")
def health():
    return {"status": "ok"}


def latest_block(url):
    query = Request(
        url,
        data=json.dumps({"jsonrpc": "2.0", "id": 1, "method": "eth_blockNumber", "params": []}).encode(),
        headers={"Content-Type": "application/json"},
    )
    with urlopen(query, timeout=5) as response:
        return int(json.load(response)["result"], 16)


@app.route("/", methods=["GET", "POST"])
def index():
    url = config.get("rpc_url", "")
    block = None
    error = ""
    if request.method == "POST":
        try:
            block = latest_block(url) if url else 12345678
        except (OSError, ValueError, KeyError, TypeError) as exc:
            app.logger.warning("Ethereum RPC failed: %s", exc)
            error = "Нода Ethereum не ответила. Проверьте адрес RPC и повторите запрос."

    return render_template_string(
        """<!doctype html><html lang="ru"><meta charset="utf-8">
        <meta name="viewport" content="width=device-width, initial-scale=1">
        <title>{{ title }}</title>
        <main style="max-width:42rem;margin:3rem auto;padding:1rem;font:18px system-ui">
        <h1>{{ title }}</h1>
        {% if demo %}<p>Демонстрационные данные</p>{% endif %}
        <form method="post"><button>Получить номер блока</button></form>
        {% if error %}<p role="alert">{{ error }}</p>{% endif %}
        {% if block is not none %}<p>Последний блок: <strong>{{ block }}</strong></p>{% endif %}
        </main></html>""",
        title=config["title"], demo=not url, block=block, error=error,
    ), 502 if error else 200
