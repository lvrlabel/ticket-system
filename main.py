from fastapi import FastAPI, Depends, HTTPException, Request, Form, status
from fastapi.responses import HTMLResponse, RedirectResponse
from fastapi.staticfiles import StaticFiles
from fastapi.templating import Jinja2Templates
from sqlalchemy import create_engine, Column, Integer, String, DateTime, Text, ForeignKey, Boolean
from sqlalchemy.orm import declarative_base, sessionmaker, Session, relationship
from datetime import datetime, timedelta
from typing import Optional, List
import os
from passlib.context import CryptContext
from jose import JWTError, jwt

# Settings
SECRET_KEY = "your-secret-key-change-this-in-production"
ALGORITHM = "HS256"
ACCESS_TOKEN_EXPIRE_MINUTES = 30

# Database setup
SQLALCHEMY_DATABASE_URL = "sqlite:///./tickets.db"
engine = create_engine(SQLALCHEMY_DATABASE_URL, connect_args={"check_same_thread": False})
SessionLocal = sessionmaker(autocommit=False, autoflush=False, bind=engine)
Base = declarative_base()

# Database models
class User(Base):
    __tablename__ = "users"
    
    id = Column(Integer, primary_key=True, index=True)
    username = Column(String, unique=True, index=True)
    email = Column(String, unique=True, index=True)
    hashed_password = Column(String)
    is_agent = Column(Boolean, default=False)
    created_at = Column(DateTime, default=datetime.utcnow)
    
    tickets_created = relationship("Ticket", foreign_keys="Ticket.creator_id", back_populates="creator")
    tickets_assigned = relationship("Ticket", foreign_keys="Ticket.assigned_to", back_populates="assignee")
    comments = relationship("Comment", back_populates="author")

class Ticket(Base):
    __tablename__ = "tickets"
    
    id = Column(Integer, primary_key=True, index=True)
    title = Column(String, index=True)
    description = Column(Text)
    status = Column(String, default="новый")  # новый, в работе, решен, закрыт
    priority = Column(String, default="средний")  # низкий, средний, высокий, критический
    creator_id = Column(Integer, ForeignKey("users.id"))
    assigned_to = Column(Integer, ForeignKey("users.id"), nullable=True)
    created_at = Column(DateTime, default=datetime.utcnow)
    updated_at = Column(DateTime, default=datetime.utcnow, onupdate=datetime.utcnow)
    
    creator = relationship("User", foreign_keys=[creator_id], back_populates="tickets_created")
    assignee = relationship("User", foreign_keys=[assigned_to], back_populates="tickets_assigned")
    comments = relationship("Comment", back_populates="ticket")

class Comment(Base):
    __tablename__ = "comments"
    
    id = Column(Integer, primary_key=True, index=True)
    content = Column(Text)
    ticket_id = Column(Integer, ForeignKey("tickets.id"))
    author_id = Column(Integer, ForeignKey("users.id"))
    created_at = Column(DateTime, default=datetime.utcnow)
    
    ticket = relationship("Ticket", back_populates="comments")
    author = relationship("User", back_populates="comments")

# Create tables
try:
    Base.metadata.create_all(bind=engine)
    print("✅ Database and tables created successfully")
except Exception as e:
    print(f"❌ Database creation error: {e}")

# Authentication setup
pwd_context = CryptContext(schemes=["bcrypt"], deprecated="auto")

def verify_password(plain_password, hashed_password):
    # Limit password length for bcrypt (72 bytes max)
    if len(plain_password.encode('utf-8')) > 72:
        plain_password = plain_password[:72]
    return pwd_context.verify(plain_password, hashed_password)

def get_password_hash(password):
    # FIXED: Limit password length for bcrypt
    # First limit by characters (safe)
    if len(password) > 20:
        password = password[:20]
    
    # Then check bytes for bcrypt
    password_bytes = password.encode('utf-8')
    if len(password_bytes) > 72:
        # Truncate by bytes and decode back
        password = password_bytes[:72].decode('utf-8', errors='ignore')
    
    return pwd_context.hash(password)

def create_access_token(data: dict, expires_delta: Optional[timedelta] = None):
    to_encode = data.copy()
    if expires_delta:
        expire = datetime.utcnow() + expires_delta
    else:
        expire = datetime.utcnow() + timedelta(minutes=15)
    to_encode.update({"exp": expire})
    encoded_jwt = jwt.encode(to_encode, SECRET_KEY, algorithm=ALGORITHM)
    return encoded_jwt

# Dependencies
def get_db():
    db = SessionLocal()
    try:
        yield db
    finally:
        db.close()

def get_current_user(request: Request, db: Session = Depends(get_db)):
    token = request.cookies.get("access_token")
    if not token:
        return None
    
    try:
        payload = jwt.decode(token, SECRET_KEY, algorithms=[ALGORITHM])
        username: str = payload.get("sub")
        if username is None:
            return None
    except JWTError:
        return None
    
    user = db.query(User).filter(User.username == username).first()
    return user

# FastAPI app initialization
app = FastAPI(title="Ticket System", description="Modern ticket management system")

# Static files and templates
os.makedirs("static", exist_ok=True)
app.mount("/static", StaticFiles(directory="static"), name="static")
templates = Jinja2Templates(directory="templates")

# Routes
@app.get("/", response_class=HTMLResponse)
async def home(request: Request, db: Session = Depends(get_db)):
    current_user = get_current_user(request, db)
    if not current_user:
        return RedirectResponse(url="/login", status_code=302)
    
    # Get tickets based on user role
    if current_user.is_agent:
        tickets = db.query(Ticket).all()
    else:
        tickets = db.query(Ticket).filter(Ticket.creator_id == current_user.id).all()
    
    return templates.TemplateResponse("index.html", {
        "request": request, 
        "user": current_user, 
        "tickets": tickets
    })

@app.get("/login", response_class=HTMLResponse)
async def login_page(request: Request):
    return templates.TemplateResponse("login.html", {"request": request})

@app.post("/login")
async def login(request: Request, username: str = Form(...), password: str = Form(...), db: Session = Depends(get_db)):
    user = db.query(User).filter(User.username == username).first()
    if not user or not verify_password(password, user.hashed_password):
        return templates.TemplateResponse("login.html", {
            "request": request, 
            "error": "Invalid username or password"
        })
    
    access_token_expires = timedelta(minutes=ACCESS_TOKEN_EXPIRE_MINUTES)
    access_token = create_access_token(
        data={"sub": user.username}, expires_delta=access_token_expires
    )
    
    response = RedirectResponse(url="/", status_code=302)
    response.set_cookie(key="access_token", value=access_token, httponly=True)
    return response

@app.get("/register", response_class=HTMLResponse)
async def register_page(request: Request):
    return templates.TemplateResponse("register.html", {"request": request})

@app.post("/register")
async def register(
    request: Request,
    username: str = Form(...),
    email: str = Form(...),
    password: str = Form(...),
    is_agent: bool = Form(False),
    db: Session = Depends(get_db)
):
    try:
        # Check if user exists
        existing_user = db.query(User).filter(User.username == username).first()
        if existing_user:
            return templates.TemplateResponse("register.html", {
                "request": request, 
                "error": "User with this username already exists"
            })
        
        existing_email = db.query(User).filter(User.email == email).first()
        if existing_email:
            return templates.TemplateResponse("register.html", {
                "request": request, 
                "error": "User with this email already exists"
            })
        
        # ENHANCED PASSWORD VALIDATION
        if len(password) > 20:
            return templates.TemplateResponse("register.html", {
                "request": request, 
                "error": "Password too long. Maximum length: 20 characters"
            })
        
        if len(password) < 6:
            return templates.TemplateResponse("register.html", {
                "request": request, 
                "error": "Password too short. Minimum length: 6 characters"
            })
        
        # Additional byte check
        if len(password.encode('utf-8')) > 72:
            return templates.TemplateResponse("register.html", {
                "request": request, 
                "error": "Password contains too many bytes. Use a simpler password"
            })
        
        # Create new user
        hashed_password = get_password_hash(password)
        user = User(
            username=username,
            email=email,
            hashed_password=hashed_password,
            is_agent=is_agent
        )
        db.add(user)
        db.commit()
        db.refresh(user)
        
        return RedirectResponse(url="/login", status_code=302)
        
    except Exception as e:
        db.rollback()
        print(f"Registration error: {e}")
        return templates.TemplateResponse("register.html", {
            "request": request, 
            "error": f"Error creating user: {str(e)}"
        })

@app.get("/logout")
async def logout():
    response = RedirectResponse(url="/login", status_code=302)
    response.delete_cookie(key="access_token")
    return response

@app.get("/create-ticket", response_class=HTMLResponse)
async def create_ticket_page(request: Request, db: Session = Depends(get_db)):
    current_user = get_current_user(request, db)
    if not current_user:
        return RedirectResponse(url="/login", status_code=302)
    
    agents = db.query(User).filter(User.is_agent == True).all()
    return templates.TemplateResponse("create_ticket.html", {
        "request": request, 
        "user": current_user,
        "agents": agents
    })

@app.post("/create-ticket")
async def create_ticket(
    request: Request,
    title: str = Form(...),
    description: str = Form(...),
    priority: str = Form(...),
    assigned_to: Optional[int] = Form(None),
    db: Session = Depends(get_db)
):
    current_user = get_current_user(request, db)
    if not current_user:
        return RedirectResponse(url="/login", status_code=302)
    
    ticket = Ticket(
        title=title,
        description=description,
        priority=priority,
        creator_id=current_user.id,
        assigned_to=assigned_to if assigned_to else None
    )
    db.add(ticket)
    db.commit()
    
    return RedirectResponse(url="/", status_code=302)

@app.get("/ticket/{ticket_id}", response_class=HTMLResponse)
async def view_ticket(request: Request, ticket_id: int, db: Session = Depends(get_db)):
    current_user = get_current_user(request, db)
    if not current_user:
        return RedirectResponse(url="/login", status_code=302)
    
    ticket = db.query(Ticket).filter(Ticket.id == ticket_id).first()
    if not ticket:
        raise HTTPException(status_code=404, detail="Ticket not found")
    
    # Check access rights
    if not current_user.is_agent and ticket.creator_id != current_user.id:
        raise HTTPException(status_code=403, detail="Access denied to this ticket")
    
    comments = db.query(Comment).filter(Comment.ticket_id == ticket_id).all()
    agents = db.query(User).filter(User.is_agent == True).all()
    
    return templates.TemplateResponse("ticket_detail.html", {
        "request": request,
        "user": current_user,
        "ticket": ticket,
        "comments": comments,
        "agents": agents
    })

@app.post("/ticket/{ticket_id}/comment")
async def add_comment(
    request: Request,
    ticket_id: int,
    content: str = Form(...),
    db: Session = Depends(get_db)
):
    current_user = get_current_user(request, db)
    if not current_user:
        return RedirectResponse(url="/login", status_code=302)
    
    ticket = db.query(Ticket).filter(Ticket.id == ticket_id).first()
    if not ticket:
        raise HTTPException(status_code=404, detail="Ticket not found")
    
    comment = Comment(
        content=content,
        ticket_id=ticket_id,
        author_id=current_user.id
    )
    db.add(comment)
    db.commit()
    
    return RedirectResponse(url=f"/ticket/{ticket_id}", status_code=302)

@app.post("/ticket/{ticket_id}/update")
async def update_ticket(
    request: Request,
    ticket_id: int,
    status: str = Form(...),
    priority: str = Form(...),
    assigned_to: Optional[int] = Form(None),
    db: Session = Depends(get_db)
):
    current_user = get_current_user(request, db)
    if not current_user:
        return RedirectResponse(url="/login", status_code=302)
    
    ticket = db.query(Ticket).filter(Ticket.id == ticket_id).first()
    if not ticket:
        raise HTTPException(status_code=404, detail="Ticket not found")
    
    # Only agents can update tickets
    if not current_user.is_agent:
        raise HTTPException(status_code=403, detail="No permission to update ticket")
    
    ticket.status = status
    ticket.priority = priority
    ticket.assigned_to = assigned_to if assigned_to else None
    ticket.updated_at = datetime.utcnow()
    
    db.commit()
    
    return RedirectResponse(url=f"/ticket/{ticket_id}", status_code=302)

if __name__ == "__main__":
    import uvicorn
    print("🚀 Starting Ticket System server...")
    print("📱 Open browser: http://localhost:8001")
    uvicorn.run(app, host="0.0.0.0", port=8001)