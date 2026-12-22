# Claude 3D Builds pilot: floating data-center cooling module

**Status: experiment brief; no model generated or tested yet.** This is a synthetic floating-module benchmark, not a reconstruction of Lingang, Keppel Loyang, or an approved engineering design. Keep it out of the production scene and cost workbook until the experiment has been evaluated.

## Paste into Claude

> Use 3D Builds to create an editable, cutaway 3D model of one conceptual floating data-center cooling module. Use millimetres. Make the test envelope exactly 6000 × 3000 × 2800 mm; these are fictional benchmark dimensions, not site dimensions. Show a chiller as the only thermal interface between two distinct circuits. Use blue for the once-through seawater side: hull intake → strainer → pump → chiller seawater side → separate hull discharge. Use orange for the closed chilled-water side: chiller chilled-water supply → indoor cooling unit → return to chiller. Add flow arrows and a legend in the presentation view. Do not mix the circuits or route seawater to IT equipment. Represent equipment as simple solids; keep the envelope, each equipment item and the two circuits identifiable. Keep text and arrows out of the STEP geometry if possible. Label the scene CONCEPT — NOT FOR CONSTRUCTION. Do not invent real performance, cost, pipe sizes or equipment ratings. Provide an isometric and a section view, a list of the modeled parts, and an exportable STEP file. If export is unavailable, say why rather than claiming it was produced.

## Quick test

1. Start a timer with the first prompt. Record plan, first usable preview time, time to usable STEP, and number of correction prompts. Treat any missing feature as a result, not a reason to quietly change the test.
2. Check the isometric and section: both circuits are visually traceable in the right order; intake and discharge are distinct; no seawater enters the chilled-water side. Save one screenshot with the legend.
3. Ask for exactly one edit: move the seawater pump 300 mm along the long axis; reconnect only its adjacent segments. Check that the module envelope, indoor unit and other loop did not move.
4. Open the STEP in FreeCAD or Fusion. Verify the intended envelope with the measure tool (do not count presentation arrows or labels), check whether equipment can be picked separately, and check the reported units. Record any missing solids, gaps, unwanted overlaps or geometry grouped into one body. STEP is for geometry handoff, not feature history. An optional 3MF is for a separate scale-print trial, not a substitute for STEP.
5. Save a short result: elapsed times, edit prompts, screenshots, measured envelope, STEP import outcome, and verdict. Keep private/customer drawings out of the experiment.

| Verdict | Rule |
| --- | --- |
| Useful CAD starting point | Both circuits read correctly, the edit stays local, and the STEP opens with the correct envelope and individually inspectable equipment. |
| Visualization only | The concept reads clearly, but geometry import, dimensions, or part separation fails. Use a screenshot, not its quantities. |
| Rebuild manually | Flow is misleading, editing breaks unrelated parts, or both exports are unusable. |

If the pilot passes, add it as an explicitly fictional educational cutaway only. A second experiment could map components to assumed 4D installation stages and a 5D quantity basis, but any quantities or prices would need separate verification. Skip stress simulation in this trial; it does not answer the CAD handoff question.

## Public references

- [Anthropic 3D Builds release notes](https://claude.com/changelog/design-3d-parts-in-claude)
- [Anthropic 3D Builds documentation and export limits](https://support.claude.com/en/articles/19151300-get-started-with-claude-3d-builds)
- [Keppel floating data-center EIA, PDF p. 30](https://www.keppeldatacentres.com/file/innovations/floating-dc-eia/eia-report-revised-2-jun-2025.pdf#page=30), a reference for the separation of the seawater and chilled-water paths, not a source of dimensions for this pilot.
