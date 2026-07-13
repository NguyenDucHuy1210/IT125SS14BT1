from sqlalchemy.orm import Session
from my_fastapi_project.app.modal.product import tablestudent
from my_fastapi_project.app.modal.product import tablestudent
from sqlalchemy.orm import Session
from fastapi import Depends, Request, HTTPException, status
from my_fastapi_project.app.database import get_db


def create_student(item:dict, db: Session):
    new_student = tablestudent(
        name = item["name"],
        price = item["price"]
    )
    db.add(new_student)
    db.commit()
    db.refresh(new_student)
    return new_student


def get_all_students(db: Session  = Depends(get_db)):
    return db.query(tablestudent).all()

def find_by_id(student_id:int, db: Session):
    return db.query(tablestudent).filter(tablestudent.id == student_id).first()

def up_student(student_id: int, student: dict, db: Session):
    student_update = db.query(tablestudent).filter(tablestudent.id == student_id).filter()

    if student_update is None:
        return None
    student_update.name = student["name"]
    student_update.price = student["price"]
    db.commit()
    db.refresh(student_update)
    return student_update

def del_student(student_id:int, db: Session):
    student_delete = db.query(tablestudent).filter(tablestudent.id == student_id).filter()

    if student_delete is None:
        return None
    db.delete(student_delete)
    db.commit()
    return student_delete
