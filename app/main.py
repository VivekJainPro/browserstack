from fastapi import FastAPI, HTTPException
from app.models.schema import NavigateRequest
from app.services.browser_manager import BrowserManager

app = FastAPI(title="Machine coding round")

browser_manager = BrowserManager()

@app.post("/session/start")
async def start_session(request : NavigateRequest):
    session_id = browser_manager.start_browser(request)
    return {"session_id" : session_id}

@app.delete("/session/{session_id}")
async def kill_session(session_id: str):
    sucess = browser_manager.kill_browser(session_id)
    if not sucess:
        raise HTTPException(status_code=404, detail= "session not found to delete")
    return {"status" : "killed"}

@app.post("/browser/cleanup")
async def cleanup(session_id:str):
    await browser_manager.cleanup(session_id)
    return {"status": "cleaned up ", "session_id": session_id}

@app.get("/browser/url")
async def getURL(session_id:str):
    url = await browser_manager.getURL(session_id)
    return {"url": url}
