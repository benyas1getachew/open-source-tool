# prompteval

pytest for prompts. write a yaml suite of prompt cases, run them against a model, get pass/fail
back. the point is to catch it when a prompt tweak quietly breaks something that used to work.

still early - the core library and cli work, packaging and docs are the parts I'm still poking at.

## quick look

```yaml
# suite.yaml
cases:
  - input: "what is the capital of france?"
    expected: "Paris"
    evaluator: contains
```

```bash
prompteval run suite.yaml --provider ollama:llama3.1
```
