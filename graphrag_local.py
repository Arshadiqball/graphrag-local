"""A small entity graph you can question."""
from __future__ import annotations

class GraphRAG:
    def __init__(self) -> None:
        self.links: dict[str, set[str]] = {}
        self.evidence: list[str] = []
    def add_sentence(self, sentence: str, entities: list[str]) -> None:
        text = sentence.strip()
        names = []
        for entity in entities:
            name = entity.strip()
            if not name or name not in text:
                raise ValueError("entity must appear in the sentence")
            names.append(name)
        if len(names) < 2:
            raise ValueError("two entities required")
        self.evidence.append(text)
        for name in names:
            self.links.setdefault(name, set())
        for left in names:
            for right in names:
                if left != right:
                    self.links[left].add(right)
    def neighbors(self, entity: str) -> dict:
        if entity not in self.links:
            raise KeyError("unknown entity")
        related = sorted(self.links[entity])
        notes = [line for line in self.evidence if entity in line]
        return {"entity": entity, "neighbors": related, "notes": notes}

def main() -> None:
    graph = GraphRAG()
    graph.add_sentence("Ada built the Engine.", ["Ada", "Engine"])
    print(graph.neighbors("Ada"))

if __name__ == "__main__":
    main()
