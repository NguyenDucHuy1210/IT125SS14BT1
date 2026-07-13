from fastapi import APIRouter, Depends, HTTPException, status, Request
from sqlalchemy import text
from sqlalchemy.orm import Session
from my_fastapi_project.app.database import get_db
from my_fastapi_project.app.services.product import get_all_students, find_by_id, create_student, up_student, del_student
from my_fastapi_project.app.schemas.product import inforstudent, ResponseAPI


router = APIRouter(prefix="/products", tags=["Products"])
    
@router.get("/products",tags=["products"], status_code=status.HTTP_200_OK)
def get_database(db: Session = Depends(get_db)):
    db.execute(text("SELECT 1"))
    return {
        "message": "Đã kết nối thành công"
    }

@router.get("/students",tags=["Students"], status_code=status.HTTP_200_OK)
def get_students(request: Request, db: Session = Depends(get_db)):
    student = get_all_students(db)
    return ResponseAPI(
        statuscode=status.HTTP_200_OK,
        message="Đã lấy thành công",
        data=student,
        error=None,
        path= request.url.path,
    )

@router.get("/students/{student_id}",tags=["Students"], status_code=status.HTTP_200_OK)
def get_student_by_id(student_id: int, request : Request, db: Session = Depends(get_db)):
    student = find_by_id(student_id, db)
    if student is None:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail="Không tìm thấy id student"
        )
    return ResponseAPI(
        statuscode=status.HTTP_200_OK,
        message="Lấy thành công student",
        data=student,
        error=None,
        path= request.url.path
    )

@router.post   ("/students", tags=["Students"],status_code=status.HTTP_201_CREATED)
def add_student(student: inforstudent, request: Request, db: Session = Depends(get_db)):
    student = create_student(student.model_dump(), db)
    if student is None:
        raise HTTPException(
            status_code=status.HTTP_400_BAD_REQUEST,
            detail="Lỗi request không hợp lệ"
        )
    return ResponseAPI(
        statuscode=status.HTTP_200_OK,
        message="Lấy thành công student",
        data={

            "id":student.id,
            "name":student.name,
            "price":student.price
        },
        error=None,
        path= request.url.path
    )

@router.put("/students/{student_id}", tags=["Students"], status_code=status.HTTP_200_OK)
def update_student(
    request: Request,
    student_id: int,
    student: inforstudent,
    db: Session = Depends(get_db)
    
):
    updatestudent = up_student(student_id, student.model_dump(), db)
    if updatestudent is None:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail="Không tìm thấy ID sinh viên"
        )
    return ResponseAPI(
        statuscode=status.HTTP_200_OK,
        message="Đã chỉnh sửa thành công",
        data=updatestudent,
        error=None,
        path=request.url.path
    )

@router.delete("/students/{student_id}", tags=["Students"], status_code=status.HTTP_200_OK)
def delete_student(
    request: Request,
    student_id: int,
    db: Session = Depends(get_db)
):
    delstudent = del_student(student_id,  db)
    if delstudent is None:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail="Không tìm thấy ID sinh viên"
        )
    return ResponseAPI(
        statuscode=status.HTTP_200_OK,
        message="Đã xóa thành công",
        data=None,
        error=None,
        path=request.url.path
    )