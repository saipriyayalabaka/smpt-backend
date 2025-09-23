from fastapi import APIRouter, HTTPException
from pydantic import BaseModel
import pyodbc
from database import get_connection

router = APIRouter()

# Pydantic model for material
class Material(BaseModel):
    id: int
    name: str
    type: str
    vendorName: str
    vendorContact: str
    expiryDate: str
    quantity: int


@router.get("/")
def get_materials():
    conn = get_connection()
    cursor = conn.cursor()
    cursor.execute("SELECT * FROM Materials")
    rows = cursor.fetchall()
    cursor.close()
    conn.close()

    materials = [
        {
            "id": row[0],
            "name": row[1],
            "type": row[2],
            "vendorName": row[3],
            "vendorContact": row[4],
            "expiryDate": row[5],
            "quantity": row[6],
            "createdAt" : row[7]
        }
        for row in rows
    ]
    return materials


@router.post("/")
def add_material(material: Material):
    conn = get_connection()
    cursor = conn.cursor()
    try:
        cursor.execute(
            """
            INSERT INTO Materials ( name, type, vendorName, vendorContact, expiryDate, quantity)
            VALUES (?, ?, ?, ?, ?, ?)
            """,
            material.name, material.type,
            material.vendorName, material.vendorContact,
            material.expiryDate, material.quantity
        )
        conn.commit()
    except Exception as e:
        raise HTTPException(status_code=400, detail=str(e.message))
    finally:
        cursor.close()
        conn.close()
    return {"message": "Material added successfully!"}


@router.put("/{material_id}/quantity")
def update_quantity(material_id: int, quantity: int):
    conn = get_connection()
    cursor = conn.cursor()
    cursor.execute("UPDATE Materials SET quantity=? WHERE id=?", quantity, material_id)
    conn.commit()
    cursor.close()
    conn.close()
    return {"message": f"Material {material_id} quantity updated to {quantity}"}
