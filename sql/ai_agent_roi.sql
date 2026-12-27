-- AI Agent Cost & ROI analysis (demo/synthetic data)
-- Net value and ROI by agent
SELECT
    agent_name,
    department,
    SUM(tasks_completed) AS tasks,
    SUM(ai_cost) AS ai_cost,
    SUM(human_cost_saved) AS value_saved,
    SUM(rework_cost) AS rework_cost,
    SUM(human_cost_saved) - SUM(ai_cost) - SUM(rework_cost) AS net_value,
    ROUND(100.0 * (SUM(human_cost_saved) - SUM(ai_cost) - SUM(rework_cost))
          / NULLIF(SUM(ai_cost), 0), 1) AS roi_pct,
    ROUND(100.0 * SUM(errors) / NULLIF(SUM(tasks_completed), 0), 2) AS error_rate_pct
FROM ai_agent_usage  -- synthetic demo table
GROUP BY agent_name, department
ORDER BY net_value DESC;

-- Losing agents: fix or switch off
SELECT agent_name, department
FROM ai_agent_usage
GROUP BY agent_name, department
HAVING SUM(human_cost_saved) - SUM(ai_cost) - SUM(rework_cost) < 0;

-- Monthly spend vs savings trend
SELECT month, SUM(ai_cost) AS spend, SUM(human_cost_saved) AS saved
FROM ai_agent_usage
GROUP BY month
ORDER BY month;
