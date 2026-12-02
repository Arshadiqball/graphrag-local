# GraphRAG Local

A local GraphRAG example: entities become nodes, sentences become edges, and an answer walks that graph.

People look this up as `graphrag example github` when they want source code they can run, read, and change.

## Features

- Entities are Capitalized words you label.
- A sentence that mentions two entities links them.
- A question names an entity and returns its neighbors.
- An unknown entity is rejected.

## Quick start

```bash
python graphrag_local.py
python test_graphrag_local.py
```

## Example

```python
from graphrag_local import GraphRAG
g = GraphRAG()
g.add_sentence("Ada built the Engine.", ["Ada", "Engine"])
print(g.neighbors("Ada"))
```

## How it fits together

add_sentence() updates the graph. neighbors() lists what was linked. No hosted graph database is required.

## Limits

Entity detection is the capitalized words you pass in, not a neural NER model.

Python 3.11 or newer. The standard library is the only dependency. This repo does not contain API keys.

## License

MIT
