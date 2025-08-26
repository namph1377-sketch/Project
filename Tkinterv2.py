import tkinter as tk  # thư viện tạo giao diện đồ họa GUI
from tkinter import ttk, messagebox, filedialog
# ttk: giao diện hiện đại hơn tkinter(tk) nhưng không thay thế tk
# messagebox: hiển thị hộp thư thoại thông báo
# filedialog: mở hộp thư thoại chọn file/thư mục
from PIL import Image, ImageTk
# PIL: thư viện xử lý ảnh
# Image: Dùng để mở, xử lý ảnh...
# ImageTk: chuyển ảnh PIL --> PhotoImage để hiển thị được trong tkinter
import os, base64
# os: thư viện làm việc với hệ điều hành
# (truy cập đường dẫn, tồn tại?, láy tên file từ đường dẫn)
# base64: thư viện để mã hóa dữ liệu theo chuẩn base64
# Chuyển file nhị phân --> chuỗi chữ để lưu vào file
# Giải mã ngược

from DATABASE import Database
from Company import Company
from Product import Product
from Company_importer import Company_importer
from Debug import Debug


class DrinkInfoApp:
    def __init__(self, root):
        # root: tham số -- cửa sổ chính của giao diện Tkinter (tk.Tk())
        self.root = root
        self.db = Database()
        self.root.title("HỆ THỐNG THÔNG TIN THỨC UỐNG")
        self.root.geometry("400x400")  # kích thước cửa sổ

        # tạo nhãn tiêu đề, font: Arial-14,
        # pady: tạo khoảng cách giữa label và thành phần khác
        ttk.Label(root, text="CHỌN CHỨC NĂNG", font=("Arial", 14)).pack(pady=10)

        # tạo 6 nút chức năng + gọi hàm chức năng
        ttk.Button(root, text="1. Thêm thông tin", command=self.add_info).pack(fill='x', padx=40, pady=5)
        ttk.Button(root, text="2. Sửa thông tin", command=self.edit_info).pack(fill='x', padx=40, pady=5)
        ttk.Button(root, text="3. Xóa thông tin", command=self.delete_info).pack(fill='x', padx=40, pady=5)
        ttk.Button(root, text="4. Hiển thị thông tin", command=self.display_info).pack(fill='x', padx=40, pady=5)
        ttk.Button(root, text="5. Xuất JSON", command=self.export_json).pack(fill='x', padx=40, pady=5)
        ttk.Button(root, text="6. Thoát", command=root.quit).pack(fill='x', padx=40, pady=20)
        pass

    def add_info(self):
        window = tk.Toplevel(self.root)  # Toplevel: tạo cửa sổ phụ độc lập
        window.title("Thêm thông tin")
        window.geometry("900x750")

        # lưu các ô nhập dữ liệu
        # Khi dữ liệu được nhập vào các ô này thì dl được gán vào key (var_name)
        entries = {}

        # hàm tự động tạo 1 ô nhập liệu trong cửa số phụ + thông tin cần nhập (label)
        def add_entry(label, var_name):
            lbl = ttk.Label(form_frame, text=label)  # tạo nhãn dán cho ô nhập liệu
            lbl.pack()  # hiển thị Label lên cửa sổ phụ
            entry = ttk.Entry(form_frame)  # tạo ô nhập liệu
            entry.pack(fill='x', padx=20, pady=3)
            entries[var_name] = entry  # lưu ô nhập liệu vào entries với key là var_name

        # Tạo 1 khung mới bên trong cửa sổ window
        main_frame = ttk.Frame(window)
        # fill='both': khung mở rộng cả chiều ngang và chiểu dọc
        # expand=True: khi window đổi --> tự động thay đổi để lắp đầy
        main_frame.pack(fill='both', expand=True)

        # Tạo khung bên trong main_frame
        image_frame = ttk.Frame(main_frame, width=300)
        # đặt khung bên trái, mở rộng theo chiều dọc và ngang, ko tự thay đổi, cách lề 10px
        image_frame.pack(side='left', fill='both', expand=False, padx=10, pady=10)

        form_frame = ttk.Frame(main_frame)
        form_frame.pack(side='right', fill='both', expand=True, padx=10, pady=10)

        # Tạo nhãn nằm trong image_frame, ..., tạo viền dày 2px, hiệu ứng viền dạng rãnh chìm
        img_canvas = tk.Label(image_frame, text="[Chưa có ảnh]", borderwidth=2, relief="groove")
        img_canvas.pack(pady=10)

        add_entry("ID công ty sản xuất", "manufacturer_id")
        add_entry("Tên công ty sản xuất", "company_name")
        add_entry("Địa chỉ công ty sản xuất", "address")
        add_entry("Số điện thoại công ty sản xuất", "phone")

        add_entry("ID công ty nhập khẩu", "importer_id")
        add_entry("Tên công ty nhập khẩu", "company_importer_name")
        add_entry("Địa chỉ công ty nhập khẩu", "address_importer")
        add_entry("Số điện thoại công ty nhập khẩu", "phone_importer")

        add_entry("Tên sản phẩm", "product_name")
        add_entry("Ngày sản xuất (YYYY-MM-DD)", "manufacturing_date")
        add_entry("Ngày hết hạn (YYYY-MM-DD)", "expiry_date")
        add_entry("Loại sản phẩm", "product_type")

        # StringVar: tạo biến chuỗi để lưu giá trị - đường dẫn ảnh
        image_path_var = tk.StringVar()

        def choose_image():
            # mở hộp thoại để người dùng chọn một tệp ảnh (PNG, JPG, JPEG, GIF)
            # và trả về đường dẫn của ảnh đó.
            path = filedialog.askopenfilename(
                title="Chọn ảnh")
            if not path:
                messagebox.showwarning("Thiếu ảnh", "Bạn phải chọn ảnh!")
                return

            print(f"Ảnh được chọn: {path}")

            if Debug.is_blurry(path, 20.0):
                return
            # gán giá trị path vào biến image_path_var
            image_path_var.set(path)
            # hiển thị TÊN file ảnh lên giao diện
            image_label.config(text=os.path.basename(path))

            try:
                image = Image.open(path)
                image = image.resize((250, 250))
                photo = ImageTk.PhotoImage(image)
                img_canvas.config(image=photo, text="")
                img_canvas.image = photo
            except Exception as e:
                messagebox.showerror("Lỗi ảnh", str(e))

        ttk.Button(image_frame, text="Chọn ảnh", command=choose_image).pack(pady=10)
        image_label = ttk.Label(image_frame)
        image_label.pack()

        def submit():
            # Lấy dữ liệu
            try:
                phone = entries["phone"].get()
                phone_importer = entries["phone_importer"].get()
                mfg_date = entries["manufacturing_date"].get()
                exp_date = entries["expiry_date"].get()
                manufacturer_id = Debug.debug_id(entries["manufacturer_id"].get())
                importer_id = Debug.debug_id(entries["importer_id"].get())
                valid, phone = Debug.debug_phone(phone, "SDT sản xuất")
                if not valid:
                    return
                valid, phone_importer = Debug.debug_phone(phone_importer, "SDT nhập khẩu")
                if not valid:
                    return
                is_valid, mfg_date = Debug.debug_date(mfg_date, "Ngày sản xuất")
                if not is_valid:
                    return
                is_valid, exp_date = Debug.debug_date(exp_date, "Ngày hết hạn")
                if not is_valid:
                    return
                if mfg_date != None and exp_date != None:
                    if mfg_date > exp_date:
                        messagebox.showerror("Lỗi nhập liệu!", "NSX xảy ra sau HSD!!!")
                        return
                if not image_path_var.get():
                    messagebox.showwarning("Thiếu ảnh", "Bạn chưa chọn ảnh!")
                    return

                image_path = image_path_var.get()
                image_name = os.path.basename(image_path)
                with open(image_path, "rb") as f:
                    image_base64 = base64.b64encode(f.read()).decode("utf-8")

                company = Company(None, entries["company_name"].get(), entries["address"].get(), phone)
                company_importer = Company_importer(None, entries["company_importer_name"].get(),
                                                    entries["address_importer"].get(), phone_importer)
                product = Product(None, image_name, image_path, image_base64,
                                  entries["product_name"].get(),
                                  manufacturer_id,
                                  importer_id,
                                  mfg_date, exp_date,
                                  entries["product_type"].get())

                company.add_company(self.db)
                company_importer.add_company_importer(self.db)
                product.add_product(self.db)

                messagebox.showinfo("Thành công", "Đã thêm thông tin thành công!")
                window.destroy()  # đóng cửa số phụ

            except Exception as e:
                messagebox.showerror("Lỗi", str(e))

        ttk.Button(window, text="Lưu thông tin", command=submit).pack(pady=5)

    def edit_info(self):
        win = tk.Toplevel(self.root)
        win.title("Sửa thông tin")
        win.geometry("400x300")

        ttk.Label(win, text="Chọn loại thông tin cần sửa", font=("Arial", 12)).pack(pady=10)

        ttk.Button(win, text="1. Công ty sản xuất", command=self.edit_company).pack(fill='x', padx=30, pady=5)
        ttk.Button(win, text="2. Công ty nhập khẩu", command=self.edit_importer).pack(fill='x', padx=30, pady=5)
        ttk.Button(win, text="3. Sản phẩm", command=self.edit_product).pack(fill='x', padx=30, pady=5)

    def edit_company(self):
        win = tk.Toplevel(self.root)
        win.title("Sửa công ty sản xuất")
        win.geometry("300x400")

        # tạo ô nhập liệu cho mã Công ty
        ttk.Label(win, text="Nhập mã công ty sản xuất").pack(pady=5)
        entry_id = ttk.Entry(win)
        entry_id.pack(pady=5)

        def load():
            company_id = entry_id.get()
            company = Company.search_company(self.db, company_id)
            if company:
                info = Company(*company)
                edit_win = tk.Toplevel(win)
                edit_win.title("Chỉnh sửa")

                def field(label, value):
                    ttk.Label(edit_win, text=label).pack()
                    e = ttk.Entry(edit_win)  # tạo ô nhập liệu
                    e.insert(0, value if value is not None else "")  # trong ô đã có sẵn dữ liệu từ trước
                    e.pack()
                    return e  # trả về ô nhập liệu đã có giá trị (cũ or mới)

                name_entry = field("Tên công ty", info.company_name)
                address_entry = field("Địa chỉ", info.address)
                phone_entry = field("Số điện thoại", info.phone)

                def save():
                    valid, phone = Debug.debug_phone(phone_entry.get(), "SDT sản xuất")
                    if not valid:
                        return
                    updated = Company(info.company_id, name_entry.get(), address_entry.get(), phone)
                    updated.update_company(self.db)
                    messagebox.showinfo("Cập nhật", "✔️ Đã cập nhật công ty.")
                    edit_win.destroy()

                ttk.Button(edit_win, text="Lưu thay đổi", command=save).pack(pady=10)
            else:
                messagebox.showerror("Lỗi", "Không tìm thấy công ty")

        ttk.Button(win, text="Tải thông tin", command=load).pack(pady=10)

    def edit_importer(self):
        win = tk.Toplevel(self.root)
        win.title("Sửa công ty nhập khẩu")
        win.geometry("300x400")

        ttk.Label(win, text="Nhập mã công ty nhập khẩu").pack(pady=5)
        entry_id = ttk.Entry(win)
        entry_id.pack(pady=5)

        def load():
            company_importer_id = entry_id.get()
            importer = Company_importer.search_company_importer(self.db, company_importer_id)
            if importer:
                info = Company_importer(*importer)
                edit_win = tk.Toplevel(win)
                edit_win.title("Chỉnh sửa")

                def field(label, value):
                    ttk.Label(edit_win, text=label).pack()
                    e = ttk.Entry(edit_win)
                    e.insert(0, value if value is not None else "")
                    e.pack()
                    return e

                name_entry = field("Tên công ty", info.company_importer_name)
                address_entry = field("Địa chỉ", info.address_importer)
                phone_entry = field("Số điện thoại", info.phone_importer)

                def save():
                    valid, phone = Debug.debug_phone(phone_entry.get(), "SDT nhập khẩu")
                    if not valid:
                        return
                    updated = Company_importer(info.company_importer_id, name_entry.get(), address_entry.get(), phone)
                    updated.update_company_importer(self.db)
                    messagebox.showinfo("Cập nhật", "✔️ Đã cập nhật công ty nhập khẩu.")
                    edit_win.destroy()

                ttk.Button(edit_win, text="Lưu thay đổi", command=save).pack(pady=10)
            else:
                messagebox.showerror("Lỗi", "Không tìm thấy công ty")

        ttk.Button(win, text="Tải thông tin", command=load).pack(pady=10)

    def edit_product(self):
        win = tk.Toplevel(self.root)
        win.title("Sửa sản phẩm")
        win.geometry("300x400")

        ttk.Label(win, text="Nhập mã sản phẩm").pack(pady=5)
        entry_id = ttk.Entry(win)
        entry_id.pack(pady=5)

        def load():
            product_id = entry_id.get()
            product = Product.search_product(self.db, product_id)
            if product:
                info = Product(*product)
                edit_win = tk.Toplevel(win)
                edit_win.title("Chỉnh sửa")

                def field(label, value):
                    ttk.Label(edit_win, text=label).pack()
                    e = ttk.Entry(edit_win)
                    e.insert(0, value if value is not None else "")
                    e.pack()
                    return e

                name_entry = field("Tên sản phẩm", info.product_name)
                mfg_entry = field("Ngày sản xuất", info.manufacturing_date)
                exp_entry = field("Hạn sử dụng", info.expiry_date)
                type_entry = field("Loại", info.product_type)

                def save():
                    is_valid, mfg_date = Debug.debug_date(mfg_entry.get(), "Ngày sản xuất")
                    if not is_valid:
                        return
                    is_valid, exp_date = Debug.debug_date(exp_entry.get(), "Ngày hết hạn")
                    if not is_valid:
                        return
                    if mfg_date != None and exp_date != None:
                        if mfg_date > exp_date:
                            messagebox.showerror("Lỗi ngày!")
                            return
                    updated = Product(info.product_id, info.image_name, info.image_path, info.image_base64,
                                      name_entry.get(), info.manufacturer_id, info.importer_id,
                                      mfg_date, exp_date, type_entry.get())
                    updated.update_product(self.db)
                    messagebox.showinfo("Cập nhật", "✔️ Đã cập nhật sản phẩm.")
                    edit_win.destroy()

                ttk.Button(edit_win, text="Lưu thay đổi", command=save).pack(pady=10)
            else:
                messagebox.showerror("Lỗi", "Không tìm thấy sản phẩm")

        ttk.Button(win, text="Tải thông tin", command=load).pack(pady=10)

    def delete_info(self):
        win = tk.Toplevel(self.root)
        win.title("Xóa thông tin")
        win.geometry("400x400")

        entries = {}
        for label in ["ID công ty sản xuất", "ID công ty nhập khẩu", "ID sản phẩm"]:
            ttk.Label(win, text=label).pack(pady=3)
            entry = ttk.Entry(win)
            entry.pack()
            entries[label] = entry

        def delete():
            errors = []
            if not Company.delete_company(self.db, entries["ID công ty sản xuất"].get()):
                errors.append("Công ty sản xuất không tồn tại.")
            if not Company_importer.delete_company_importer(self.db, entries["ID công ty nhập khẩu"].get()):
                errors.append("Công ty nhập khẩu không tồn tại.")
            if not Product.delete_product(self.db, entries["ID sản phẩm"].get()):
                errors.append("Sản phẩm không tồn tại.")

            if errors:
                messagebox.showerror("Lỗi khi xóa", "\n".join(errors))
            else:
                messagebox.showinfo("Thành công", "✔️ Đã xóa thành công.")

        ttk.Button(win, text="Xóa", command=delete).pack(pady=15)

    def display_info(self):
        self.photos = []
        products = Product.get_all_product_with_company_info(self.db)
        win = tk.Toplevel(self.root)
        win.title("Danh sách sản phẩm")
        win.geometry("1600x800")

        # Tạo một khung Frame chứa canvas + scrollbar
        container = ttk.Frame(win)
        container.pack(fill="both", expand=True)

        # canvas: nơi chứa nội dung cần cuộn (ảnh+label)
        canvas = tk.Canvas(container)
        canvas.pack(side="left", fill="both", expand=True)

        # Panel bên phải: nút lên/xuống + scrollbar dọc
        right_panel = ttk.Frame(container)
        right_panel.pack(side="right", fill="y")

        # chuẩn bị hàm cuộn và giữ chuột để auto-scroll
        scroll_job_id = {"id": None}

        def scroll_once(units):
            canvas.yview_scroll(units, "units")

        def start_auto_scroll(units):
            def _step():
                canvas.yview_scroll(units, "units")
                scroll_job_id["id"] = win.after(30, _step)

            stop_auto_scroll()
            _step()

        def stop_auto_scroll():
            if scroll_job_id["id"] is not None:
                try:
                    win.after_cancel(scroll_job_id["id"])
                finally:
                    scroll_job_id["id"] = None

        up_btn = ttk.Button(right_panel, text="▲", width=3, command=lambda: scroll_once(-3))
        up_btn.pack(side="top", pady=(4, 2))

        # scrollbar: thanh cuộn dọc của canvas
        scrollbar = ttk.Scrollbar(right_panel, orient="vertical", command=canvas.yview)
        scrollbar.pack(side="top", fill="y", expand=True)

        down_btn = ttk.Button(right_panel, text="▼", width=3, command=lambda: scroll_once(3))
        down_btn.pack(side="top", pady=(2, 4))

        # giữ chuột để cuộn liên tục
        up_btn.bind("<ButtonPress-1>", lambda e: start_auto_scroll(-2))
        up_btn.bind("<ButtonRelease-1>", lambda e: stop_auto_scroll())
        down_btn.bind("<ButtonPress-1>", lambda e: start_auto_scroll(2))
        down_btn.bind("<ButtonRelease-1>", lambda e: stop_auto_scroll())

        # liên kết hai chiều --> đảm bảo khi cuộn bằng chuột cứng di chuyển đúng
        canvas.configure(yscrollcommand=scrollbar.set)

        # nơi cập nhật ảnh, nhãn
        scrollable_frame = ttk.Frame(canvas)

        # Nhúng scrollable_frame vào canvas bằng create_window
        window_id = canvas.create_window((0, 0), window=scrollable_frame, anchor="nw")

        # Hàm tính lại scrollregion thật chính xác (fix trường hợp dừng giữa chừng)
        def recalc_scrollregion():
            try:
                scrollable_frame.update_idletasks()
                bbox = canvas.bbox("all")
                if bbox is not None:
                    canvas.configure(scrollregion=bbox)
                else:
                    canvas.configure(scrollregion=(0, 0, canvas.winfo_width(), scrollable_frame.winfo_reqheight()))
            except Exception:
                pass

        # Cập nhật scrollregion định nghĩa khu vực có thể cuộn tới khi frame thay đổi kích thước
        # Nếu không đặt scrollregion, scrollbar sẽ không biết còn bao nhiêu nội dung nằm ngoài khung nhìn, dẫn đến việc không cuộn được.
        def on_frame_configure(event):
            recalc_scrollregion()

        scrollable_frame.bind("<Configure>", on_frame_configure)

        # Giữ chiều rộng của scrollable_frame khớp với canvas
        def on_canvas_configure(event):
            canvas.itemconfig(window_id, width=event.width)
            recalc_scrollregion()

        canvas.bind("<Configure>", on_canvas_configure)

        def _on_mousewheel(event):
            if os.name == 'nt':  # Windows
                canvas.yview_scroll(int(-1 * (event.delta / 120)), "units")
            elif os.name == 'posix':  # macOS
                canvas.yview_scroll(int(-1 * event.delta), "units")

        canvas.bind_all("<MouseWheel>", _on_mousewheel)

        # Dùng layout nhiều cột để tránh chiều cao canvas vượt ngưỡng (~32767px)
        # Tăng lên 4 cột để hiển thị đủ 500 ảnh
        num_columns = 5
        for col_idx in range(num_columns):
            scrollable_frame.columnconfigure(col_idx, weight=1, uniform="col")

        def process_product(i):
            if i >= len(products):
                print(f"All products processed. Total: {len(products)}")
                return

            print(f"Processing product {i + 1} of {len(products)}")

            (image_path, name, mfg_date, exp_date, type_,
             manu_name, manu_address, manu_phone,
             imp_name, imp_address, imp_phone) = products[i]

            # Tạo khung để hiển thị ảnh + nội dung
            frame = ttk.Frame(scrollable_frame, padding=10, relief="ridge")
            row = i // num_columns
            col = i % num_columns
            frame.grid(row=row, column=col, sticky="nsew", padx=10, pady=5)

            try:
                img = Image.open(image_path)
                img = img.resize((120, 120))
                # chuyển ảnh sang định dạng mà Tkinter hiểu
                photo = ImageTk.PhotoImage(img)
                self.photos.append(photo)
                # tạo Label để chứa ảnh
                img_label = tk.Label(frame, image=photo)
                # tránh ảnh bị giải phóng khỏi bộ nhớ
                img_label.image = photo
                # hiển thị ảnh bên trái
                img_label.pack(side="left")

            except Exception as e:
                print(f"Lỗi ảnh tại sản phẩm {i + 1}: {e}")
                img_label = tk.Label(frame, text="[Không có ảnh]", width=15, height=7, bg="gray")
                img_label.pack(side="left")

            info_text = f"""
STT: {i + 1}
Tên sản phẩm: {name}
Loại: {type_}
NSX: {mfg_date}    |    HSD: {exp_date}

Công ty sản xuất:
- {manu_name}
- {manu_address}
- {manu_phone}

Công ty nhập khẩu:
- {imp_name}
- {imp_address}
- {imp_phone}
"""

            info_label = tk.Label(frame, text=info_text, justify="left", anchor="w", font=("Arial", 10), wraplength=100)
            info_label.pack(side="left", padx=15)
            print(f"added {i}")

            # Schedule the next product to be processed
            win.after(10, lambda: process_product(i + 1))

        # Start processing the first product
        process_product(0)

        recalc_scrollregion()
        # Đảm bảo sau khi giao diện ổn định vẫn cập nhật lần nữa
        win.after_idle(recalc_scrollregion)

    def export_json(self):
        # Lấy tất cả sản phẩm kèm thông tin công ty
        products = Product.get_all_product_with_company_info(self.db)
        image_folder = "images"
        json_data = []

        # Kiểm tra thư mục ảnh tồn tại
        if not os.path.isdir(image_folder):
            messagebox.showerror("Lỗi", "Không tìm thấy thư mục ảnh.")
            return

        for idx, product in enumerate(products):
            image_path, name, mfg_date, exp_date, type_, manu_name, manu_address, manu_phone, imp_name, imp_address, imp_phone = product

            # Ensure image_path does not include 'images/'
            if image_path.startswith('images/'):
                image_path = image_path[len('images/'):]  # Remove the 'images/' prefix

            full_image_path = os.path.join(image_folder, image_path)
            image_base64 = ""

            # Kiểm tra file ảnh tồn tại
            if os.path.isfile(full_image_path):
                try:
                    with open(full_image_path, "rb") as img_file:
                        image_base64 = base64.b64encode(img_file.read()).decode("utf-8")
                        print(f"Successfully encoded image: {full_image_path}")
                except Exception as e:
                    print(f"Lỗi khi đọc ảnh {full_image_path}: {e}")
            else:
                print(f"Ảnh không tồn tại: {full_image_path}")

            json_data.append({
                "image_name": os.path.basename(full_image_path),
                "image_path": full_image_path.replace("\\", "/"),
                "image_base64": image_base64,
                "product_name": name,
                "manufacturer": {
                    "company_name": manu_name,
                    "address": manu_address,
                    "phone": manu_phone
                },
                "importer": {
                    "company_name": imp_name,
                    "address": imp_address,
                    "phone": imp_phone
                },
                "manufacturing_date": str(mfg_date),
                "expiry_date": str(exp_date),
                "type": type_
            })

        # Xuất file JSON
        if Debug.export_to_json_file(json_data, "products_export.json"):
            messagebox.showinfo("Thành công", "✅ Đã xuất file JSON thành công.")
        else:
            messagebox.showerror("Lỗi", "❌ Không thể ghi file JSON.")


if __name__ == "__main__":
    root = tk.Tk()
    self = DrinkInfoApp(root)
    root.mainloop()

