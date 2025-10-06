import random
import time
import sys

# Hiệu ứng in chữ chậm cho vui
def slow_print(text, delay=0.03):
    for c in text:
        sys.stdout.write(c)
        sys.stdout.flush()
        time.sleep(delay)
    print()

# Mở đầu
slow_print("🌕🎑 CHÀO MỪNG BẠN ĐẾN VỚI TRÒ CHƠI TRUNG THU VUI VẺ 🎑🌕", 0.05)
time.sleep(1)

questions = [
    {
        "question": "Trung Thu diễn ra vào ngày nào âm lịch?",
        "correct": "15/8",
        "options": ["15/8", "1/1", "5/5", "30/12"]
    },
    {
        "question": "Nhân vật nào thường gắn liền với cây đa trong truyền thuyết Trung Thu?",
        "correct": "Chú Cuội",
        "options": ["Chú Cuội", "Hằng Nga", "Thỏ Ngọc", "Ông Táo"]
    },
    {
        "question": "Người tạo ra trò chơi này có đẹp zai không?",
        "correct": "Tất cả đều đúng 💯",
        "options": ["Cực phẩm luôn 😁", "Rất đẹp zai 😎", "Đẹp trai nhất vũ trụ 🪐", "Tất cả đều đúng 💯"]
    }
]

random.shuffle(questions)
score = 0

for i, q in enumerate(questions, 1):
    slow_print(f"\n🎯 Câu {i}: {q['question']}", 0.04)
    shuffled = q["options"].copy()
    random.shuffle(shuffled)
    letters = ["A", "B", "C", "D"]
    mix = dict(zip(letters, shuffled))
    for k, v in mix.items():
        slow_print(f"{k}. {v}", 0.02)

    # Xử lý input
    while True:
        ans = input("👉 Chọn đáp án (A/B/C/D): ").upper()
        if ans in mix:
            break
        print("⚠️ Vui lòng nhập A, B, C hoặc D nha!")

    if mix[ans] == q["correct"]:
        slow_print("✅ Chính xác! Bạn đúng là chuyên gia Trung Thu 🎉", 0.03)
        score += 1
    else:
        slow_print(f"❌ Sai rồi! Đáp án đúng là: {q['correct']}", 0.03)
    time.sleep(1)

# Kết quả
print("\n" + "="*50)
slow_print(f"🎊 KẾT QUẢ 🎊", 0.05)
slow_print(f"🌟 Bạn trả lời đúng {score}/{len(questions)} câu! 🌟", 0.04)

# Bánh trung thu xịn sò hơn 🍪
time.sleep(1)
slow_print("\n🥮 Tặng bạn một chiếc BÁNH TRUNG THU SIÊU ĐẸP 🥮\n", 0.05)
print("""
          ████████████████████
       ████░░░░░░░░░░░░░░░░████
     ███░░░░░░░░░░░░░░░░░░░░░███
    ██░░░░░░░░░░████░░░░░░░░░░██
   ██░░░░░░░░░████████░░░░░░░░██
   ██░░░░░░░██░░🍂░░🍂░░██░░░░
   ██░░░░░░░██░░██░░██░░██░░░░██
   ██░░░░░░░░░██████████░░░░░░██
    ██░░░░░░░░░░░░░░░░░░░░░░██
     ███░░░░░░░░░░░░░░░░░░███
       ████░░░░░░░░░░░░░░██
          ██████████████████
""")

# Lời kết
slow_print("🌕 Trung Thu vui vẻ nhaaa! 🌕", 0.05)
input("\nNhập số tài khoản để nhận bánh trung thu 💰: ")
slow_print("💖 Bánh trung thu đã được chuyển tới bạn trong mơ! Ngủ ngon và Trung Thu ấm áp 🎑✨", 0.04)

