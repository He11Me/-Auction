from fastapi import FastAPI
from fastapi.responses import HTMLResponse
from app.api import users, auctions, bids, reviews
from app.db.database import SessionLocal
from app.crud.user import create_user
from app.crud.auction import create_auction
from app.crud.bid import create_bid
from app.schemas.user import UserCreate
from app.schemas.auction import AuctionCreate
from app.schemas.bid import BidCreate
from app.db.database import Base, engine
from app.models.user import User
#from app.models.auction import Auction
from pathlib import Path
from fastapi.staticfiles import StaticFiles
from fastapi.templating import Jinja2Templates
from sqlalchemy.orm import Session
from app.crud.auction import get_all_auctions
from app.models.user import User as DBUser
from app.models.auction import Auction
from app.schemas.auction import AuctionCreate
from app.schemas.bid import BidCreate

# Создание всех таблиц
Base.metadata.create_all(bind=engine)

app = FastAPI()

app.mount("/static", StaticFiles(directory="app/static"), name="static")

# Настройка шаблонов Jinja2
templates = Jinja2Templates(directory="app/templates")

# Маршрут для рендера index.html
#@app.get("/", response_class=HTMLResponse)
#async def read_root():
#    index_path = Path("app/templates/index.html")
#    if index_path.exists():
#        return index_path.read_text(encoding="utf-8")
#    return HTMLResponse(content="<h1>Index file not found</h1>", status_code=404)

# Функция для загрузки HTML-файлов
def load_html(file_name: str) -> HTMLResponse:
    file_path = Path(f"app/templates/{file_name}")
    if file_path.exists():
        return HTMLResponse(content=file_path.read_text(encoding="utf-8"))
    return HTMLResponse(content="<h1>Page not found</h1>", status_code=404)

# Главная страница
@app.get("/", response_class=HTMLResponse)
async def read_home():
    return load_html("index.html")

#Главное меню
@app.get("/", response_class=HTMLResponse)
async def read_home(request: Request, db: Session = Depends(get_db)):
    auctions = get_all_auctions(db)
    return templates.TemplateResponse("main_menu.html", {"request": request, "auctions": auctions})

# Страница для создания нового аукциона
@app.get("/create_auction/", response_class=HTMLResponse)
async def create_auction_page(request: Request):
    return templates.TemplateResponse("create_auction.html", {"request": request})

@app.post("/create_auction/")
async def create_new_auction(auction: AuctionCreate, db: Session = Depends(get_db)):
    return create_auction(db, auction)

# Страница для создания ставки
@app.get("/create_bid/{auction_id}", response_class=HTMLResponse)
async def create_bid_page(request: Request, auction_id: int):
    return templates.TemplateResponse("create_bid.html", {"request": request, "auction_id": auction_id})

@app.post("/create_bid/{auction_id}")
async def create_new_bid(auction_id: int, bid: BidCreate, db: Session = Depends(get_db)):
    return create_bid(db, bid, auction_id)

# Логика для выхода (удаление сессии)
@app.get("/logout/")
async def logout():
    # Логика выхода из аккаунта (например, удаление токена сессии или куки)
    return RedirectResponse(url="/")

# Страница логина
@app.get("/login", response_class=HTMLResponse)
async def read_login():
    return load_html("login.html")

# Страница регистрации
@app.get("/register", response_class=HTMLResponse)
async def read_register():
    return load_html("register.html")


# Подключаем маршруты
app.include_router(users.router)
app.include_router(auctions.router)
app.include_router(bids.router)
app.include_router(reviews.router)

# Функция для создания тестовых данных
def init_db():
    db = SessionLocal()
    
    # Тестовые пользователи
    user_data = [
        UserCreate(username="user1", email="user1@example.com", password="password"),
        UserCreate(username="user2", email="user2@example.com", password="password")
    ]
    
    # Создаем пользователей
    for user in user_data:
        # Проверка, существует ли пользователь с таким username
        existing_user = db.query(User).filter(User.username == user.username).first()
        if not existing_user:
            create_user(db, user)

    # Тестовые аукционы
    auction_data = [
        AuctionCreate(title="Auction 1", description="First auction", starting_price=100.0, user_id=1),
        AuctionCreate(title="Auction 2", description="Second auction", starting_price=150.0, user_id=2)
    ]
    
    # Создаем аукционы
    for i, auction in enumerate(auction_data, start=1):
        create_auction(db, auction, owner_id=i)

    # Тестовые ставки
    bid_data = [
        BidCreate(amount=120.0),  # Создаем объект для ставки
        BidCreate(amount=160.0)
    ]
    
    # Создаем ставки, передавая user_id и auction_id отдельно
    for i, bid in enumerate(bid_data, start=1):
        create_bid(db, bid, user_id=i, auction_id=i)

    db.commit()

# Инициализация базы данных
init_db()
