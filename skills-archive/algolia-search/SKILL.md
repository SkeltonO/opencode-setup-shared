---
name: algolia-search
description: "Use when implementing or tuning Algolia search — record and index design, splitting large records, searchableAttributes order, customRanking, attributesForFaceting, replicas for sorting, InstantSearch (React/JS/Vue) UI, keeping indexes in sync, API key types and secured keys for multi-tenant filtering, and analytics-driven relevance tuning."
license: MIT
---

# Algolia Search

## When to Use This Skill
- Product, docs, or content search with typo tolerance and facets
- Search results feel irrelevant
- Multi-tenant search where users must only see their data

## Record design
```json
{
  "objectID": "sku-123",
  "name": "Trail Running Shoe",
  "brand": "Acme",
  "categories": ["Shoes", "Running"],
  "description": "Lightweight shoe with…",
  "price": 129,
  "popularity": 8423,
  "in_stock": true,
  "tenant_id": "store-9"
}
```
- One record per searchable thing; stable `objectID`.
- Only include attributes used for search, display, filtering, or ranking — keep records small (size limits apply).
- Split long documents into multiple records (per section) with a shared `distinct` key.

## Index settings
```js
await client.setSettings({ indexName: 'products', indexSettings: {
  searchableAttributes: ['name', 'brand', 'categories', 'unordered(description)'],
  customRanking: ['desc(popularity)', 'desc(in_stock)'],
  attributesForFaceting: ['searchable(brand)', 'categories', 'filterOnly(tenant_id)', 'price'],
  attributesToSnippet: ['description:20'],
}});
```
- `searchableAttributes` order matters: earlier attributes rank higher.
- `customRanking` breaks ties using business metrics.
- Sorting by price etc. needs a **replica** index (virtual replicas for relevance-sorted variants).

## UI with InstantSearch
```tsx
<InstantSearch searchClient={liteClient(APP_ID, SEARCH_KEY)} indexName="products">
  <SearchBox />
  <RefinementList attribute="brand" />
  <Hits hitComponent={Hit} />
  <Pagination />
</InstantSearch>
```

## Keeping data in sync
- Full reindex: build into a temp index, then move it atomically onto the live one (`replaceAllObjects`).
- Incremental: `saveObjects` / `partialUpdateObjects` / `deleteObjects` on change events (batched).

## Keys and security
- Admin key server-side only. Search-only key in the browser.
- Multi-tenant: generate a **secured API key** server-side with `filters: 'tenant_id:store-9'` so users can't remove the filter.

## Relevance tuning
- Look at Analytics: top searches, no-result searches, click position.
- Add synonyms and rules for no-result queries; adjust typo tolerance for codes/SKUs (`disableTypoToleranceOnAttributes`).
- Send click/conversion events (Insights) to enable personalisation and dynamic re-ranking.
