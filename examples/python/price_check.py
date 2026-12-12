"""Цена товара на Авито по объявлениям — через REST API Monitora.

Находит город, запускает сбор, ждёт готовности и печатает медиану,
коридор цен и самые выгодные объявления. Только стандартная библиотека.

    MONITORA_KEY=mk_live_... python price_check.py "iPhone 16 128" Казань
"""

import json
import os
import sys
import time
import urllib.parse
import urllib.request

API = "https://app.monitora.ru/api/v1"
KEY = os.environ["MONITORA_KEY"]


def call(method: str, path: str, body: dict | None = None, **query) -> dict:
    url = API + path + ("?" + urllib.parse.urlencode(query) if query else "")
    data = json.dumps(body).encode() if body is not None else None
    req = urllib.request.Request(url, data=data, method=method, headers={
        "Authorization": f"Bearer {KEY}",
        "Accept": "application/json",
        "Content-Type": "application/json",
    })
    with urllib.request.urlopen(req, timeout=60) as resp:
        return json.load(resp)


def main(query: str, city: str) -> None:
    places = call("GET", "/locations", q=city)["data"]
    if not places:
        sys.exit(f"Город не найден: {city}")
    place = places[0]

    run = {"query": query, "locations": [place["id"]], "listings": 200, "localFirst": True}

    estimate = call("POST", "/runs/estimate", run)
    print(f"Спишется объявлений: {estimate.get('listings')}")

    started = call("POST", "/runs", run)
    run_id = started["id"]
    print(f"Сбор {run_id}: {place['name']}, «{query}»")

    while True:
        state = call("GET", f"/runs/{run_id}")
        if state["status"] in ("done", "partial"):
            break
        if state["status"] in ("failed", "canceled"):
            sys.exit(f"Сбор не удался: {state.get('note')}")
        time.sleep(15)

    prices = call("GET", f"/runs/{run_id}/analytics/prices")
    print(json.dumps(prices, ensure_ascii=False, indent=2)[:1500])

    deals = call("GET", f"/runs/{run_id}/listings", filter="cheap", limit=5)["data"]
    print("\nДешевле похожих:")
    for item in deals:
        print(f"  {item['price']:>9} ₽  {item['title']}  {item['url']}")


if __name__ == "__main__":
    if len(sys.argv) != 3:
        sys.exit('Использование: price_check.py "запрос" Город')
    main(sys.argv[1], sys.argv[2])
