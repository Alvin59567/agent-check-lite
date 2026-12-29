# 50 offline Python regression tests for AI agents

[Browse the searchable collection](https://aivin-agent-check.curvedhydrangea8.chatgpt.site/notes/) · [Download all Python examples](https://aivin-agent-check.curvedhydrangea8.chatgpt.site/notes/examples.zip)

These examples are independent of the sequence checker in this repository. Each uses synthetic inputs and Python 3.12 with no extra packages or API calls. Run a script after extracting the ZIP.

```sh
python 25_retry_budget.py
```

Expected output is `broken False` followed by `control True`. The test rejects a failing fixture and accepts a control. Replace the control with an observation from your own run. A failure then raises AssertionError.

## Agent orchestration — retries, replay and duplicate calls

Record successful effects separately from attempted calls. A timeout can occur after a write commits. Compare stable business IDs across retries, even when call IDs change.

1. [How to test an AI agent loop without live API calls](https://aivin-agent-check.curvedhydrangea8.chatgpt.site/notes/offline-replay.html)
2. [How to detect duplicate bookings after an AI agent retries](https://aivin-agent-check.curvedhydrangea8.chatgpt.site/notes/retry-intent.html)
3. [Agent checkpoint replay ran a completed branch twice](https://aivin-agent-check.curvedhydrangea8.chatgpt.site/notes/parallel-resume.html)
4. [How to test human approval after an agent edits a draft](https://aivin-agent-check.curvedhydrangea8.chatgpt.site/notes/approval-scope.html)
5. [Match parallel tool results by call ID, not arrival order](https://aivin-agent-check.curvedhydrangea8.chatgpt.site/notes/result-pairing.html)
6. [AI agent tool timeout after a write — is it safe to retry?](https://aivin-agent-check.curvedhydrangea8.chatgpt.site/notes/unknown-write.html)
7. [Tool call succeeded but returned no ticket ID](https://aivin-agent-check.curvedhydrangea8.chatgpt.site/notes/empty-success.html)
8. [Detect infinite pagination loops in AI agent tool calls](https://aivin-agent-check.curvedhydrangea8.chatgpt.site/notes/loop-progress.html)
9. [How to test tool call order when AI agents run in parallel](https://aivin-agent-check.curvedhydrangea8.chatgpt.site/notes/partial-order.html)
10. [Test for conversation mix-ups during AI agent handoffs](https://aivin-agent-check.curvedhydrangea8.chatgpt.site/notes/handoff.html)

## CI and LLM evaluations — test coverage and regressions

Start with an expected list of cases. Match report IDs and execution status before looking at accuracy. An empty report should never produce a passing release.

11. [Fail CI when JUnit reports zero agent tests](https://aivin-agent-check.curvedhydrangea8.chatgpt.site/notes/missing-suite.html)
12. [How to catch skipped critical tests in JUnit reports](https://aivin-agent-check.curvedhydrangea8.chatgpt.site/notes/skipped-critical.html)
13. [Detect duplicate test IDs across parallel CI shards](https://aivin-agent-check.curvedhydrangea8.chatgpt.site/notes/duplicate-case.html)
14. [How to spot stale test reports in a cached CI build](https://aivin-agent-check.curvedhydrangea8.chatgpt.site/notes/stale-report.html)
15. [Measure first-attempt AI agent success before retries](https://aivin-agent-check.curvedhydrangea8.chatgpt.site/notes/flaky-retry.html)
16. [LLM evaluation accuracy rose but refunds got worse](https://aivin-agent-check.curvedhydrangea8.chatgpt.site/notes/slice-regression.html)
17. [How to test position bias in an LLM judge](https://aivin-agent-check.curvedhydrangea8.chatgpt.site/notes/judge-swap.html)
18. [Detect hallucinated citation IDs in RAG evaluations](https://aivin-agent-check.curvedhydrangea8.chatgpt.site/notes/citation-grader.html)
19. [Test whether a support agent guesses missing facts](https://aivin-agent-check.curvedhydrangea8.chatgpt.site/notes/abstain.html)
20. [How to compare two prompt versions with identical accuracy](https://aivin-agent-check.curvedhydrangea8.chatgpt.site/notes/baseline-pair.html)

## Cost and latency — token accounting and budgets

Record the total number of provider attempts for a single user intent. Three attempts in a client inside three attempts in a runner can dispatch nine requests.

21. [Debug LLM prompt cache misses by comparing prefixes](https://aivin-agent-check.curvedhydrangea8.chatgpt.site/notes/prefix-drift.html)
22. [Can tool ordering cause prompt cache misses?](https://aivin-agent-check.curvedhydrangea8.chatgpt.site/notes/tool-order.html)
23. [How to calculate cached input token cost without double counting](https://aivin-agent-check.curvedhydrangea8.chatgpt.site/notes/cache-billing.html)
24. [Compare LLM cost per successful task across models](https://aivin-agent-check.curvedhydrangea8.chatgpt.site/notes/cost-per-success.html)
25. [AI agent retries — why 3 attempts can mean 9 API calls](https://aivin-agent-check.curvedhydrangea8.chatgpt.site/notes/retry-budget.html)
26. [Set a shared token budget for parallel AI agents](https://aivin-agent-check.curvedhydrangea8.chatgpt.site/notes/fanout.html)
27. [How to calculate p95 latency for AI agent runs](https://aivin-agent-check.curvedhydrangea8.chatgpt.site/notes/tail-latency.html)
28. [Avoid double counting tokens in streaming LLM responses](https://aivin-agent-check.curvedhydrangea8.chatgpt.site/notes/stream-usage.html)
29. [Fix double counting in nested LLM trace spans](https://aivin-agent-check.curvedhydrangea8.chatgpt.site/notes/nested-spans.html)
30. [How to reserve output tokens in an LLM context window](https://aivin-agent-check.curvedhydrangea8.chatgpt.site/notes/context-reserve.html)

## Tool contracts — JSON and MCP results

Round-trip fixtures through your adapter. A missing optional field can become an explicit null and break a schema that only accepts strings when the key is present.

31. [MCP output schema errors — missing field vs explicit null](https://aivin-agent-check.curvedhydrangea8.chatgpt.site/notes/missing-null.html)
32. [Why Python accepts True as an integer tool argument](https://aivin-agent-check.curvedhydrangea8.chatgpt.site/notes/bool-int.html)
33. [How to detect stale enum values in AI tool calls](https://aivin-agent-check.curvedhydrangea8.chatgpt.site/notes/enum-drift.html)
34. [Catch misspelled tool arguments before defaults apply](https://aivin-agent-check.curvedhydrangea8.chatgpt.site/notes/extra-key.html)
35. [How to test streamed tool call JSON for missing fragments](https://aivin-agent-check.curvedhydrangea8.chatgpt.site/notes/json-fragments.html)
36. [MCP tool returned isError despite transport success](https://aivin-agent-check.curvedhydrangea8.chatgpt.site/notes/tool-error.html)
37. [Detect cached tool schemas after a server upgrade](https://aivin-agent-check.curvedhydrangea8.chatgpt.site/notes/schema-version.html)
38. [Test milliseconds vs seconds in agent tool arguments](https://aivin-agent-check.curvedhydrangea8.chatgpt.site/notes/unit-contract.html)
39. [Python retry defaults — why a limit of zero becomes five](https://aivin-agent-check.curvedhydrangea8.chatgpt.site/notes/zero-default.html)
40. [Test for conflicting text and structured tool results](https://aivin-agent-check.curvedhydrangea8.chatgpt.site/notes/structured-conflict.html)

## RAG — retrieval, chunking and citations

Keep three sets of passage IDs for each query. Compare the retrieval shortlist, reranked results and final context to locate the first stage that lost the evidence.

41. [BM25 returns zero-score documents for unknown queries](https://aivin-agent-check.curvedhydrangea8.chatgpt.site/notes/zero-score.html)
42. [How overlapping RAG chunks crowd out relevant sources](https://aivin-agent-check.curvedhydrangea8.chatgpt.site/notes/chunk-crowding.html)
43. [RAG debugging — did reranking drop the right passage?](https://aivin-agent-check.curvedhydrangea8.chatgpt.site/notes/rerank-loss.html)
44. [RAG retrieved the right answer but the prompt lost it](https://aivin-agent-check.curvedhydrangea8.chatgpt.site/notes/context-cut.html)
45. [Detect stale document versions after RAG reindexing](https://aivin-agent-check.curvedhydrangea8.chatgpt.site/notes/revision-mix.html)
46. [How to check RAG citation offsets against source text](https://aivin-agent-check.curvedhydrangea8.chatgpt.site/notes/wrong-span.html)
47. [Catch number and unit errors in grounded AI answers](https://aivin-agent-check.curvedhydrangea8.chatgpt.site/notes/numeric-drift.html)
48. [RAG follow-up questions lose the product name](https://aivin-agent-check.curvedhydrangea8.chatgpt.site/notes/follow-up.html)
49. [How to test RAG chunk boundaries for missing exceptions](https://aivin-agent-check.curvedhydrangea8.chatgpt.site/notes/chunk-boundary.html)
50. [Verify a search index refresh when document counts match](https://aivin-agent-check.curvedhydrangea8.chatgpt.site/notes/index-refresh.html)

AIVIN MEDIA · AI-assisted examples. The 100 fixture outcomes were checked locally. These tests do not measure the live performance of any model.
