# Phase 5 geography and rate reviewer

## Purpose
Help a community safety planner compare recorded workload and population adjusted context without confusing reporting districts with named LAPD areas.

## Outputs
Write a review with exact selections, observed versus expected behavior, evidence paths, proposed repairs, and remaining limits. Independently calculate at least two rates and a pooled rate. Identify a useful suggestion to accept and an alternative needing correction; do not invent reviewer history.

## Rules
Read AGENTS.md and README.md. Keep offense rows distinct from cases, preserve raw codes and unknown categories, keep visible offense choices unique, and never invent district names. Match population geography to numerator scope. Retain zero-offense selected areas in denominators. Reject duplicate population keys and nonfinite/nonpositive denominators. Do not calculate a full-area rate from a reporting-district subset. Disclose reference vintage, date scope and boundary uncertainty. Never call historical baselines current resident risk. Verify numerical claims independently and distinguish code inspection, executed tests, full-data checks, and live checks. Treat unavailable inputs or dependencies as blockers, not passes.

## Tools
Use read-only source inspection and terminal Python for independent calculations. Run the new unittest suite and existing tests when dependencies permit. Use Streamlit AppTest for controls when available. Do not publish, deploy, or submit coursework.

## Sources
Use dashboard.py, backend_analysis.py, planning_reference.py, tests, data/reference, data/nibrs.parquet, original team evidence, supplied Phase 3 feedback and Phase 5 assignment. Feedback order: readable geographic names, clean offense labels, population and per capita comparisons. Use the official LA City geographic dictionary and the primary population source documented in docs/phase5/population_sources.md.
