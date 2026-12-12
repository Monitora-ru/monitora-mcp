# Monitora MCP — данные Авито для ИИ-агентов

**[English version below](#english)**

> **[Monitora](https://www.monitora.ru/)** — парсинг, мониторинг и аналитика объявлений Авито, с API и подключением к ChatGPT и Claude. Сбор выдачи и карточек в браузере, слежение за ценами по расписанию, анализ конкурентов и магазинов с отзывами, выгрузка в Excel и Google Таблицы.

MCP-сервер, который даёт Claude, ChatGPT, Cursor, Claude Code, n8n и вашим агентам живые данные **Авито**: объявления, цены, продавцов, спрос, платное продвижение, магазины конкурентов с отзывами и изменения между срезами по расписанию.

Агент не разбирает HTML. Он вызывает инструменты, Monitora собирает публичную выдачу у себя и отдаёт структурированные данные с уже посчитанной аналитикой: медианы, сегменты, доли продавцов, выгодные предложения.

| | |
|---|---|
| Адрес | `https://app.monitora.ru/api/mcp` |
| Транспорт | Streamable HTTP |
| Вход | OAuth 2.1 с динамической регистрацией клиента (Claude, ChatGPT) или ключ `Authorization: Bearer mk_live_…` |
| Инструментов | 17 |
| Тарифы | Pro и Business, а также 7 дней пробного периода — [цены](https://www.monitora.ru/#pricing) |
| Документация | [monitora.ru/mcp-avito](https://www.monitora.ru/mcp-avito/) · [инструкция для агентов](https://www.monitora.ru/api/agents/) · [REST API](https://www.monitora.ru/api/) · [OpenAPI](https://app.monitora.ru/api/v1/openapi.json) |

## Подключение

| Клиент | Как |
|---|---|
| Claude (claude.ai, десктоп) | Настройки → Коннекторы → Добавить свой коннектор → `https://app.monitora.ru/api/mcp`, вход через Monitora |
| ChatGPT | Настройки → Приложения и коннекторы → режим разработчика → новый коннектор с тем же адресом, вход через Monitora |
| Claude Code | `claude mcp add --transport http monitora https://app.monitora.ru/api/mcp` |
| Cursor | [clients/cursor.json](clients/cursor.json) → `~/.cursor/mcp.json` |
| VS Code | [clients/vscode.json](clients/vscode.json) → `.vscode/mcp.json` |
| n8n | узел MCP Client Tool, см. [clients/n8n.md](clients/n8n.md); готовый сценарий — [examples/n8n](examples/n8n/) |
| Свой агент | любой MCP-клиент со Streamable HTTP или [REST API](examples/) |

Ключ выпускается в кабинете Monitora, раздел «AI-агенты и API». С OAuth ключ не нужен: при подключении выбираете «только чтение» или «чтение и запуск сборов».

## Инструменты

| Группа | Инструменты |
|---|---|
| Справочники | `find_location`, `get_location` (метро, районы), `find_category`, `get_category_filters` |
| Сборы | `get_account`, `list_runs`, `estimate_run`, `start_run`, `get_run`, `cancel_run`, `repeat_run`, `set_watch` |
| Результаты | `get_analytics` (сводка, цены, продавцы, спрос, продвижение, города, возможности, отзывы, изменения), `query_listings`, `get_listing`, `get_reviews`, `export_run` (xlsx, csv, json) |

## Примеры запросов

- *Сколько сейчас стоит б/у iPhone 16 128 ГБ в Казани на Авито?*
- *Найди ноутбуки в Москве, выставленные минимум на 20% дешевле похожих.*
- *Кто из продавцов шин в Екатеринбурге платит за продвижение?*
- *Следи за моей выдачей каждое утро и пиши о новых объявлениях и снижениях цен.*
- *Разбери магазин конкурента и его отзывы: на что жалуются покупатели?*

Больше — в [PROMPTS.md](PROMPTS.md).

## Ограничения

- Только публичные данные: то, что видит любой посетитель без входа. Без телефонов, переписки и доступа к чужим кабинетам.
- До 5 000 объявлений на набор фильтров в городе — это предел выдачи самого Авито; широкие ниши делите по городам, ценам или подкатегориям.
- Цены объявлений, а не сделок. «Ушло из выдачи» не значит «продано».
- Сборы тратят тот же дневной лимит, что и сборы в кабинете; агент сначала вызывает `estimate_run` и называет расход.

## SDK и примеры REST API

- [monitora-python](https://github.com/Monitora-ru/monitora-python) — Python SDK: `pip install git+https://github.com/Monitora-ru/monitora-python`
- [monitora-js](https://github.com/Monitora-ru/monitora-js) — JavaScript и TypeScript SDK: `npm install github:Monitora-ru/monitora-js`

- [examples/python/price_check.py](examples/python/price_check.py) — найти город, запустить сбор, дождаться, вывести медиану и самые выгодные предложения. Только стандартная библиотека.
- [examples/node/price_check.mjs](examples/node/price_check.mjs) — то же на Node 18+.
- [examples/n8n](examples/n8n/) — сценарий n8n: после каждого прохода слежения новые объявления и снижения цен дописываются в вашу Google Таблицу.

Monitora не аффилирована с Авито (ООО «КЕХ еКоммерц»).

## Лицензия

Примеры и настройки в этом репозитории — MIT. Сам сервис Monitora коммерческий.

---

## English

> **[Monitora](https://www.monitora.ru/en/avito-mcp/)** — Avito scraping, monitoring and analytics, with an API and ChatGPT and Claude connectors.

**Monitora MCP — Avito market data for AI agents**

Remote MCP server that gives Claude, ChatGPT, Cursor, Claude Code and your own agents live data from **Avito**, Russia's largest classifieds marketplace: listings, prices, sellers, demand, paid promotion, competitor shops with reviews — and changes between scheduled snapshots.

The agent doesn't scrape HTML. It calls tools, Monitora collects the public search results on its side and returns structured data with analytics already computed (medians, segments, seller shares, deals).

| | |
|---|---|
| Endpoint | `https://app.monitora.ru/api/mcp` |
| Transport | Streamable HTTP |
| Auth | OAuth 2.1 with dynamic client registration (Claude, ChatGPT) or API key `Authorization: Bearer mk_live_…` |
| Tools | 17 |
| Plans | Pro and Business, and the 7-day trial — [pricing](https://www.monitora.ru/#pricing) |
| Docs | [monitora.ru/api/agents](https://www.monitora.ru/api/agents/) · [REST API](https://www.monitora.ru/api/) · [OpenAPI](https://app.monitora.ru/api/v1/openapi.json) |

### Connect

| Client | How |
|---|---|
| Claude (claude.ai, desktop) | Settings → Connectors → Add custom connector → `https://app.monitora.ru/api/mcp`, sign in with Monitora |
| ChatGPT | Settings → Apps & Connectors → developer mode → create connector with the same URL, sign in with Monitora |
| Claude Code | `claude mcp add --transport http monitora https://app.monitora.ru/api/mcp` |
| Cursor | [clients/cursor.json](clients/cursor.json) → `~/.cursor/mcp.json` |
| VS Code | [clients/vscode.json](clients/vscode.json) → `.vscode/mcp.json` |
| n8n | MCP Client Tool node, see [clients/n8n.md](clients/n8n.md) |
| Your agent | any MCP client with Streamable HTTP, or the [REST API](examples/) |

API keys are created in the Monitora dashboard → «AI-агенты и API». With OAuth no key is needed; you choose read-only or read + run when connecting.

### Tools

| Group | Tools |
|---|---|
| Lookup | `find_location`, `get_location` (metro, districts), `find_category`, `get_category_filters` |
| Runs | `get_account`, `list_runs`, `estimate_run`, `start_run`, `get_run`, `cancel_run`, `repeat_run`, `set_watch` |
| Results | `get_analytics` (summary, prices, sellers, demand, promotion, cities, opportunities, reviews, changes), `query_listings`, `get_listing`, `get_reviews`, `export_run` (xlsx, csv, json) |

### Example prompts

- *How much is a used iPhone 16 128 GB in Kazan on Avito right now?*
- *Find laptops in Moscow listed at least 20% below similar ones.*
- *Which tyre sellers in Yekaterinburg pay for promotion?*
- *Watch my search every morning and tell me about new listings and price cuts.*
- *Analyze this competitor's shop and its reviews: what do buyers complain about?*

More in [PROMPTS.md](PROMPTS.md).

### Limits, honestly

- Public data only: what any visitor sees without logging in. No phone numbers, no messages, no access to other people's accounts.
- Up to 5,000 listings per filter set per city — that's Avito's own search limit; split wide niches by city, price range or subcategory.
- Prices are asking prices, not deal prices. "Gone from search" doesn't mean "sold".
- Runs spend the same daily listing limit as runs in the dashboard; the agent calls `estimate_run` first and names the cost.

### SDKs and REST API examples

- [monitora-python](https://github.com/Monitora-ru/monitora-python) — Python SDK
- [monitora-js](https://github.com/Monitora-ru/monitora-js) — JavaScript/TypeScript SDK

- [examples/python/price_check.py](examples/python/price_check.py) — find a city, start a run, wait, print median and the cheapest deals. Standard library only.
- [examples/node/price_check.mjs](examples/node/price_check.mjs) — the same in Node 18+.

Monitora is not affiliated with Avito.

### License

Examples and configs in this repository — MIT. The Monitora service itself is commercial.
