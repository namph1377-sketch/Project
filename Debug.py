import re
from datetime import datetime
from tkinter import messagebox
import base64
import json
import cv2

class Debug:
    def read_image_base64(path):
        try:
            with open(path, "rb") as f:
                encoded = base64.b64encode(f.read()).decode("utf-8")
                return encoded
        except FileNotFoundError:
            messagebox.showerror("Lỗi đọc ảnh", "File không tồn tại.")
        except PermissionError:
            messagebox.showerror("Lỗi đọc ảnh", "Không có quyền truy cập file.")
        except IsADirectoryError:
            messagebox.showerror("Lỗi đọc ảnh", "Đường dẫn là thư mục, không phải file ảnh.")
        except Exception as e:
            messagebox.showerror("Lỗi đọc ảnh", f"Lỗi không xác định: {str(e)}")
        return None

    @staticmethod
    def is_blurry(image_path, threshold=100.0):
        image = cv2.imread(image_path, cv2.IMREAD_GRAYSCALE)
        if image is None:
            messagebox.showerror("Lỗi ảnh", f"❌ Không đọc được ảnh:\n{image_path}")
            return True  # coi như mờ để bắt chọn lại

        laplacian_var = cv2.Laplacian(image, cv2.CV_64F).var()

        if laplacian_var < threshold:
            messagebox.showwarning("Ảnh mờ", f"⚠️ Ảnh có thể bị mờ.\nĐộ nét: {laplacian_var:.2f} < ngưỡng {threshold}")
            return True
        return False

    def export_to_json_file(data, filepath):
        try:
            with open(filepath, "w", encoding="utf-8") as f:
                json.dump(data, f, ensure_ascii=False, indent=4)
            return True
        except Exception as e:
            messagebox.showerror("Lỗi xuất file", f"Không thể ghi file: {str(e)}")
            return False

    @staticmethod
    def debug_phone(phone: str, field_name: str = "SDT") -> tuple[bool, str | None]:
        if not phone.strip():
            return True, None  # Không có cũng được
        
        # Đổi +84 thành 0
        phone = re.sub(r'^\+84', '0', phone)
        # Loại bỏ ký tự không phải số
        phone = re.sub(r'[^0-9]', '', phone)
        return True, phone
        
    @staticmethod
    def debug_id(id_text: str):
        if not id_text.strip().isdigit():
            return None
        else:
            return id_text

    @staticmethod
    def debug_date(date_text: str, field_name: str = "Ngày") -> tuple[bool, str | None]:
        if not date_text.strip():
            return True, None

        # Mẫu regex để tìm và thay thế các ký tự phân cách ngày tháng
        # '[/.-]' sẽ khớp với các ký tự /, -, hoặc .
        # '\1' trong re.sub() là nhóm bắt được đầu tiên trong regex, chính là ngày hoặc năm
        # '\2' là tháng
        # '\3' là năm hoặc ngày
        date_regex_dd_mm_yyyy = re.compile(r'(\d{1,2})[/.-](\d{1,2})[/.-](\d{4})')
        date_regex_yyyy_mm_dd = re.compile(r'(\d{4})[/.-](\d{1,2})[/.-](\d{1,2})')
        
        # Thử với định dạng DD-MM-YYYY
   
        match_dd_mm_yyyy = date_regex_dd_mm_yyyy.search(date_text)
        if match_dd_mm_yyyy: # Không phải None
            # Nhóm 1: Ngày, Nhóm 2: Tháng, Nhóm 3: Năm
            day, month, year = match_dd_mm_yyyy.groups()
            try:
                # Kiểm tra tính hợp lệ của ngày tháng năm
                date_obj = datetime(int(year), int(month), int(day))
                return True, date_obj.strftime("%Y-%m-%d")
            except ValueError:
                pass # Ngày không hợp lệ, chuyển sang định dạng khác
            
            # Thử với định dạng YYYY-MM-DD
        match_yyyy_mm_dd = date_regex_yyyy_mm_dd.search(date_text)
        if match_yyyy_mm_dd:
            # Nhóm 1: Năm, Nhóm 2: Tháng, Nhóm 3: Ngày
            year, month, day = match_yyyy_mm_dd.groups()
            try:
                date_obj = datetime(int(year), int(month), int(day))
                return True, date_obj.strftime("%Y-%m-%d")
            except ValueError:
                pass # Ngày không hợp lệ, chuyển sang thông báo lỗi   
        # Nếu không có định dạng nào khớp
        messagebox.showerror("Lỗi định dạng", f"{field_name} phải có định dạng YYYY-MM-DD hoặc DD-MM-YYYY (ví dụ: 2023-12-31, 31-12-2023, 2023.12.31).")
        return False, None
    