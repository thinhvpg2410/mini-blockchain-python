import hashlib
import json
import time
from datetime import datetime

class Block:
    def __init__(self, index, data, previous_hash):
        self.index = index
        self.timestamp = datetime.now().isoformat()
        self.data = data
        self.previous_hash = previous_hash
        self.nonce = 0
        self.hash = self.calculate_hash()

    def calculate_hash(self):
        content = json.dumps({
            "index": self.index,
            "timestamp": self.timestamp,
            "data": self.data,
            "previous_hash": self.previous_hash,
            "nonce": self.nonce
        }, sort_keys=True)
        return hashlib.sha256(content.encode()).hexdigest()
    def mine(self, difficulty=2):
        target = "0" * difficulty
        attempts = 0
        start = time.time()
        while not self.hash.startswith(target):
            self.nonce += 1
            self.hash = self.calculate_hash()
            attempts   += 1
 
        elapsed = time.time() - start
        print(f"  ✓ Mined!  nonce={self.nonce:,}  "
              f"attempts={attempts:,}  time={elapsed:.3f}s")
        print(f"  hash: {self.hash}")
    
    def __repr__(self) -> str:
        return (
            f"Block(#{self.index} | data='{self.data}' | "
            f"nonce={self.nonce} | hash={self.hash[:16]}...)"
        )

class Blockchain:
    def __init__(self, difficulty: int = 3):
        self.difficulty = difficulty
        self.chain: list[Block] = [self.create_genesis_block()]
        
    def create_genesis_block(self):
        return Block(0, "Genesis Block", 0)
    
    def get_lastest_block(self):
        return self.chain[-1]
    
    def add_block(self, data):
        prev = self.get_lastest_block()
        new_block = Block(
            index = prev.index + 1,
            data = data,
            previous_hash = prev.hash
        )
        print(f"\n⛏  Đang đào Block #{new_block.index}  "
              f"(difficulty={self.difficulty})...")
        new_block.mine(self.difficulty)
        self.chain.append(new_block)
        return new_block
    
    def is_valid(self):
        for i in range(1, len(self.chain)):
            cur = self.chain[i]
            prev = self.chain[i-1]
            
            if cur.hash != cur.calculate_hash(): 
                print(f"  ✗ Block #{cur.index}: hash không khớp nội dung!")
                return False
            
            if cur.previous_hash != prev.hash:
                print(f"  ✗ Block #{cur.index}: previous_hash không khớp "
                      f"hash của Block #{prev.index}!")
                return False
        return True
    
    def print_chain(self):
        print("\n" + "═" * 60)
        print("  BLOCKCHAIN")
        print("═" * 60)
        for b in self.chain:
            print(f"\n  Block #{b.index}")
            print(f"  {'─' * 40}")
            print(f"  data          : {b.data}")
            print(f"  timestamp     : {b.timestamp}")
            print(f"  nonce         : {b.nonce:,}")
            prev_display = str(b.previous_hash)
            print(f"  previous_hash : {prev_display[:32]}{'...' if len(prev_display) > 32 else ''}")
            print(f"  hash          : {b.hash}")
        print("\n" + "═" * 60)
 
 
 
 
def demo_basic():
    print("\n" + "━" * 60)
    print("  DEMO 1 — Tạo blockchain & thêm giao dịch")
    print("━" * 60)
 
    bc = Blockchain(difficulty=4)
 
    bc.add_block("Alice  → Bob   : 5 ETH")
    bc.add_block("Bob    → Carol : 2 ETH")
    bc.add_block("Carol  → Dave  : 1 ETH")
 
    bc.print_chain()
 
    print("\n  Kiểm tra chain hợp lệ...")
    valid = bc.is_valid()
    print(f"  Kết quả: {'✓ HỢP LỆ' if valid else '✗ KHÔNG HỢP LỆ'}")
    return bc
 
 
def demo_tamper(bc: Blockchain):
    print("\n" + "━" * 60)
    print("  DEMO 2 — Tấn công giả mạo giao dịch")
    print("━" * 60)
 
    print("\n  Trước khi tấn công:")
    print(f"  Block #1 data : '{bc.chain[1].data}'")
    print(f"  Chain hợp lệ  : {bc.is_valid()}")
 
    print("\n  [ATTACK] Sửa Block #1: Alice gửi 9999 ETH thay vì 5 ETH...")
    bc.chain[1].data = "Alice  → Bob   : 9999 ETH"  # giả mạo!
 
    print("\n  Sau khi tấn công:")
    print(f"  Block #1 data     : '{bc.chain[1].data}'")
    print(f"  Hash lưu trong block : {bc.chain[1].hash[:48]}...")
    print(f"  Hash tính lại từ data: {bc.chain[1].calculate_hash()[:48]}...")
    print(f"\n  Chain hợp lệ  : {bc.is_valid()}")
    print("\n  → Hash không còn khớp → chain báo INVALID ngay lập tức.")
    print("  → Kẻ tấn công phải đào lại Block #1 VÀ tất cả block sau,")
    print("    nhanh hơn toàn bộ mạng thật — gần như bất khả thi.")
 
 
def demo_difficulty():
    print("\n" + "━" * 60)
    print("  DEMO 3 — So sánh thời gian đào theo độ khó")
    print("━" * 60)
 
    for d in [1, 2, 3, 4, 5, 6, 7]:
        b = Block(0, f"difficulty={d} test", "0")
        t0 = time.time()
        b.mine(d)
        elapsed = time.time() - t0
        print(f"  difficulty={d}  →  {elapsed:.4f}s  "
              f"(nonce={b.nonce:,})")
 
    print("\n  Mỗi bậc độ khó tăng thêm ~16× số lần thử trung bình.")
    print("  Bitcoin mainnet hiện tại: ~77 số '0' đầu (hex difficulty).")


if __name__ == "__main__":
    print("╔══════════════════════════════════════════════════════╗")
    print("║          MINI BLOCKCHAIN — Python Demo               ║")
    print("╚══════════════════════════════════════════════════════╝")
 
    # Demo 1: tạo chain
    bc = demo_basic()
 
    # Demo 2: giả mạo
    demo_tamper(bc)
 
    # Demo 3: so sánh độ khó
    demo_difficulty()
 
