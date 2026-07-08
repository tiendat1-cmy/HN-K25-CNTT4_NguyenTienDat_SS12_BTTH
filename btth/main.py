from fastapi import FastAPI, Depends, HTTPException, status, Request
from database import get_db
from sqlalchemy.orm import Session
from sqlalchemy import text
from pydantic import BaseModel, Field
from datetime import datetime
from fastapi.responses import JSONResponse
from fastapi import Request
from fastapi.exceptions import RequestValidationError
from datetime import datetime
from schemas import CreateDocument
from services import (
    create_document_service,
    get_all_document_service,
    delete_document_service,
)

app = FastAPI()


def create_response(request, status_code, message, data=None, error=None):
    return {
        "statusCode": status_code,
        "message": message,
        "error": error,
        "data": data,
        "path": request.url.path,
        "timestamp": datetime.now().isoformat(),
    }


@app.get("/documents")
def get_all_document(request: Request, db: Session = Depends(get_db)):
    list_document = get_all_document_service(db)
    return create_response(
        request=request,
        status_code=200,
        message="Lấy danh sách thành công",
        data=list_document,
    )


@app.post("/documents", status_code=201)
def create_document(
    request: Request, new_document: CreateDocument, db: Session = Depends(get_db)
):
    new_document = create_document_service(
        db,
        new_document.title,
        new_document.subject,
        new_document.document_type,
        new_document.file_url,
    )
    return create_response(
        request=request,
        status_code=201,
        message="Thêm mới tài liệu học tập thành công",
        data=new_document,
    )


@app.delete("/documents/{document_id}")
def delete_document(
    document_id: int,
    request: Request,
    db: Session = Depends(get_db),
):

    delete_document_service(db, document_id)

    return create_response(
        request=request, status_code=200, message="Xóa tài liệu thành công", data=None
    )


@app.exception_handler(HTTPException)
async def http_exception_handler(request: Request, exc: HTTPException):
    return JSONResponse(
        status_code=exc.status_code,
        content=create_response(
            request=request,
            status_code=exc.status_code,
            message=exc.detail,
            error="Not Found" if exc.status_code == 404 else "Error",
            data=None,
        ),
    )


@app.exception_handler(RequestValidationError)
async def validation_exception_handler(request: Request, exc: RequestValidationError):

    return JSONResponse(
        status_code=422,
        content=create_response(
            request=request,
            status_code=422,
            message="Dữ liệu đầu vào không hợp lệ",
            error="Validation Error",
            data=None,
        ),
    )