# ServiceNow AI agent catalog

[Browse the catalog](https://leeonpassi.github.io/Now-Assist-AI-Agents-list/) · [Download the offline edition](https://github.com/leeonpassi/Now-Assist-AI-Agents-list/releases/latest/download/index.html)

The catalog opens on **Brazil**. Select a name to see a short description, suggested personas, example actions, associated workflows, role information and documentation. Select a workflow name to find related agents. Search by task, product, permission or tool. Use the release selector to view Australia or the original Australia Patch 3 workflow map.

**New in Brazil** highlights 14 references absent from the Australia index by both page ID and normalized name. Quote AI agent changed IDs and is excluded. These are documentation differences. Verify product launch dates, licensing and availability separately.

## Sources and interpretation

The [Brazil](https://github.com/ServiceNow/ServiceNowDocs/tree/brazil/markdown/intelligent-experiences) and [Australia](https://github.com/ServiceNow/ServiceNowDocs/tree/australia/markdown/intelligent-experiences) indexes include 555 and 544 ServiceNow reference pages with role tables. Documentation belongs to ServiceNow, Inc. See the [source terms](https://github.com/ServiceNow/ServiceNowDocs/blob/brazil/LICENSE). Each entry links to its release source. Current product documentation can change independently.

Workflow names come from the documented associations. A missing association means no named workflow was found in that reference. Editorial examples and tool labels illustrate tasks. Persona suggestions use product and task names following the [AI Gallery](https://applibrary.service-now.com/ai_gallery?id=ai_gallery_view_all&type=use_case&view=persona&tab=agents&spa=1) groups with additional platform and integration roles. These suggestions do not grant access.

This independent interface follows the [Brand Center](https://brandcenter.servicenow.com/) preview. Arial substitutes for ServiceNow Sans where unavailable.

To refresh, run `python3 references.py AU_DIR BR_DIR` with both branches’ markdown/intelligent-experiences directories. Review references.json, check the comparison counts and run `python3 build.py`.

## Make your own edition

Star entries for quick access. Choose **Customize** to edit a name, application, description, notes or use case. The original map also supports reassignment. Use **Add entry** for a new agent or workflow. **Customized** shows changes. Restore individual originals from the editor. Remove dependent mappings before deleting a custom workflow.

Edits and stars on documented agents are release-specific. Added entries appear across releases. Changes are local to your browser when storage is available. **Download my catalog** creates a standalone HTML file with the entire list, edits, stars and notes. Review your copy before sharing. Keep confidential information out of the catalog. Browser edits do not modify the public site.

## Source and build

The [original HTML](agentic_workflow_mapping_AP3_public.html) matches the [upstream Australia Patch 3 file](https://github.com/vwchen/Now-Assist-AI-Agents-list). Its headline reports 134 mapped agents and 253 total agents. The actual markup includes 67 workflows, 125 mapped agent appearances and 124 unmapped entries. We retain repeated appearances and display blank application names as Unspecified. Upstream lists no explicit license. This fork adds no license to its material.

Run `python3 build.py` to regenerate index.html from the original and catalog.html.in. Review counts when changing the source release. GitHub Pages serves the repository root on main.
