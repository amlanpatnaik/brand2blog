from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware
from app.core.config import settings
from app.api.routes import health, extract, architect, writer, agent

app = FastAPI(
    title="Brand2Blog API",
    description="LangChain + LangGraph powered brand-to-blog pipeline with agentic quality loop",
    version="2.0.0",
)

app.add_middleware(
    CORSMiddleware,
    allow_origins=settings.allowed_origins_list(),
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

app.include_router(health.router, prefix="/api", tags=["health"])
app.include_router(extract.router, prefix="/api", tags=["extract"])
app.include_router(architect.router, prefix="/api", tags=["architect"])
app.include_router(writer.router, prefix="/api", tags=["writer"])
app.include_router(agent.router, prefix="/api", tags=["agent"])


if __name__ == "__main__":
    import uvicorn
    uvicorn.run("app.main:app", host="0.0.0.0", port=8000, reload=True)
