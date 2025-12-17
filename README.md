# Hệ thống Quản lý Nhân viên (HRM System)

Hệ thống quản lý nhân viên hoàn chỉnh với FastAPI (Python) backend, React frontend và MongoDB database.

## Tính năng chính

### 🔐 Xác thực & Phân quyền
- Đăng nhập với JWT authentication
- Phân quyền Admin / User
- Tài khoản mặc định:
  - Email: `admin@hrm.com`
  - Mật khẩu: `admin123`

### 👥 Quản lý Nhân viên
- ✅ Thêm, sửa, xóa nhân viên
- ✅ Xem thông tin chi tiết
- ✅ Tìm kiếm và lọc (theo tên, email, phòng ban, trạng thái)
- ✅ Sắp xếp danh sách
- ✅ Phân trang
- ✅ Upload avatar nhân viên
- ✅ Xuất dữ liệu CSV

### 🏢 Quản lý Phòng ban
- ✅ CRUD phòng ban
- ✅ Gán nhân viên vào phòng ban

### ⏰ Chấm công
- ✅ Check-in / Check-out đơn giản
- ✅ Tính toán giờ làm việc tự động
- ✅ Lịch sử chấm công
- ✅ Xuất báo cáo CSV

### 📊 Dashboard
- ✅ Thống kê tổng quan (tổng nhân viên, phòng ban, chấm công hôm nay)
- ✅ Biểu đồ phân bố nhân viên theo phòng ban
- ✅ Biểu đồ trạng thái nhân viên
- ✅ Danh sách nhân viên mới nhất

### 📝 Nhật ký hoạt động
- ✅ Ghi lại tất cả hoạt động của người dùng
- ✅ Chi tiết hành động và thời gian

## Tech Stack

### Backend
- **Framework**: FastAPI (Python 3.11)
- **Database**: MongoDB with Motor (async driver)
- **Authentication**: JWT (python-jose)
- **Password Hashing**: bcrypt
- **File Upload**: python-multipart
- **CSV Export**: Built-in csv module

### Frontend
- **Framework**: React 19
- **Routing**: React Router v7
- **Styling**: Tailwind CSS
- **UI Components**: Shadcn UI (Radix UI)
- **Charts**: Recharts
- **HTTP Client**: Axios
- **Notifications**: Sonner
- **Icons**: Lucide React

## Hướng dẫn chạy dự án

### Truy cập ứng dụng

- Frontend: https://teamhub-64.preview.emergentagent.com
- Backend API: https://teamhub-64.preview.emergentagent.com/api
- Backend Docs: https://teamhub-64.preview.emergentagent.com/api/docs

### Tài khoản mặc định

- **Email**: admin@hrm.com
- **Mật khẩu**: admin123

### Khởi động lại services

```bash
sudo supervisorctl restart backend frontend
```

### Kiểm tra status

```bash
sudo supervisorctl status
```

### Xem logs

Backend:
```bash
tail -f /var/log/supervisor/backend.*.log
```

Frontend:
```bash
tail -f /var/log/supervisor/frontend.*.log
```

## Cấu trúc thư mục

```
/app/
├── backend/          # FastAPI backend
├── frontend/         # React frontend
└── README.md        # This file
```

Xem chi tiết API endpoints và documentation tại: https://teamhub-64.preview.emergentagent.com/api/docs
