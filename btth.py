import logging

# ================= LOGGING CONFIG =================
logging.basicConfig(
    filename="arena_tickets.log",
    level=logging.INFO,
    format="%(asctime)s - %(levelname)s - %(message)s",
)

# ================= MOCK DATA =================
ticket_db = [
    {
        "ticket_id": "T01",
        "buyer_name": "Nguyen Van A",
        "price": 500.0,
        "status": "Booked",
        "seat": ("A", 1),
    },
    {
        "ticket_id": "T02",
        "buyer_name": "Tran Thi B",
        "price": 300.0,
        "status": "Cancelled",
        "seat": ("B", 5),
    },
    {
        "ticket_id": "T03",
        "buyer_name": "Le Van C",
        "price": 500.0,
        "status": "Booked",
        "seat": ("A", 2),
    },
]


# ================= UTILS =================
def find_ticket(tickets, ticket_id):
    for ticket in tickets:
        if ticket.get("ticket_id") == ticket_id:
            return ticket
    return None


def calculate_total_revenue(ticket_list):
    total = 0.0

    for ticket in ticket_list:
        try:
            if ticket.get("status") != "Booked":
                continue
            total += float(ticket.get("price", 0))

        except (TypeError, ValueError):
            logging.error(
                f"Missing or invalid price in ticket {ticket.get('ticket_id')}"
            )

    return total


# ================= FUNCTION 1 =================
def display_tickets(tickets):
    print("\n--- DANH SÁCH VÉ ---")

    if not tickets:
        print("Hiện chưa có vé nào trong hệ thống.")
        return

    print("Mã Vé | Tên KH | Giá | Chỗ Ngồi | Trạng Thái")
    print("-" * 60)

    for ticket in tickets:
        try:
            seat = ticket["seat"]
            seat_str = f"{seat[0]}-{seat[1]}"

            status = ticket["status"]
            if status == "Cancelled":
                status = "Cancelled [ĐÃ HỦY]"

            print(
                f"{ticket['ticket_id']} | "
                f"{ticket['buyer_name']} | "
                f"{ticket['price']} | "
                f"{seat_str} | "
                f"{status}"
            )

        except KeyError as e:
            print("Lỗi: Một vé đang bị thiếu dữ liệu, vui lòng kiểm tra lại.")
            logging.error(f"Missing key while displaying ticket: {e}")

    logging.info("User viewed ticket list.")


# ================= FUNCTION 2 =================
def book_ticket(tickets):
    print("\n--- ĐẶT VÉ MỚI ---")

    ticket_id = input("Nhập mã vé: ").strip()
    if find_ticket(tickets, ticket_id):
        print(f"Lỗi: Mã vé {ticket_id} đã tồn tại.")
        logging.warning(f"Duplicate ticket ID entered: {ticket_id}")
        return

    buyer_name = input("Nhập tên khách hàng: ").strip()

    while True:
        try:
            price = float(input("Nhập giá vé: "))
            if price <= 0:
                raise ValueError("Price must be > 0")
            break
        except ValueError:
            print("Giá vé phải là số > 0. Vui lòng nhập lại.")
            logging.warning("Invalid price input while booking ticket")

    seat_row = input("Nhập khu vực ghế: ").strip()

    while True:
        try:
            seat_number = int(input("Nhập số ghế: "))
            break
        except ValueError:
            print("Số ghế phải là số nguyên.")
            logging.error("Invalid seat number input")

    new_ticket = {
        "ticket_id": ticket_id,
        "buyer_name": buyer_name,
        "price": price,
        "status": "Booked",
        "seat": (seat_row, seat_number),
    }

    tickets.append(new_ticket)
    print(f"Thành công: Đã đặt vé {ticket_id} cho khách hàng {buyer_name}.")
    logging.info(f"Booked new ticket {ticket_id} for {buyer_name}")


# ================= FUNCTION 3 =================
def change_seat(tickets):
    print("\n--- ĐỔI CHỖ NGỒI ---")

    ticket_id = input("Nhập mã vé: ").strip()
    ticket = find_ticket(tickets, ticket_id)

    if not ticket:
        print(f"Không tìm thấy vé {ticket_id}.")
        logging.warning(f"Change seat failed - Ticket {ticket_id} not found")
        return

    new_row = input("Nhập khu vực ghế mới: ").strip()

    while True:
        try:
            new_number = int(input("Nhập số ghế mới: "))
            break
        except ValueError:
            print("Số ghế phải là số nguyên.")
            logging.error("Invalid seat number input while changing seat")

    ticket["seat"] = (new_row, new_number)

    print(f"Thành công: Đã đổi chỗ vé {ticket_id} sang {new_row}-{new_number}.")
    logging.info(f"Seat changed for ticket {ticket_id} to {new_row}-{new_number}")


# ================= FUNCTION 4 =================
def cancel_ticket(tickets):
    print("\n--- HỦY VÉ ---")

    ticket_id = input("Nhập mã vé: ").strip()
    ticket = find_ticket(tickets, ticket_id)

    if not ticket:
        print(f"Không tìm thấy vé {ticket_id}.")
        logging.warning(f"Cancel ticket failed - Ticket {ticket_id} not found")
        return

    if ticket["status"] == "Cancelled":
        print(f"Vé {ticket_id} đã bị hủy trước đó.")
        return

    ticket["status"] = "Cancelled"

    print(f"Thành công: Vé {ticket_id} đã được hủy.")
    logging.warning(f"Ticket {ticket_id} has been cancelled.")


# ================= FUNCTION 5 =================
def calculate_revenue(tickets):
    print("\n--- BÁO CÁO DOANH THU ---")

    booked_count = 0
    cancelled_count = 0

    for ticket in tickets:
        try:
            if ticket["status"] == "Booked":
                booked_count += 1
            else:
                cancelled_count += 1
        except KeyError:
            logging.error("Missing key while calculating revenue: status")

    revenue = calculate_total_revenue(tickets)

    print(f"Tổng số vé đã đặt: {booked_count}")
    print(f"Tổng số vé đã hủy: {cancelled_count}")
    print(f"Tổng doanh thu hợp lệ: {revenue}")

    logging.info(f"Revenue report generated. Total: {revenue}")


# ================= MENU =================
def menu():
    while True:
        print("\n=== HỆ THỐNG QUẢN LÝ VÉ RIKKEI ESPORTS ===")
        print("1. Xem danh sách vé đã bán")
        print("2. Đặt vé mới")
        print("3. Đổi chỗ ngồi")
        print("4. Hủy vé")
        print("5. Báo cáo doanh thu")
        print("6. Thoát chương trình")

        choice = input("Chọn chức năng (1-6): ").strip()

        if choice == "1":
            display_tickets(ticket_db)

        elif choice == "2":
            book_ticket(ticket_db)

        elif choice == "3":
            change_seat(ticket_db)

        elif choice == "4":
            cancel_ticket(ticket_db)

        elif choice == "5":
            calculate_revenue(ticket_db)

        elif choice == "6":
            logging.info("Ticket management system closed.")
            print("Cảm ơn bạn đã sử dụng hệ thống.")
            break

        else:
            print("Lựa chọn không hợp lệ.")
            logging.warning("Invalid menu choice selected")


if __name__ == "__main__":
    menu()
