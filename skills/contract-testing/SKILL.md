---
name: contract-testing
description: "Use when setting up consumer-driven contract tests (Pact) or schema contracts between services — writing consumer tests, provider verification, provider states, broker publishing, and can-i-deploy gates."
license: MIT
---

# Contract Testing

Contract tests verify that a consumer's expectations and a provider's
behaviour match — each side tested in isolation, in seconds.

## When to Use This Skill
- Microservices or frontend/backend teams deploy independently
- End-to-end environments are slow, shared, and flaky
- An API change broke a client that nobody knew about

## Consumer-driven flow (Pact)
1. **Consumer test** records the interactions it needs against a Pact mock server.
2. The generated pact file is **published** to a Pact Broker (or PactFlow) tagged with branch/version.
3. **Provider verification** replays every interaction against the real provider.
4. **can-i-deploy** checks the broker before each deploy.

```ts
// consumer.pact.test.ts
const provider = new PactV3({ consumer: 'web', provider: 'orders-api' });

it('gets an order', () => {
  provider
    .given('order 42 exists')
    .uponReceiving('a request for order 42')
    .withRequest({ method: 'GET', path: '/orders/42' })
    .willRespondWith({
      status: 200,
      body: MatchersV3.like({ id: 42, status: 'paid', total: 19.99 }),
    });
  return provider.executeTest(async (mock) => {
    const order = await getOrder(mock.url, 42);
    expect(order.status).toBe('paid');
  });
});
```

## Provider side
- Implement **provider states** (`'order 42 exists'`) as setup hooks that seed data.
- Verify against pacts from the broker using consumer version selectors
  (`mainBranch`, `deployedOrReleased`).
- Run verification in the provider's CI on every change.

## Rules
- Use matchers (`like`, `eachLike`, `regex`) — assert shape, not exact values.
- Only include fields the consumer actually reads; extra provider fields are fine.
- Contracts test the interface, not business logic — keep functional tests separate.
- Gate deploys with `pact-broker can-i-deploy --pacticipant web --version $SHA --to-environment production`.
- Record deployments (`record-deployment`) so the broker knows what is live.

## Alternatives
- **Schema-first**: OpenAPI + validation in both test suites (e.g., Prism, openapi-backend). Good when you own both sides.
- **Bi-directional** (PactFlow): compare consumer pacts with a provider OpenAPI spec.
