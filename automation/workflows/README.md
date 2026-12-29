# Automation Workflows

Place workflow definitions and setup documentation here. A workflow must:
1. Run the source agents independently.
2. Wait for both source reports before invoking Gemini.
3. Prevent concurrent writes to shared files.
4. Keep credentials in the automation platform's secret store, never in Git.
5. Invoke Instinct only for roles selected by the user.
6. Require explicit, per-job approval before any external application submission.

No workflow is active merely because this directory exists.
