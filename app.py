from fastapi import FastAPI, Request
from fastapi.templating import Jinja2Templates
from fastapi.staticfiles import StaticFiles
from fastapi import Form
from fastapi.responses import RedirectResponse
from utils.excel_handler import (
    create_excel,
    save_comment,
    read_comments
)
create_excel()

app = FastAPI()

app.mount("/static", StaticFiles(directory="static"), name="static")

templates = Jinja2Templates(directory="templates")

@app.get("/")
def home(request: Request):

    discussions = read_comments()

    return templates.TemplateResponse(
        request=request,
        name="index.html",
        context={
            "discussions": discussions
        }
    )


@app.post("/submit")
def submit(
    name: str = Form(...),
    comment: str = Form(...)
):
    save_comment(name, comment)

    return RedirectResponse(url="/", status_code=303)