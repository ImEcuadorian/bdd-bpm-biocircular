from src.traceability import TraceabilityService


def _registered_service() -> TraceabilityService:
    service = TraceabilityService()
    service.register_collection(
        collection_id="REC-2026-0100",
        user_id="USR-0200",
        route_id="RUTA-CENTRO-03",
        operator_id="OP-012",
        origin_weight_kg=20.0,
        compost_batch_id="COMP-2026-07-C",
    )
    return service


def test_process_gateway_accepts_reception_within_five_percent():
    service = _registered_service()

    result = service.reconcile_reception("REC-2026-0100", 19.2)

    assert result.difference_percent == 4.0
    assert result.status == "ACCEPTED"


def test_process_gateway_opens_incident_above_five_percent():
    service = _registered_service()

    result = service.reconcile_reception("REC-2026-0100", 18.0)

    assert result.difference_percent == 10.0
    assert result.status == "INCIDENT_REQUIRED"


def test_end_to_end_traceability_chain_contains_origin_route_and_reception():
    service = _registered_service()
    service.reconcile_reception("REC-2026-0100", 19.5)

    trace = service.trace_batch("COMP-2026-07-C")

    assert len(trace) == 1
    assert trace[0] == {
        "collection_id": "REC-2026-0100",
        "user_id": "USR-0200",
        "route_id": "RUTA-CENTRO-03",
        "operator_id": "OP-012",
        "origin_weight_kg": 20.0,
        "received_weight_kg": 19.5,
        "difference_percent": 2.5,
        "reception_status": "ACCEPTED",
        "compost_batch_id": "COMP-2026-07-C",
    }
