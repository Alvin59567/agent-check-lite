# Agent Check Lite

A tiny Python test for a tool-using agent. Did the assistant call the right tools, exactly once and in order? Check a recorded run offline, with no SDK or API key.

[Try in a browser](https://aivin-agent-check.curvedhydrangea8.chatgpt.site/#tools) · [Walkthrough](https://aivin-agent-check.curvedhydrangea8.chatgpt.site/duplicate-receipt.html)

## Reproduce a double send

Unzip and run from this directory with Python 3.10 or later. Nothing to install.

```sh
python -B -m unittest -v
python check.py good.json
python check.py duplicate.json
```

The last command deliberately returns exit code 1. The run has an extra send_receipt at position 3. No emails are sent. No model is called.

## Bring your own run

Save an object with two arrays in JSON. Put your exact policy in expected and your chronologically ordered calls in actual. Each entry is a tool name string or an object containing name. Empty arrays are supported. Use at most 500 entries per array and 1 MB per file. Avoid private data. Reports include tool names.

```json
{"expected":["lookup_order","send_receipt"],"actual":["send_receipt"]}
```

Generate the actual sequence from a fresh test run, then run this step after your test suite. Fail the build on either nonzero exit status.

```yaml
- name: Check agent tools
  run: python check.py run.json
```

Exit 0 means the names matched in order, 1 means a difference, and 2 means invalid input. Positions are one-based. Diff grouping is advisory. Use exact order only when the workflow requires it. For parallel calls or flexible retries use a policy specific to that workflow.

A recorded call shows intent, not delivery. Check the resulting side effect separately with a fake service or isolated test environment. The checker does not validate arguments, infer user consent, detect missing logs, or verify model output.

## License and optional extras

MIT. Built by AIVIN MEDIA with AI assistance. You can use this version independently, including in commercial projects. The [full MIT release](https://github.com/Alvin59567/aivin-agent-qa) adds batch policies, nested arguments, JUnit reporting, token costs and six offline MCP tools. [Try the retry example](https://aivin-agent-check.curvedhydrangea8.chatgpt.site/mcp-tools). The full kits use their own input formats.
