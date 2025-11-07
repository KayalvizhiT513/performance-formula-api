from fastapi import APIRouter, HTTPException
from app.models import ComputeRequest, ComputeResponse
from app.services import formulas

router = APIRouter()

@router.get("/formulas")
def list_formulas():
    return [
        {"name": "portfolio_return", "description": "Cumulative portfolio return"},
        {"name": "benchmark_return", "description": "Cumulative benchmark return"},
        {"name": "value_add", "description": "Portfolio outperformance vs benchmark"},
        {"name": "volatility", "description": "Annualized volatility of returns"},
        {"name": "sharpe_ratio", "description": "Excess return per unit of risk"},
        {"name": "tracking_error", "description": "Volatility of active returns"},
        {"name": "information_ratio", "description": "Active return per unit of tracking error"},
    ]

@router.post("/compute", response_model=ComputeResponse)
def compute_formula(request: ComputeRequest):
    try:
        fn = getattr(formulas, request.metric)
    except AttributeError:
        raise HTTPException(status_code=404, detail="Metric not implemented")

    try:
        result = fn(**request.inputs)
        print(f"Computed {request.metric} with result: {result}")
    except Exception as e:
        raise HTTPException(status_code=400, detail=str(e))

    return {"metric": request.metric, "value": result}

