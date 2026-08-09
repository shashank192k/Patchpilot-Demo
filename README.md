# patchpilot-demo

A small orders service used to demonstrate [PatchPilot](https://github.com/shashank192k/patchpilot),
a context-aware AI code review agent.

The interesting part of this repository is the **pull requests**. Each one introduces a
realistic defect, and PatchPilot reviews it automatically as a GitHub Action. The comments
you see on those PRs are the demo.

```
orders/       pricing, discounts, and the order pipeline
storefront/   the TypeScript client
tests/        pytest suite
```
