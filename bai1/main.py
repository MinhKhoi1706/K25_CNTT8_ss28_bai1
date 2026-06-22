from abc import ABC, abstractmethod
from typing import Any


class BaseEmployee(ABC):
    company_name = "Rikkei Education"
    base_salary_rate = 3000000

    def __init__(self, emp_code: str, full_name: str):
        if not self.validate_employee_code(emp_code):
            raise ValueError(
                "Invalid employee code. Must start with RKE and be 10 characters long.")
        self.emp_code = emp_code
        self._full_name = None
        self.full_name = full_name
        self.__working_hours = 0

    @property
    def working_hours(self):
        return self.__working_hours

    def _add_hours(self, hours: float):
        if hours <= 0:
            raise ValueError(
                "Số liệu cập nhật hiệu suất không được nhỏ hơn hoặc bằng 0")
        self.__working_hours += hours

    @property
    def full_name(self):
        return self._full_name

    @full_name.setter
    def full_name(self, value: str):
        normalized = " ".join(value.strip().split())
        self._full_name = normalized.upper()

    @abstractmethod
    def calculate_salary(self) -> float:
        raise NotImplementedError()

    @abstractmethod
    def update_kpi(self, progress: Any):
        raise NotImplementedError()

    def __add__(self, other):
        if not isinstance(other, BaseEmployee):
            return NotImplemented
        return self.working_hours + other.working_hours

    def __lt__(self, other):
        if not isinstance(other, BaseEmployee):
            return NotImplemented
        return self.working_hours < other.working_hours

    @staticmethod
    def validate_employee_code(emp_code: str) -> bool:
        return isinstance(emp_code, str) and emp_code.startswith("RKE") and len(emp_code) == 10

    @classmethod
    def update_base_salary_rate(cls, new_rate: float):
        if new_rate <= 0:
            raise ValueError("Base salary rate must be positive.")
        cls.base_salary_rate = new_rate


class Lecturer(BaseEmployee):
    def __init__(self, emp_code: str, full_name: str, teaching_slots: int = 0):
        super().__init__(emp_code, full_name)
        self.teaching_slots = teaching_slots
        self.kpi_progress = 0

    def calculate_salary(self) -> float:
        base = self.working_hours * self.base_salary_rate
        allowance = self.teaching_slots * 500000
        return base + allowance

    def update_kpi(self, progress: float):
        if progress <= 0:
            raise ValueError(
                "Số liệu cập nhật hiệu suất không được nhỏ hơn hoặc bằng 0")
        self.kpi_progress = progress

    def conduct_class(self):
        self.teaching_slots += 1
        self._add_hours(2)


class AdmissionStaff(BaseEmployee):
    def __init__(self, emp_code: str, full_name: str, revenue_generated: float = 0.0, kpi_target: float = 100000000.0):
        super().__init__(emp_code, full_name)
        self.revenue_generated = revenue_generated
        self.kpi_target = kpi_target

    def calculate_salary(self) -> float:
        base = self.working_hours * self.base_salary_rate
        commission = self.revenue_generated * 0.05
        return base + commission

    def update_kpi(self, progress: float):
        if progress <= 0:
            raise ValueError(
                "Số liệu cập nhật hiệu suất không được nhỏ hơn hoặc bằng 0")
        self.revenue_generated += progress


class HybridManager(Lecturer, AdmissionStaff):
    def __init__(self, emp_code: str, full_name: str, teaching_slots: int = 0, revenue_generated: float = 0.0):
        super().__init__(emp_code, full_name, teaching_slots=teaching_slots)
        self.revenue_generated = revenue_generated

    def calculate_salary(self) -> float:
        base = self.working_hours * self.base_salary_rate
        teaching_allowance = self.teaching_slots * 500000
        commission = getattr(self, 'revenue_generated', 0.0) * 0.05
        return base + teaching_allowance + commission

    def update_kpi(self, progress: float):
        if progress <= 0:
            raise ValueError(
                "Số liệu cập nhật hiệu suất không được nhỏ hơn hoặc bằng 0")
        self.revenue_generated = getattr(
            self, 'revenue_generated', 0.0) + progress


def format_currency(amount: float) -> str:
    return f"{amount:,.0f}"


def execute_payroll(payment_service: Any, employee: BaseEmployee, amount: float):
    try:
        transfer = getattr(payment_service, 'transfer_salary')
    except AttributeError:
        raise AttributeError(
            "Cổng dịch vụ ngân hàng doanh nghiệp không hợp lệ hoặc chưa được liên kết liên thông kỹ thuật")
    return transfer(employee, amount)


class VietcombankCorporateService:
    def transfer_salary(self, employee: BaseEmployee, amount: float):
        print("[Hệ thống VCB Corporate]: Đang kết nối tới cổng chi trả Rikkei...")
        print(
            f"Ngân hàng đối tác đã giải ngân thành công số tiền: {format_currency(amount)} VND tới nhân sự {employee.emp_code}.")


class TechcombankCorporateService:
    def transfer_salary(self, employee: BaseEmployee, amount: float):
        print("[Hệ thống TCB Corporate]: Đang kết nối tới cổng chi trả Rikkei...")
        print(
            f"Ngân hàng đối tác đã giải ngân thành công số tiền: {format_currency(amount)} VND tới nhân sự {employee.emp_code}.")


def choose_employee(employees: list) -> BaseEmployee:
    if not employees:
        print("Danh sách nhân sự rỗng.")
        return None
    print("Danh sách nhân sự:")
    for i, e in enumerate(employees, 1):
        print(
            f"{i}. {e.emp_code} - {e.full_name} ({e.__class__.__name__}) - {e.working_hours} giờ")
    try:
        idx = int(input("Chọn nhân sự theo số thứ tự: "))
        if idx < 1 or idx > len(employees):
            print("Lựa chọn không hợp lệ.")
            return None
        return employees[idx - 1]
    except Exception:
        print("Lựa chọn không hợp lệ.")
        return None


def main():
    employees = []
    current_employee = None

    while True:
        print("===== RIKKEI EDUCATION HR SIMULATOR PRO =====")
        print("1. Tuyển dụng nhân sự mới (Chọn loại hợp đồng nhân sự)")
        print("2. Xem thông tin & Kiểm tra thứ tự kế thừa (MRO)")
        print("3. Ghi nhận công nhật & Cập nhật KPI (Tính đa hình)")
        print("4. Tổng hợp quỹ lương và ngân sách chi trả")
        print("5. Kiểm tra gộp giờ làm việc & So sánh hiệu suất (Overloading)")
        print("6. Giải ngân lương qua Cổng thanh toán đối tác (Duck Typing)")
        print("7. Thoát chương trình")
        print("==============================================")
        choice = input("Chọn chức năng (1-7): ")

        if choice == '1':
            print("--- CHỌN LOẠI NHÂN SỰ KHỞI TẠO ---")
            print("1. Lecturer (Giảng viên chuyên trách)")
            print("2. Admission Staff (Nhân viên Tuyển sinh)")
            print("3. Hybrid Manager (Quản lý kiêm Giảng dạy)")
            ty = input("Chọn loại nhân sự (1-3): ")
            emp_code = input("Nhập mã nhân sự 10 ký tự: ")
            name = input("Nhập họ và tên: ")
            if not BaseEmployee.validate_employee_code(emp_code):
                print(
                    "Mã nhân sự không hợp lệ! Phải gồm đúng 10 ký tự và bắt đầu bằng RKE.")
                continue
            try:
                if ty == '1':
                    emp = Lecturer(emp_code, name)
                    employees.append(emp)
                    current_employee = emp
                    print("Tuyển dụng Giảng viên thành công!")
                elif ty == '2':
                    emp = AdmissionStaff(emp_code, name)
                    employees.append(emp)
                    current_employee = emp
                    print("Tuyển dụng Nhân viên Tuyển sinh thành công!")
                elif ty == '3':
                    emp = HybridManager(emp_code, name)
                    employees.append(emp)
                    current_employee = emp
                    print("Tuyển dụng Hybrid Manager thành công!")
                else:
                    print("Lựa chọn loại nhân sự không hợp lệ.")
                    continue
                print(f"Tên nhân sự: {current_employee.full_name}")
            except Exception as e:
                print("Lỗi khi tạo nhân sự:", e)

        elif choice == '2':
            if not current_employee:
                print("Chưa có nhân sự được chọn hoặc tạo. Vui lòng tuyển dụng trước.")
                continue
            print("--- THÔNG TIN NHÂN SỰ HIỆN TẠI ---")
            print(f"Loại nhân sự: {current_employee.__class__.__name__}")
            print(f"Tổ chức: {BaseEmployee.company_name}")
            print(f"Mã nhân sự: {current_employee.emp_code}")
            print(f"Họ và tên: {current_employee.full_name}")
            print(f"Số giờ làm việc: {current_employee.working_hours} giờ")
            if isinstance(current_employee, Lecturer) or isinstance(current_employee, HybridManager):
                print(
                    f"Số ca đã dạy: {getattr(current_employee, 'teaching_slots', 0)} ca")
            if isinstance(current_employee, AdmissionStaff) or isinstance(current_employee, HybridManager):
                print(
                    f"Doanh số mang về: {format_currency(getattr(current_employee, 'revenue_generated', 0.0))} VND")
            print("MRO:")
            for cls in current_employee.__class__.mro():
                print(f" - {cls.__name__}")

        elif choice == '3':
            if not current_employee:
                print("Chưa có nhân sự được chọn hoặc tạo. Vui lòng tuyển dụng trước.")
                continue
            print("--- GHI NHẬN CÔNG NHẬT & HIỆU SUẤT ---")
            print("1. Ghi nhận tham gia đứng lớp (Chỉ dành cho Giảng viên/Hybrid)")
            print("2. Cập nhật tiến độ KPI / Doanh số")
            sub = input("Chọn tác vụ (1-2): ")
            if sub == '1':
                if not isinstance(current_employee, (Lecturer, HybridManager)):
                    print("Tính năng này chỉ dành cho Giảng viên hoặc Hybrid Manager.")
                    continue
                try:
                    current_employee.conduct_class()
                    print("Ghi nhận thành công! Thầy/Cô đã hoàn thành thêm 1 ca dạy.")
                    print(
                        f"Số ca dạy hiện tại: {current_employee.teaching_slots} ca.")
                    print("Số giờ làm việc tích lũy: +2 giờ.")
                except Exception as e:
                    print("Lỗi khi ghi nhận ca dạy:", e)
            elif sub == '2':
                try:
                    val = float(
                        input("Nhập giá trị doanh số hợp đồng mới mang về: "))
                except Exception:
                    print("Giá trị doanh số không hợp lệ.")
                    continue
                try:
                    if isinstance(current_employee, AdmissionStaff) or isinstance(current_employee, HybridManager):
                        current_employee.update_kpi(val)
                        print("Cập nhật KPI thành công!")
                        print(
                            f"Doanh số tích lũy mới: {format_currency(current_employee.revenue_generated)} VND.")
                    else:
                        print(
                            "Nhân sự hiện tại không phải là tuyển sinh hoặc hybrid. Nếu muốn cập nhật tiến độ giảng dạy hãy chọn tác vụ 1 và nhập phần trăm.")
                except Exception as e:
                    print(e)
            else:
                print("Lựa chọn không hợp lệ.")

        elif choice == '4':
            if not current_employee:
                print("Chưa có nhân sự được chọn hoặc tạo. Vui lòng tuyển dụng trước.")
                continue
            try:
                salary = current_employee.calculate_salary()
                print("--- CHI TIẾT QUỸ LƯƠNG NHÂN SỰ ---")
                print(
                    f"Nhân sự: {current_employee.full_name} (Loại: {current_employee.__class__.__name__})")
                print(
                    f"Mức lương cơ sở hệ thống: {format_currency(BaseEmployee.base_salary_rate)} VND")
                print(
                    f"Số giờ làm việc tích lũy: {current_employee.working_hours} giờ")
                base = current_employee.working_hours * BaseEmployee.base_salary_rate
                extras = salary - base
                print(f"Lương cứng tính theo giờ: {format_currency(base)} VND")
                print(
                    f"Phụ cấp ca dạy + Hoa hồng tuyển sinh tích hợp: {format_currency(extras)} VND")
                print(
                    f"Tổng lương thực nhận tháng này: {format_currency(salary)} VND")
            except Exception as e:
                print("Lỗi khi tính lương:", e)

        elif choice == '5':
            if not current_employee:
                print("Chưa có nhân sự được chọn hoặc tạo. Vui lòng tuyển dụng trước.")
                continue
            print("--- ĐỒNG BỘ & SO SÁNH GIỜ CÔNG (OPERATOR OVERLOADING) ---")
            print(
                f"Nhân sự hiện tại (A): {current_employee.full_name} ({current_employee.working_hours} giờ)")
            other = choose_employee(
                [e for e in employees if e is not current_employee])
            if not other:
                continue
            try:
                if current_employee < other:
                    print(
                        "[Kết quả So sánh (__lt__)]: Giờ công cống hiến của nhân sự A ÍT HƠN nhân sự B.")
                else:
                    print(
                        "[Kết quả So sánh (__lt__)]: Giờ công cống hiến của nhân sự A KHÔNG ÍT HƠN nhân sự B.")
            except TypeError:
                print("Không thể so sánh hai đối tượng không tương thích.")
            try:
                total_hours = current_employee + other
                print(
                    f"[Kết quả Tổng hợp (__add__)]: Tổng số giờ làm việc của cả 2 nhân sự là: {total_hours} giờ.")
            except TypeError:
                print("Không thể cộng giờ với đối tượng không tương thích.")

        elif choice == '6':
            if not current_employee:
                print("Chưa có nhân sự được chọn hoặc tạo. Vui lòng tuyển dụng trước.")
                continue
            print("--- CHI TRẢ LƯƠNG QUA CỔNG ĐỐI TÁC TRUNG GIAN ---")
            print("1. Chi trả qua tài khoản Doanh nghiệp Vietcombank")
            print("2. Chi trả qua tài khoản Doanh nghiệp Techcombank")
            sel = input("Chọn cổng ngân hàng (1-2): ")
            try:
                amount = float(input("Nhập số tiền giải ngân: "))
            except Exception:
                print("Số tiền không hợp lệ.")
                continue
            service = None
            if sel == '1':
                service = VietcombankCorporateService()
            elif sel == '2':
                service = TechcombankCorporateService()
            else:
                print("Lựa chọn cổng không hợp lệ.")
                continue
            try:
                execute_payroll(service, current_employee, amount)
            except AttributeError as e:
                print(e)

        elif choice == '7':
            print("Cảm ơn đã sử dụng hệ thống Quản lý Nhân sự Rikkei Education Pro!")
            break
        else:
            print("Lựa chọn không hợp lệ. Vui lòng chọn 1-7.")


if __name__ == '__main__':
    try:
        main()
    except TypeError as e:
        print("Lỗi nghiêm trọng khi khởi tạo lớp trừu tượng trực tiếp:", e)
