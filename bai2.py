# Endpoint hiện tại trong source code là student
# khi gọi GET students lại bị lỗi 404 Not found vì trong code không khai báo route students nên FastAPI không nhận diện được đường dẫn này
# tên endpoint student chưa phù hợp với yêu cầu lấy danh sách sinh viên student là số ít thường dùng để lấy thông tin một sinh viên cụ thể trong khi yêu cầu là trả về toàn bộ danh sách nên phải dùng số nhiều students
# dòng return students[0] chưa đúng với yêu cầu nghiệp vụ vì chỉ trả về một sinh viên đầu tiên trong danh sách không phải toàn bộ danh sách
# API đúng theo yêu cầu khách hàng nên có đường dẫn là get\ student

from fastapi import FastAPI

app = FastAPI()

students = [
    {"id": 1, "name": "Nguyen Van A"},
    {"id": 2, "name": "Tran Thi B"},
    {"id": 3, "name": "Le Van C"}
]

@app.get("/students")
def get_students():
    return students