# Software example · Export a filtered table

Use these prompts in separate conversations in the same project. If messaging is unavailable, carry the candidate revision and evidence between conversations yourself.

**Manager**

```text
$project-manage Plan one batch for exporting visible table rows as CSV.
Include sorting, quoting and empty results. Define the handoff and acceptance
checks. Return a draft only.
```

**SWE, after assignment**

```text
$project-swe Implement the approved CSV batch. Test quoted fields and sorting.
Report the exact candidate, commands and residual risks. Do not publish.
```

**QA, after replacing REVISION with the delivered commit**

```text
$project-qa Verify REVISION using an independent CSV reader. Compare exported
rows with the filtered view. Report the smallest failing input for each defect.
Keep production files unchanged.
```

**Manager**

```text
$project-manage Compare both reports against the candidate. Identify missing
evidence and recommend acceptance or rework. Do not merge or push.
```
