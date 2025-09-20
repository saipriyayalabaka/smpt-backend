from fastapi import FastAPI, HTTPException
from pydantic import BaseModel
from database import get_connection

app = FastAPI(title="SMPT Backend with SQL Server")

# ---------- MODELS ----------
class User(BaseModel):
    userId: str
    password: str
    fullName: str
    email: str
    contact: str
    department: str
    role: str


class UserLogin(BaseModel):
    userId : str
    password : str

class Material(BaseModel):
    id: int 
    name: str
    type: str
    vendorName: str
    vendorContact: str
    expiryDate: str
    quantity: int

# ---------- AUTH ROUTES ----------
@app.post("/api/auth/register")
def register(user: User):
    conn = get_connection()
    cursor = conn.cursor()

    # check if user exists
    cursor.execute("SELECT * FROM Users WHERE userId = ?", user.userId)
    if cursor.fetchone():
        raise HTTPException(status_code=400, detail="User already exists")

    cursor.execute("""
        INSERT INTO Users (userId, password, fullName, email, contact, department, role)
        VALUES (?, ?, ?, ?, ?, ?, ?)
    """, user.userId, user.password, user.fullName, user.email, user.contact, user.department, user.role)

    conn.commit()
    conn.close()
    return {"message": "User registered successfully"}

@app.post("/api/auth/login")
def login(user : UserLogin):
    conn = get_connection()
    cursor = conn.cursor()
    cursor.execute("SELECT * FROM Users WHERE userId = ? AND password = ?", user.userId, user.password)
    row = cursor.fetchone()
    conn.close()

    if not row:
        raise HTTPException(status_code=401, detail="Invalid credentials")
    return {"message": "Login successful", "userId": user.userId}

# ---------- MATERIAL ROUTES ----------
@app.get("/api/materials")
def get_materials():
    conn = get_connection()
    cursor = conn.cursor()
    cursor.execute("SELECT * FROM Materials")
    rows = cursor.fetchall()
    conn.close()

    return [
        {
            "id": row[0],
            "name": row[1],
            "type": row[2],
            "vendorName": row[3],
            "vendorContact": row[4],
            "expiryDate": row[5],
            "quantity": row[6]
        }
        for row in rows
    ]

@app.post("/api/materials")
def add_material(material: Material):
    conn = get_connection()
    cursor = conn.cursor()
    cursor.execute("""
        INSERT INTO Materials (name, type, vendorName, vendorContact, expiryDate, quantity)
        VALUES (?, ?, ?, ?, ?, ?)
    """, material.name, material.type, material.vendorName, material.vendorContact, material.expiryDate, material.quantity)
    conn.commit()
    conn.close()
    return {"message": "Material added"}

@app.patch("/api/materials/{id}/quantity")
def update_quantity(id: int, quantity: int):
    conn = get_connection()
    cursor = conn.cursor()
    cursor.execute("UPDATE Materials SET quantity = ? WHERE id = ?", quantity, id)
    conn.commit()
    conn.close()
    return {"message": "Quantity updated"}
