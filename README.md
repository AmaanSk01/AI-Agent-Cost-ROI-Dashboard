# AI Agent Cost & ROI Dashboard

**Demo / synthetic data only.** This project uses simulated company data to show how a business can measure whether its AI agents are actually earning — or quietly leaking money. It is not real employer or client data.

## Problem
Companies are deploying AI agents for support, sales and operations, but most only track usage. This dashboard tracks value: what each agent costs, what it saves, where errors create rework, and which agents should be scaled, fixed or switched off.

## What it shows
- Premium digital intro with a live-style agent console and animated workflow
- AI-agent journey tracing one ticket: AI path vs human path
- Big dynamic dashboard: 8 KPIs, monthly spend vs savings, net-value waterfall, human-vs-AI cost per task, error-rate chart, cumulative net value, spend donut, ROI-vs-error bubble chart, monthly heatmap
- Department filters that recalculate KPIs, charts, insights and leaderboard live
- Searchable/sortable agent leaderboard with per-agent detail panel
- Scenario simulator (Conservative / Balanced / Aggressive) for next-12-months net value
- Ranked recommendations with money impact
- CSV download and executive-summary copy

Headline demo figures: $184k net value, +83% ROI, $31.6k rework cost, 2 losing agents (synthetic).

## Files
- `dashboard/index.html` — the full interactive dashboard (open in a browser)
- `sql/ai_agent_roi.sql` — analysis queries
- `python/ai_agent_roi.py` — synthetic data + ROI calculations
- `dax/measures.dax` — Power BI measures

## Portfolio
Part of Amaan Shaikh's marketing & finance analytics portfolio: https://tinyurl.com/amaan-shaikh-portfolio
