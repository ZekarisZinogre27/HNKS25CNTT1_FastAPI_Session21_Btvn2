import jwt
from datetime import datetime, timezone, timedelta

SECRET_KEY = "sonbelll"
ALO = "HS256"

def create_access_token(data: dict, expires_minutes: int = 30) -> str:
    expire = datetime.now(timezone.utc) + timedelta(minutes=expires_minutes)
    to_encode = data.copy()
    to_encode.update({"exp": expire})
    
    encode = jwt.encode(to_encode, key=SECRET_KEY, algorithm=ALO)
    return encode

def decode_access_token(token: str) -> dict:
    data = jwt.decode(jwt=token, key=SECRET_KEY, algorithms=[ALO])
    return data 
    
if __name__ ==  "__main__":
    token = create_access_token(
    data={
        "sub": "student01@gmail.com",
        "user_id": 1,
        "role": "student"
    },
    expires_minutes=30
    )

    print(token)
    print(decode_access_token(token))

"""
1.JwT gồm 3 phần: Header, Payload, và Signature

2.Payload của JWT có được mã hóa để che giấu dữ liệu không?
=> Không thể vì mặc định Payload của JWT không được mã hóa để bảo mật thông tin với lại với bất
cứ ai đều có thể dịch ngược lại để có thể đọc thông tin dễ ràng 

3.Signature có vai trò gì?
=> Signature đóng vai trò đảm bảo tính toàn vẹn và nguồn gốc hợp pháp của dữ liệu, chống giả mạo và
xác dình nguồn gốc chính

4.Điều gì xảy ra nếu người dùng tự sửa trường role trong Payload?
=> Lỗi sẽ không khớp chữ ký. Hệ thống sẽ từ chối và ngay lập tức nhận diện rằng token giả mạo, từ chối 
yêu cầu và trả về lỗi không hợp lệ.
"""