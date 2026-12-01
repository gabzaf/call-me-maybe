# Concepts

Short definitions of the terms used in [README.md](README.md) and [DEV.md](DEV.md).

## The model

### LLM

Large Language Model: an AI trained on lots of text to predict what comes next. Chat assistants are LLMs.

### Qwen3

A family of open LLMs made by Alibaba. This project uses its smallest version.

[Official site](https://qwenlm.github.io/) · [Qwen3-0.6B model page](https://huggingface.co/Qwen/Qwen3-0.6B)

### Parameters

The numbers inside a model that it learned during training. **0.6B** means 0.6 billion. Fewer parameters make a model faster and lighter, but less reliable.

### Hugging Face

A website and set of Python libraries for sharing and running AI models. The project downloads Qwen3 from there.

[Official site](https://huggingface.co/)

### Causal LM

A model that writes text left to right, one token at a time, each based on what came before. Qwen3 is one.

## Text and tokens

### Token

The unit a model reads and writes. Often a piece of a word, not a full word or a single letter: `"function"` might be `"func"` + `"tion"`.

### BPE

Byte Pair Encoding: the method that splits text into tokens. It merges frequent letter pairs into bigger pieces ("subwords"). One token can mix symbols and letters, like `":"` or `{"`.

### Tokenizer

The tool that turns text into tokens (encode) and back (decode). The **vocabulary** is the full list of tokens the model knows, about 150,000 for Qwen3.

## Generation

### Prompt

The text given to the model. Here: the user's question plus the list of available functions.

### Logits

A score for every token in the vocabulary, given by the model at each step. Higher score = the model thinks that token should come next.

### Masking

Setting a token's score to `-inf` (minus infinity) so it can never be picked. Used to block tokens that would break the format.

### Greedy argmax

Always picking the token with the highest score. Simple and predictable: the same input always gives the same output.

### Constrained decoding

Masking every invalid token before each pick, so the model can only produce output that follows the rules. Full algorithm in [DEV.md](DEV.md#constrained-decoding).

### Grammar

The rules that say which text is valid at each point, for example "after `{` must come `"name"`". Constrained decoding follows it.

## Output

### JSON

A text format for structured data: `{"key": "value"}`. Any programming language can read it, so another program can take the model's output and run the function safely. That is why this project outputs JSON.

### Schema

The description of what valid data looks like: which keys exist and what type each value has. Here, `functions_definition.json` is the schema for each function.

### Hallucination

When a model makes something up. A **hallucinated key** is a field that doesn't exist in the schema, like `"num1"` instead of `"a"`.

## Tool calling

### Function calling

An LLM choosing a function and its arguments instead of answering directly. Also called **tool calling**. See the five steps in [README.md](README.md#how-tool-calling-works).

### Agent

An AI system that uses tools in a loop to complete tasks. Function calling is what makes it possible.

## Tooling

### TOML

A format for config files, like JSON or YAML but easier to read and write. It has three building blocks:

```toml
# comments start with #
key = "value"          # strings, numbers, booleans, lists...

[section]              # a "table": groups the keys below it
other_key = true
```

### pyproject.toml

The file that describes a Python project: name, Python version, dependencies. `uv`, `pip`, `mypy` and `flake8` plugins all read it. The name is fixed by a Python standard, so tools only look for exactly `pyproject.toml`.

### Dependencies vs dependency groups

Two lists in `pyproject.toml`, split by who needs the package:

- `dependencies`: what the program needs to **run**. Anyone who runs the project gets them. Here: `pydantic`, `numpy`, `llm-sdk`.
- `[dependency-groups]`: extra tools only the **developer** needs. The program never imports them. Here: `flake8` and `mypy` in a `dev` group.

`uv sync` installs both by default.

### Build backend

The tool that turns the project's source code into an installable package. `pyproject.toml` names it in `[build-system]`. This project uses **hatchling**.

### Wheel

The installable package format for Python (a `.whl` file). The build backend produces it, and `uv` installs it.

### Array of tables

TOML syntax for a list of sections: `[[name]]` with double brackets. Each `[[name]]` block adds one item to the list. Single brackets `[name]` define only one section.

### uv.lock

A file `uv` generates with the exact version of every installed package, so every machine installs the same ones. Never edited by hand.

`uv lock`, `uv sync`, `uv run`, `uv add` and `uv remove` all write it when it's missing or out of date with `pyproject.toml`. Here it was created by the first `uv run python -m src`, which locks, syncs `.venv` and then runs the command.

[uv: Locking and syncing](https://docs.astral.sh/uv/concepts/projects/sync/) · [The lockfile](https://docs.astral.sh/uv/concepts/projects/layout/#the-lockfile)

### pip

Python's default tool to install packages.

### uv

A faster replacement for pip. It also creates the virtual environment (`.venv/`) and writes `uv.lock`.

[Official site](https://docs.astral.sh/uv/)

### mypy

Checks type hints without running the code, for example passing a `str` where an `int` is expected.

### flake8

Checks code style (PEP 8): line length, unused imports, spacing.

## Python

### `from __future__ import annotations`

Stores type hints as strings instead of evaluating them when the `def` or `class` runs. A class can then refer to itself in its own hints without quotes (`def add(self, child: Node) -> Node`). It must be the first statement in the file and applies only to that file. Pydantic still resolves the strings, as long as each type is importable at module level. Python 3.14 makes hints lazy by default, so the import is no longer needed there.

[Python docs](https://docs.python.org/3/library/__future__.html) · [PEP 563](https://peps.python.org/pep-0563/) · [PEP 649](https://peps.python.org/pep-0649/) · [Pydantic: forward annotations](https://docs.pydantic.dev/latest/concepts/forward_annotations/)

### `Callable`

The type hint for anything you can call: a function, a lambda, a method. Argument types go in a list, then the return type: `Callable[[int, str], bool]`. `Callable[..., float]` accepts any arguments. Import it from `collections.abc`; `typing.Callable` is a deprecated alias since Python 3.9. For keyword-only or optional arguments, use a `Protocol` with `__call__` instead.

[Python docs](https://docs.python.org/3/library/collections.abc.html#collections.abc.Callable) · [Annotating callables](https://docs.python.org/3/library/typing.html#annotating-callable-objects) · [mypy: Callable types](https://mypy.readthedocs.io/en/stable/kinds_of_types.html#callable-types-and-lambdas)

### `argparse`

The standard library module for command-line flags. Each `add_argument("--input", default=...)` declares one flag; `parse_args()` reads them from the command line and returns an `argparse.Namespace`, an object with one attribute per flag (`args.input`). Dashes in flag names become underscores. `--help` and error messages for bad flags come for free. mypy types every attribute as `Any`, so typos like `args.inptu` aren't caught.

[Python docs](https://docs.python.org/3/library/argparse.html) · [Tutorial](https://docs.python.org/3/howto/argparse.html)
