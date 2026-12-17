import fastapi

api = fastapi.FastAPI()
POSTS: list[dict] = [
    {"name": "aruna", "age": 25, "email": "aruna@gmail.com"},
    {"name": "sunitha", "age": 29, "email": "sunitha@gmail.com"},
]


@api.get("/")
def apiresult():
    return {"message": "hello world!!"}


@api.get("/listofdata")
def retrievelist():
    return POSTS


@api.get(
    "/responsecode",
    response_class=fastapi.responses.HTMLResponse,
    include_in_schema=False,
)
def resut():
    return f"<h1>{POSTS[0]['name']}</h1>"
