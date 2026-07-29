from __future__ import annotations

from dataclasses import dataclass
from datetime import datetime, timezone
from typing import Dict, Iterable, List


class ValidationError(ValueError):
    """Raised when a collection violates a business rule."""


@dataclass(frozen=True)
class CollectionRecord:
    collection_id: str
    user_id: str
    route_id: str
    operator_id: str
    origin_weight_kg: float
    collected_at: datetime
    compost_batch_id: str
    status: str = "REGISTERED"


@dataclass(frozen=True)
class ReceptionResult:
    collection_id: str
    received_weight_kg: float
    difference_percent: float
    status: str


class TraceabilityService:
    MAX_WEIGHT_DIFFERENCE_PERCENT = 5.0

    def __init__(self) -> None:
        self._records: Dict[str, CollectionRecord] = {}
        self._receptions: Dict[str, ReceptionResult] = {}

    def register_collection(
        self,
        *,
        collection_id: str,
        user_id: str,
        route_id: str,
        operator_id: str,
        origin_weight_kg: float,
        compost_batch_id: str,
        collected_at: datetime | None = None,
    ) -> CollectionRecord:
        required = {
            "collection_id": collection_id,
            "user_id": user_id,
            "route_id": route_id,
            "operator_id": operator_id,
            "compost_batch_id": compost_batch_id,
        }
        missing = [name for name, value in required.items() if not str(value).strip()]
        if missing:
            raise ValidationError(f"Missing required fields: {', '.join(missing)}")
        if origin_weight_kg <= 0:
            raise ValidationError("origin_weight_kg must be greater than zero")
        if collection_id in self._records:
            raise ValidationError("collection_id already exists")

        record = CollectionRecord(
            collection_id=collection_id,
            user_id=user_id,
            route_id=route_id,
            operator_id=operator_id,
            origin_weight_kg=round(float(origin_weight_kg), 2),
            collected_at=collected_at or datetime.now(timezone.utc),
            compost_batch_id=compost_batch_id,
        )
        self._records[collection_id] = record
        return record

    def reconcile_reception(self, collection_id: str, received_weight_kg: float) -> ReceptionResult:
        if collection_id not in self._records:
            raise ValidationError("collection_id does not exist")
        if received_weight_kg <= 0:
            raise ValidationError("received_weight_kg must be greater than zero")

        origin = self._records[collection_id].origin_weight_kg
        difference = abs(received_weight_kg - origin) / origin * 100
        status = "ACCEPTED" if difference <= self.MAX_WEIGHT_DIFFERENCE_PERCENT else "INCIDENT_REQUIRED"
        result = ReceptionResult(
            collection_id=collection_id,
            received_weight_kg=round(float(received_weight_kg), 2),
            difference_percent=round(difference, 2),
            status=status,
        )
        self._receptions[collection_id] = result
        return result

    def trace_batch(self, compost_batch_id: str) -> List[dict]:
        chain: List[dict] = []
        for record in self._records.values():
            if record.compost_batch_id != compost_batch_id:
                continue
            reception = self._receptions.get(record.collection_id)
            chain.append(
                {
                    "collection_id": record.collection_id,
                    "user_id": record.user_id,
                    "route_id": record.route_id,
                    "operator_id": record.operator_id,
                    "origin_weight_kg": record.origin_weight_kg,
                    "received_weight_kg": reception.received_weight_kg if reception else None,
                    "difference_percent": reception.difference_percent if reception else None,
                    "reception_status": reception.status if reception else "PENDING",
                    "compost_batch_id": record.compost_batch_id,
                }
            )
        return sorted(chain, key=lambda item: item["collection_id"])
