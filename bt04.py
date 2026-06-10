import logging

# Cấu hình logging
logging.basicConfig(
    filename='roster_app.log',
    level=logging.INFO,
    format='[%(asctime)s] - [%(levelname)s] - %(message)s',
    datefmt='%Y-%m-%d %H:%M:%S'
)

def display_roster(roster):
    """Hiển thị danh sách đội hình."""
    print("\n--- ĐỘI HÌNH RIKKEI ESPORTS ---")
    if not roster:
        print("Đội hình hiện đang trống.")
        return

    print(f"{'ID':<9} | {'Tên tuyển thủ':<20} | {'Vị trí':<15} | {'Lương':<12} | {'Trạng thái'}")
    print("-" * 80)
    for p in roster:
        name_display = f"{p.get('name', 'N/A')} {'[DỰ BỊ]' if p.get('status') == 'Benched' else ''}"
        print(f"{p.get('player_id', ''):<9} | {name_display:<20} | {p.get('role', ''):<15} | {p.get('salary', 0):<12,.1f} | {p.get('status', 'Unknown')}")
    logging.info("Coach viewed the team roster.")

def sign_player(roster):
    """Thêm tuyển thủ mới."""
    pid = input("Nhập mã tuyển thủ: ").strip().upper()
    for p in roster:
        if p['player_id'] == pid:
            print(f"Lỗi: Mã tuyển thủ {pid} đã tồn tại.")
            logging.warning(f"Failed to sign player - Duplicate player ID {pid}")
            return
            
    name = input("Nhập tên tuyển thủ: ")
    role = input("Nhập vị trí thi đấu: ")
    
    while True:
        try:
            salary = float(input("Nhập mức lương hàng tháng: "))
            if salary <= 0:
                print("Lương phải là số dương.")
                continue
            break
        except ValueError:
            print("Lương phải là số. Vui lòng nhập lại.")
            logging.warning("Failed to sign player - Invalid salary input")
            
    roster.append({"player_id": pid, "name": name, "role": role, "salary": salary, "status": "Active"})
    print(f"Thành công: Đã chiêu mộ tuyển thủ {name}.")
    logging.info(f"Signed new player {name} with salary {salary}")

def calculate_actual_pay(player_dict):
    """Hàm phụ trợ tính lương thực nhận (Helper cho Unit Test)."""
    salary = player_dict.get('salary', 0)
    return salary if player_dict.get('status') == 'Active' else salary * 0.5

def update_player_status(roster):
    pid = input("Nhập mã tuyển thủ cần cập nhật: ").strip().upper()
    player = next((p for p in roster if p['player_id'] == pid), None)
    
    if not player:
        print(f"Không tìm thấy tuyển thủ mang mã {pid}.")
        logging.warning(f"Failed to update player - Player ID {pid} not found")
        return

    print(f"\nTuyển thủ: {player['name']}\nLương hiện tại: {player['salary']}\nTrạng thái: {player['status']}")
    choice = input("Bạn muốn cập nhật: 1. Lương | 2. Trạng thái\nChọn: ")
    
    if choice == '1':
        old_sal = player['salary']
        player['salary'] = float(input("Nhập mức lương mới: "))
        logging.info(f"Updated player {pid} salary from {old_sal} to {player['salary']}")
    elif choice == '2':
        state = input("Chọn trạng thái: 1. Active | 2. Benched\nChọn: ")
        player['status'] = "Active" if state == '1' else "Benched"
        logging.info(f"Updated status for player {pid}")

def generate_payroll_report(roster):
    print("\n--- BÁO CÁO QUỸ LƯƠNG ---")
    total = 0
    for p in roster:
        try:
            actual = calculate_actual_pay(p)
            print(f"{p['player_id']:<9} | {p['name']:<15} | {p['status']:<9} | {p['salary']:<12.1f} | {actual:<12.1f}")
            total += actual
        except KeyError as e:
            print("Lỗi: Một tuyển thủ đang bị thiếu dữ liệu.")
            logging.error(f"Missing key while generating payroll report: {e}")
    print(f"Tổng quỹ lương hàng tháng: {total}")
    logging.info(f"Generated monthly payroll report. Total: {total}")

# [Hàm main và logic menu tương tự...]