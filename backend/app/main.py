from fastapi import FastAPI, Request
from fastapi.middleware.cors import CORSMiddleware
from fastapi.responses import HTMLResponse


from app.core.config import settings
from app.db.session import engine
from app.db.base import Base
from app.core.config import settings

from app.modules.auth.routes import auth_router
Base.metadata.create_all(bind=engine)

app = FastAPI()
app.add_middleware(
    CORSMiddleware,
    allow_origins=settings.CORS_ORIGINS,
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)


app.include_router(auth_router,tags=['Auth'],prefix='/auth')







@app.get("/", response_class=HTMLResponse)
def server_is_running(request: Request) -> HTMLResponse:
    port = request.url.port or (443 if request.url.scheme == "https" else 80)
    base_url = str(request.base_url).rstrip("/")

    svg_icon = """
    <svg xmlns="http://www.w3.org/2000/svg" width="48" height="48" viewBox="0 0 24 24" fill="none" stroke="#16a34a" stroke-width="2" stroke-linecap="round" stroke-linejoin="round">
      <circle cx="12" cy="12" r="10"/>
      <path d="M9 12l2 2 4-4"/>
    </svg>
    """

    html = f"""
    <!DOCTYPE html>
    <html lang="en">
    <head>
      <meta charset="UTF-8" />
      <meta name="viewport" content="width=device-width, initial-scale=1.0" />
      <title>{settings.APP_NAME}</title>
      <style>
        body {{
          font-family: system-ui, -apple-system, sans-serif;
          background: #0f172a;
          color: #e2e8f0;
          display: flex;
          align-items: center;
          justify-content: center;
          min-height: 100vh;
          margin: 0;
        }}
        .card {{
          background: #1e293b;
          padding: 2rem 2.5rem;
          border-radius: 12px;
          text-align: center;
          box-shadow: 0 10px 25px rgba(0, 0, 0, 0.3);
        }}
        .links {{
          display: flex;
          gap: 12px;
          justify-content: center;
          margin-top: 1.5rem;
        }}
        a {{
          color: #0f172a;
          background: #38bdf8;
          padding: 0.5rem 1rem;
          border-radius: 6px;
          text-decoration: none;
          font-weight: 600;
        }}
        a.secondary {{
          background: #334155;
          color: #e2e8f0;
        }}
      </style>
    </head>
    <body>
      <div class="card">
        {svg_icon}
        <h1>{settings.APP_NAME}</h1>
        <p>Server is running on port <strong>{port}</strong></p>
        <p>Environment: <strong>{settings.ENVIRONMENT}</strong></p>
        <div class="links">
          <a href="{base_url}/docs">Swagger UI (/docs)</a>
          <a class="secondary" href="{base_url}/redoc">ReDoc (/redoc)</a>
        </div>
      </div>
    </body>
    </html>
    """
    return HTMLResponse(content=html)