from fastapi import FastAPI, Query

app = FastAPI(title="DevSecOps Demo Service")


@app.get("/health")
def health() -> dict[str, str]:
    """Liveness endpoint used by tests and monitoring."""
    return {"status": "ok"}


@app.get("/vuln-demo")
def vuln_demo(name: str = Query(..., min_length=1, 
max_length=50)) -> dict[str, str]:
    """
    Demo endpoint to illustrate how SAST tools 
    surface unsafe patterns.
    In a real scenario this could hold both safe 
    and intentionally unsafe flows.
    """
    return {"hello": name}


@app.get("/")
def root() -> dict[str, str]:
    return {"message": "DevSecOps demo service is running"}
