# Test Quality

## Do

- **Prove a contract.** Name the plausible regression each case catches. Call
  the smallest stable interface that exercises the real path at risk. Assert
  the exact result, error, persisted state, or promised side effect.
- **Cover meaningful differences.** Pick representative success, failure, and
  boundary cases when they can reveal different bugs. Reuse existing coverage;
  parameterize variations of one behavior with explicit inputs and expectations.
- **Keep the real path real.** Prefer real, fast, deterministic dependencies;
  otherwise use a fake, then a stub or mock at a boundary. Control time, random
  inputs, I/O, and state. Use isolated fixtures and explicit synchronization.
- **Make failures readable.** Use Arrange–Act–Assert for one behavior per test.
  Name it `UnitOfWork_StateUnderTest_ExpectedBehavior`. Keep decisive inputs
  and expected results visible; assert multiple effects only of that behavior.

## Don't

- Don't stub out the behavior under test or pin private helpers, incidental
  logs, or internal call order. Assert a boundary interaction or exact count
  only when it is part of the contract, such as sending one notification.
- Don't use tautologies, echoed mock values, or bare no-throw assertions. Get
  expected values from the contract, not the same production code under test.
- Don't add unrelated cases, redundant combinations, or tests just to raise
  coverage. Don't branch in test logic; split or parameterize distinct scenarios.
- Don't depend on sleeps, live external services, ambient time, shared mutable
  state, or test order for routine checks.
