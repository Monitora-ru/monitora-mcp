# Monitora MCP — Avito market data for AI agents

**[Русская версия ниже](#по-русски)**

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

## Connect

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

## Tools

| Group | Tools |
|---|---|
| Lookup | `find_location`, `get_location` (metro, districts), `find_category`, `get_category_filters` |
| Runs | `get_account`, `list_runs`, `estimate_run`, `start_run`, `get_run`, `cancel_run`, `repeat_run`, `set_watch` |
| Results | `get_analytics` (summary, prices, sellers, demand, promotion, cities, opportunities, reviews, changes), `query_listings`, `get_listing`, `get_reviews`, `export_run` (xlsx, csv, json) |

## Example prompts

- *How much is a used iPhone 16 128 GB in Kazan on Avito right now?*
- *Find laptops in Moscow listed at least 20% below similar ones.*
- *Which tyre sellers in Yekaterinburg pay for promotion?*
- *Watch my search every morning and tell me about new listings and price cuts.*
- *Analyze this competitor's shop and its reviews: what do buyers complain about?*

More in [PROMPTS.md](PROMPTS.md).

## Limits, honestly

- Public data only: what any visitor sees without logging in. No phone numbers, no messages, no access to other people's accounts.
- Up to 5,000 listings per filter set per city — that's Avito's own search limit; split wide niches by city, price range or subcategory.
- Prices are asking prices, not deal prices. "Gone from search" doesn't mean "sold".
- Runs spend the same daily listing limit as runs in the dashboard; the agent calls `estimate_run` first and names the cost.

## REST API examples

- [examples/python/price_check.py](examples/python/price_check.py) — find a city, start a run, wait, print median and the cheapest deals. Standard library only.
- [examples/node/price_check.mjs](examples/node/price_check.mjs) — the same in Node 18+.

---

## По-русски

MCP-сервер, который даёт Claude, ChatGPT, Cursor, Claude Code и своим агентам живые данные **Авито**: объявления, цены, продавцов, спрос, платное продвижение, магазины конкурентов с отзывами и изменения между срезами по расписанию.

Агент не разбирает HTML. Он вызывает инструменты, Monitora собирает публичную выдачу у себя и отдаёт структурированные данные с уже посчитанной аналитикой: медианы, сегменты, доли продавцов, выгодные предложения.

- Адрес: `https://app.monitora.ru/api/mcp`, Streamable HTTP
- Вход: OAuth 2.1 (Claude, ChatGPT) или ключ `Authorization: Bearer mk_live_…` (Cursor, Claude Code, свои агенты)
- Тарифы Pro и Business и 7 дней пробного периода — [цены](https://www.monitora.ru/#pricing)
- Подробно: [monitora.ru/mcp-avito](https://www.monitora.ru/mcp-avito/), [инструкция для агентов](https://www.monitora.ru/api/agents/), [REST API](https://www.monitora.ru/api/)

Подключение — таблица выше: она одинакова для любого языка. Ключ выпускается в кабинете, раздел «AI-агенты и API».

Готовые запросы на русском — [PROMPTS.md](PROMPTS.md).

Ограничения: только публичные данные (без телефонов и чужих кабинетов); до 5 000 объявлений на набор фильтров в городе — предел выдачи Авито; цены объявлений, а не сделок; «ушло из выдачи» не значит «продано».

Monitora не аффилирована с Авито (ООО «КЕХ еКоммерц»).

## License

Examples and configs in this repository — MIT. The Monitora service itself is commercial.
