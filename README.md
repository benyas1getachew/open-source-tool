# prompteval

pytest for prompts. write a yaml suite of prompt cases, run them against a model, get pass/fail
back. the point is to catch it when a prompt tweak quietly breaks something that used to work.

still early - the core library and cli work, packaging and docs are the parts I'm still poking at.

## install

not on pypi yet. clone it and:

```bash
pip install -e .
pip install -e ".[ollama]"   # if you want to hit local models
```

## a suite

```yaml
# examples/suite.yaml
cases:
  - input: "what is the capital of france? just the city."
    expected: "Paris"
    evaluator: contains
    options: { ignore_case: true }

  - input: "what is 2 + 2? reply with only the number."
    expected: "4"
    evaluator: exact
```

```bash
prompteval init suite.yaml           # scaffold one to start from
prompteval run suite.yaml --provider ollama:llama3.1
```

exit code is 0 if everything passed and 1 if anything failed, so it slots straight into ci.

## evaluators

- `exact` - string match after stripping whitespace (`ignore_case` option)
- `contains` - expected is a substring of the output
- `regex` - expected is a regex, searched in the output
- `similarity` - cosine over the provider's embeddings, `threshold` option
- `llm_judge` - a model grades the answer 1-5 against the reference, `rubric` / `threshold` options

## catching regressions

save a run as a baseline, then diff a later run against it:

```bash
prompteval run suite.yaml --provider ollama:llama3.1 --save-baseline base.json
# tweak a prompt...
prompteval diff base.json suite.yaml --provider ollama:llama3.1
```

`diff` exits non-zero when a case that used to pass now fails, which is the thing worth blocking a
merge on. `compare` runs one suite across several providers and prints a matrix.

## providers

- `mock` - deterministic, no network. this is what the tests run against.
- `ollama` - local models, needs ollama running and the model pulled (`ollama pull llama3.1`).
- `groq` - set `GROQ_API_KEY`, install the extra with `pip install -e ".[groq]"`.

latency and token numbers are rough - tokens are estimated as chars/4, not a real tokenizer. fine
for relative comparisons, don't read them as exact.
