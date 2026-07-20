from fastapi import FastAPI

from . import rules
from .config import load_config
from .decisions import decide
from .fixtures import seed_repository
from .models import ScoreResult, Transaction

app = FastAPI(title="sentinel")

_repo = seed_repository()
_config = load_config()


@app.get("/healthz")
def healthz():
    return {"status": "ok"}


@app.post("/score", response_model=ScoreResult)
def score_transaction(txn: Transaction):
    score, results = rules.run_pipeline(txn, _repo, _config)
    decision = decide(score, _config["thresholds"])
    _repo.record(txn)
    return ScoreResult(
        transaction_id=txn.transaction_id,
        score=score,
        decision=decision,
        signals=[r.name for r in results if r.fired],
    )
