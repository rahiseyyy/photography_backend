from fastapi import APIRouter

router = APIRouter(tags=["Pages"])

@router.get("/")
def home():
    return {"page": "Home"}

@router.get("/about")
def about():
    return {"page": "About"}

@router.get("/portfolio")
def portfolio():
    return {"page": "Portfolio"}

@router.get("/services")
def services():
    return {"page": "Services"}
