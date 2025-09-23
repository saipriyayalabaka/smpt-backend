from fastapi import APIRouter, HTTPException
from pydantic import BaseModel
import pyodbc
from database import get_connection

router = APIRouter()

# Pydantic model for request validation
class User(BaseModel):
    userId: str
    password: str
    fullName: str
    email: str
    contact: str
    department: str
    role: str

class LoginUser(BaseModel):
    userId : str 
    password : str

@router.post("/register")
def register_user(user: User):
    print(user)
    conn = get_connection()
    cursor = conn.cursor()

    try:
        cursor.execute(
            """
            INSERT INTO Users (userId, password, fullName, email, contact, department, role)
            VALUES (?, ?, ?, ?, ?, ?, ?)
            """,
            user.userId, user.password, user.fullName, user.email,
            user.contact, user.department, user.role
        )
        conn.commit()
    except Exception as e:
        raise HTTPException(status_code=400, detail=str(e))
    finally:
        cursor.close()
        conn.close()

    return {"message": "User registered successfully!"}


@router.post("/login")
def login_user(user : LoginUser):
    print(user)
    conn = get_connection()
    cursor = conn.cursor()
    cursor.execute("SELECT * FROM Users WHERE userId=? AND password=?", user.userId, user.password)
    result = cursor.fetchone()
    cursor.close()
    conn.close()

    if result:
        return {"message": "Login successful!", "userId": user.userId}
    else:
        raise HTTPException(status_code=401, detail="Invalid credentials")


# @router.get("/employee-details")
# def get_employees():
#     conn = get_connection()
#     cursor = conn.cursor()

#     # Explicitly select columns
#     cursor.execute("SELECT * FROM Users")
#     columns = [col[0] for col in cursor.description]  # Get column names
#     result = cursor.fetchall()

#     cursor.close()
#     conn.close()

#     if result:
#         # Convert tuples into list of dicts
#         users = [dict(zip(columns, row)) for row in result]
#         return {"message": "Employee details fetched successfully", "users": users}
#     else:
#         return {"message": "No employees found", "users": []}