from fastapi import FastAPI, Depends, HTTPException
from sqlalchemy.orm import Session
from database import get_db, Base
from sqlalchemy import text


app = FastAPI(
    docs_url="/",
    title="Demo Connection Database"
)
# DÙng để khai báo yêu cầu python gửi yêu cầu tới dtb và tạo bảng
Base.metadata.create_all(bind = engine)

@app.get("/test-connections")
def test_connections(db: Session = Depends(get_db)):
    try:
        db.execute(text('SELECT 1'))
        return {
            "message": "Kết nối thành công!"
        }
    except Exception as e:
        raise HTTPException(status_code=404, detail=f"Lỗi không kết nối được {str(e)}")