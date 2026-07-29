import pytest

from src.traceability import TraceabilityService, ValidationError


def test_scenario_successful_collection_registration():
    service = TraceabilityService()

    record = service.register_collection(
        collection_id="REC-2026-0001",
        user_id="USR-0150",
        route_id="RUTA-NORTE-01",
        operator_id="OP-007",
        origin_weight_kg=18.5,
        compost_batch_id="COMP-2026-07-A",
    )

    assert record.collection_id == "REC-2026-0001"
    assert record.status == "REGISTERED"
    assert record.origin_weight_kg == 18.5


def test_scenario_rejects_collection_without_positive_weight():
    service = TraceabilityService()

    with pytest.raises(ValidationError, match="greater than zero"):
        service.register_collection(
            collection_id="REC-2026-0002",
            user_id="USR-0151",
            route_id="RUTA-NORTE-01",
            operator_id="OP-007",
            origin_weight_kg=0,
            compost_batch_id="COMP-2026-07-A",
        )


def test_scenario_rejects_duplicate_collection_identifier():
    service = TraceabilityService()
    payload = dict(
        collection_id="REC-2026-0003",
        user_id="USR-0152",
        route_id="RUTA-SUR-02",
        operator_id="OP-010",
        origin_weight_kg=9.8,
        compost_batch_id="COMP-2026-07-B",
    )
    service.register_collection(**payload)

    with pytest.raises(ValidationError, match="already exists"):
        service.register_collection(**payload)
