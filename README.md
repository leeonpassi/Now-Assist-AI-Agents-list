# Now Assist AI agent and workflow catalog

[Browse the full catalog](https://leeonpassi.github.io/Now-Assist-AI-Agents-list/) · [Download an offline copy](https://github.com/leeonpassi/Now-Assist-AI-Agents-list/releases/latest/download/index.html)

Browse in source order or switch to a compact list. Search names, descriptions and notes. Filter by application, workflow, mapped or unmapped agent, Standard or Voice. Matching workflows also appear when a nested agent matches. Open a name to see the full description and related entries.

## Make your own edition

Star entries for quick access. Choose **Customize** to edit a name, application, description, notes or agent mapping. Use **Add entry** for a new agent or workflow. **Customized** shows changes. Restore individual originals from the editor. Remove dependent mappings before deleting a custom workflow.

Changes are local to your browser when storage is available. **Download my catalog** creates a standalone HTML file with the entire list, edits, stars and notes. Review your copy before sharing. Keep confidential information out of the catalog. Browser edits do not modify the public site.

## Source and build

The [original HTML](agentic_workflow_mapping_AP3_public.html) matches the [upstream Australia Patch 3 file](https://github.com/vwchen/Now-Assist-AI-Agents-list). Its headline reports 134 mapped agents and 253 total agents. The actual markup includes 67 workflows, 125 mapped agent appearances and 124 unmapped entries. We retain repeated appearances and display blank application names as Unspecified. Upstream lists no explicit license. This fork adds no license to its material.

Run `python3 build.py` to regenerate index.html from the original and catalog.html.in. Review counts when changing the source release. GitHub Pages serves the repository root on main.
