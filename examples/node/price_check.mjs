// Цена товара на Авито по объявлениям — через REST API Monitora. Node 18+.
//
//   MONITORA_KEY=mk_live_... node price_check.mjs "iPhone 16 128" Казань

const API = "https://app.monitora.ru/api/v1";
const KEY = process.env.MONITORA_KEY;

async function call(method, path, body, query) {
  const url = `${API}${path}${query ? `?${new URLSearchParams(query)}` : ""}`;
  const res = await fetch(url, {
    method,
    headers: { Authorization: `Bearer ${KEY}`, Accept: "application/json", "Content-Type": "application/json" },
    body: body ? JSON.stringify(body) : undefined,
  });
  if (!res.ok) throw new Error(`${res.status} ${await res.text()}`);
  return res.json();
}

const [query, city] = process.argv.slice(2);
if (!query || !city) throw new Error('Использование: node price_check.mjs "запрос" Город');

const [place] = (await call("GET", "/locations", null, { q: city })).data;
if (!place) throw new Error(`Город не найден: ${city}`);

const run = { query, locations: [place.id], listings: 200, localFirst: true };
const estimate = await call("POST", "/runs/estimate", run);
console.log(`Спишется объявлений: ${estimate.listings}`);

const { id } = await call("POST", "/runs", run);
console.log(`Сбор ${id}: ${place.name}, «${query}»`);

for (;;) {
  const { status, note } = await call("GET", `/runs/${id}`);
  if (status === "done" || status === "partial") break;
  if (status === "failed" || status === "canceled") throw new Error(`Сбор не удался: ${note}`);
  await new Promise((r) => setTimeout(r, 15_000));
}

const prices = await call("GET", `/runs/${id}/analytics/prices`);
console.log(JSON.stringify(prices, null, 2).slice(0, 1500));

const deals = (await call("GET", `/runs/${id}/listings`, null, { filter: "cheap", limit: 5 })).data;
console.log("\nДешевле похожих:");
for (const item of deals) console.log(`  ${item.price} ₽  ${item.title}  ${item.url}`);
