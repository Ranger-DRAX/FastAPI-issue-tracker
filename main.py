# main.py
from fastapi import FastAPI
from app.routes.issues import router as issues_router
from app.routes.items import router as items_router
from app.middleware.timer import timing_middleware
from fastapi.middleware.cors import CORSMiddleware

app = FastAPI()

# items= [
#     {"id": 1, "name": "Item 1", "description": "This is item 1"},
#     {"id": 2, "name": "Item 2", "description": "This is item 2"},
#     {"id": 3, "name": "Item 3", "description": "This is item 3"}
# ]

app.middleware("http")(timing_middleware)

app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_methods=["*"],
    allow_headers=["*"],
)

app.include_router(issues_router)
app.include_router(items_router)


# @app.get("/")
# async def root():
#     return {"message": "Hello World"}
# @app.get("/health")
# def health_check(): return {"Status":"OK!"}

# @app.get("/items")
# def get_items():
#     return items

# @app.get("/items/{item_id}")
# def get_item(item_id: int):
#     for x in items:
#         if x["id"] == item_id:
#             return x
#         else:
#             return {"message": "Item not found"}
        

# @app.post("/items")
# def create_item(item: dict):
#     items.append(item)
#     return item