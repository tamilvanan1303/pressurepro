from dataclasses import asdict

from fastapi import APIRouter

from app.domains import all_domains

router = APIRouter(prefix="/api")


@router.get("/health")
def health():
    return {"status": "ok"}


@router.get("/domains")
def domains():
    return [asdict(d) for d in all_domains()]
