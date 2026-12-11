from fastapi import FastAPI, Query , HTTPException
from models import MenuItems, MenuResponse
from data import restrauntMenu
import uvicorn

app = FastAPI(
    title="Restaurant-Menu",
    description="Read Only Menu API for Restaurants",
    redoc_url="/redocs",
    docs_url="/docs"
)

@app.get("/")
def home():
    return {"Message": "Welcome to Restaurant API"}


@app.get("/menu", response_model=MenuResponse)
def getMenu(
    category: str | None = Query(
        None,
        description="Filter by Tea, Coffee, North Indian, Chinese, Starter, Main Course, Biryani, Fast Food, Dessert, Beverages, Punjabi Special"
    )
):
    if category:
        filtered = [
            item for item in restrauntMenu
            if item["category"].lower() == category.lower()
        ]

        if not filtered:
            raise HTTPException(status_code=404 , detail=f"No items found in category {category}")

        return MenuResponse(
            status="Success",
            count=len(filtered),
            items=filtered
        )

    return MenuResponse(
        status="Success",
        count=len(restrauntMenu),
        items=restrauntMenu
    )

@app.get("/menu/{menu_id}" , response_model=MenuItems)
def getItem(menu_id : int):
    for item in restrauntMenu:
        if (item["id"] == menu_id):
            return item

    raise HTTPException(status_code=404 , detail=f"No item with id {menu_id}")

if __name__ == "__main__":
    uvicorn.run(app, host="0.0.0.0", port=8000)
