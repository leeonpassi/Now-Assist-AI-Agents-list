# Now Assist partner workshop

[Open the interactive catalog](https://leeonpassi.github.io/Now-Assist-AI-Agents-list/) in your browser. For offline workshops, [download the HTML file](https://github.com/leeonpassi/Now-Assist-AI-Agents-list/releases/latest/download/index.html).

Choose IT operations, change risk, customer service, cybersecurity, employee service, AI governance or IT visibility. Start with the buyer’s question, explore three suggested workflows and agree on a measure of success. Combine selections across topics and download a Markdown workshop brief with partner, customer and platform-owner next steps.

**Show all** opens the full directory. Search includes agent descriptions. The shortlist stays in the current tab and clears on reload. No credentials or customer details are required.

## Coverage and limits

This independent guide uses the [upstream Australia Patch 3 snapshot](https://github.com/vwchen/Now-Assist-AI-Agents-list). The supplied HTML contains 67 workflow blocks, 125 nested agent cards and 124 unmapped agent entries. Cards are appearances, not a distinct-agent count. The workshop recommendations are editorial. Check entitlements, release, active workflows and permissions before promising a demonstration.

The [original HTML](agentic_workflow_mapping_AP3_public.html) remains unchanged. Upstream has no explicit license listed. This fork adds no new license to upstream material.

## Maintenance

Edit partner guidance in `partner.html.in` and run `python3 build.py` to regenerate `index.html`. Review count assertions when updating the upstream snapshot. Test all seven priorities, search, shortlist deduplication and the exported brief before release.

## Design references

- [Basanos](https://github.com/leojacinto/project-basanos) frames governance around decision ownership across systems.
- [Khepri](https://github.com/leojacinto/project-khepri) organizes reusable agent definitions in a scoped SDK project.
- [Sybil](https://github.com/leojacinto/project-sybil) compares implementation paths against a shared business specification.
- [AI Learning Day](https://github.com/leojacinto/AILearningDay) documents a browser-accessible experience and the architecture that supports it.
