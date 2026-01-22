# Command Matcher - TF-IDF Based

A simple console application that matches natural language queries to specific commands using TF-IDF (Term Frequency-Inverse Document Frequency) and cosine similarity.

## Features
- **No API keys required** - runs 100% offline
- **Pure Python implementation** - no external dependencies!
- **Fast and lightweight** - uses only standard library
- Fuzzy matching for natural language queries
- Confidence scores for matches

## Installation

No installation needed! Just Python 3.7+

```bash
# Optional: No dependencies required!
pip install -r requirements.txt
```

## Usage

### Interactive Mode

```bash
python command_matcher.py
```

Then type your queries like:
- "command to cancel the order"
- "how to show superpool"
- "list all sessions"
- "soft cancel order"

Type 'quit' or 'exit' to close the application.

### Testing

Run the test script to see various examples:

```bash
python test_matcher.py
```

## How It Works

1. **Training Data**: Commands are paired with multiple natural language descriptions in [commands_kb.py](commands_kb.py)
2. **TF-IDF Vectorization**: Converts text into numerical vectors based on term importance
3. **Cosine Similarity**: Finds the closest match between query and training examples
4. **Threshold**: Only returns matches above a confidence threshold (default: 0.2)

## Example Results

```
Query: "command to cancel the order with soft cancel mode"
✓ Match Found!
  Command:    order cancel <order_id> -soft
  Confidence: 100.00%
  
Query: "force cancel"
✓ Match Found!
  Command:    order cancel <order_id>
  Confidence: 84.47%
```

## Customization

Edit [commands_kb.py](commands_kb.py) to add your own commands and training phrases:

```python
COMMAND_KNOWLEDGE_BASE = {
    "your_command_here": [
        "description 1",
        "description 2",
        "alternative description",
    ],
}
```

The more training examples you add per command, the better the matching accuracy!
