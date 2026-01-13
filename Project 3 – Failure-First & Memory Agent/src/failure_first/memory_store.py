from __future__ import annotations
import json
from pathlib import Path
from typing import List,Optional

from .models import MemoryRecord

class MemoryStore:
    def __init__(self, json_path: str):
        self.json_path = Path(json_path)

    def load_all(self) -> List[MemoryRecord]:
        if not self.json_path.exists():
            return []
        
        data = json.loads(self.json_path.read_text(encoding = "utf-8"))
        records = data.get("records", [])
        return [MemoryRecord.model_validate(r) for r in records]
    

    def find_relevant(
        self,
        case_signature: str,
        category: Optional[str] = None,
        min_confidence: float = 0.0,
        limit: int = 10,
    ) -> List[MemoryRecord]:
        records = self.load_all()

        # 1) match exato por case_signature (prioridade)
        exact = [r for r in records if r.case_signature == case_signature]

        # 2) fallback por category (se pedido)
        cat = []
        if category:
            cat = [r for r in records if r.category == category and r.case_signature != case_signature]

        combined = exact + cat

        # Filtrar por confiança e ordenar por (confidence, usage_count)
        filtered = [r for r in combined if r.confidence >= min_confidence]
        filtered.sort(key=lambda r: (r.confidence, r.usage_count), reverse=True)

        return filtered[:limit]