# Coding Agent - Boot.dev Guided Project

A Python CLI tool that executes tasks based on natural language prompts using functional programming patterns with OpenRouter AI integration.

![Python](https://img.shields.io/badge/Python-3.13+-blue.svg)
![License](https://img.shields.io/badge/license-MIT-green.svg)
![Working Directory](./calculator)

## Quick Start - CLI Usage

This project is a **command-line interface (CLI) tool** that executes coding tasks based on natural language prompts using functional programming principles.

### Basic Command Syntax

```bash
python main.py "<your prompt here>" [--verbose]
```

Or if installed as a package:
```bash
python -m coding_agent "<your prompt here>" [--verbose]
```

### Command Line Arguments

| Argument | Description | Required | Default |
|----------|-------------|----------|--------|
| `<prompt>` | Natural language description of the task to execute | Yes | - |
| `--verbose` | Enable debug output and detailed logging | No | False |

### Examples

**Generate Python code:**
```bash
python main.py "Create a function that calculates fibonacci numbers"
```

**Refactor existing code with verbose output:**
```bash
python main.py "Refactor the calculator module for better readability" --verbose
```

**Debug and fix errors in code:**
```bash
python main.py "Fix all syntax errors in calc.py"
```

**Generate documentation:**
```bash
python main.py "Create a README file explaining how to use the calculator module"
```

**Perform web research (if tool is available):**
```bash
python main.py "Research best practices for Python async programming" --verbose
```

### Output Format

The CLI tool outputs results in a structured format:

1. **Task Summary** - What operation is being performed (from AI response)
2. **Execution Details** - Step-by-step actions taken (when verbose)
3. **Result** - Generated code or file paths created
4. **Recommendations** - Any follow-up suggestions from the AI

### Error Handling

The CLI provides clear error messages for:
- Invalid prompts
- Missing API keys (`OPENROUTER_API_KEY` in `.env`)
- File access errors
- Sandbox execution timeouts
- Maximum iterations reached (default: 20)

## About This Project

This project is a **boot.dev guided learning project** that demonstrates building an intelligent coding assistant using **functional programming patterns** with modern AI integration via OpenRouter.

### How It Works

The CLI tool uses an **AI-powered functional agent** that:

1. **Parses your prompt** - Uses LLM to understand natural language instructions
2. **Plans the execution** - Determines what function calls are needed from available tools
3. **Executes tool calls** - Calls functions like file operations, Python execution, etc.
4. **Collects results** - Gathers outputs from all tool calls
5. **Synthesizes response** - Generates Markdown response based on tool outputs
6. **Logs progress** (when verbose) - Shows function calls and intermediate results

### Available Tools

The agent has access to the following functional tools:

- **`get_files_info`** - List files and directories in working directory
- **`get_file_content`** - Read file contents from disk
- **`run_python_file`** - Execute Python code with sandboxed filesystem
- **`write_file`** - Create or overwrite files

### Working Directory

All file operations occur in the `./calculator` directory by default. This provides a sandboxed environment for safe code execution.

## Key Features

### Functional Programming Architecture
Unlike object-oriented approaches, this agent uses functional programming principles:
- **Pure function composition** - Each tool is a pure function with clear input/output
- **No state mutation** - All state changes are explicit through return values
- **Composable tools** - Tools can be easily extended or replaced
