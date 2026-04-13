A simple **text-based adventure game** built in Python where the player makes choices to find hidden treasure.

This project is designed for beginners to practice:
- Conditional statements (`if / elif / else`)
- Nested decision-making
- User input handling
- Basic game logic

---

## 🎯 Objective

Your mission is to **find the treasure** by making the correct choices.  
One wrong decision → **Game Over**.

---

## 🚀 How the Game Works

The game follows a decision tree with 3 main stages:

### 1️⃣ Crossroad
- Choose:
  - `"left"` → continue game
  - `"right"` → fall into a hole → ❌ Game Over

---

### 2️⃣ Lake Decision
- Choose:
  - `"wait"` → safely reach island
  - `"swim"` → attacked by trout → ❌ Game Over

---

### 3️⃣ Door Selection
- Choose:
  - `"red"` → burned by fire → ❌ Game Over
  - `"blue"` → eaten by beasts → ❌ Game Over
  - `"yellow"` → 🎉 YOU WIN!
  - any other input → ❌ Game Over

---

## ▶️ How to Run

1. Make sure Python is installed
2. Save file as `treasure_island.py`
3. Run:

```bash
python treasure_island.py


🧾 Example Gameplay
welcome to the treasure island
Your mission is to find the treasure

You're at a crossroad. Type "left" or "right": left
You've come to a lake... Type 'wait' or 'swim': wait
There is a house with 3 doors...: yellow

YOU WIN! YOU FOUND THE TREASURE!

🧩 Game Logic Structure
Start
 ├── Right → ❌ Game Over
 └── Left
      ├── Swim → ❌ Game Over
      └── Wait
           ├── Red → ❌ Game Over
           ├── Blue → ❌ Game Over
           ├── Yellow → 🎉 Win
           └── Invalid → ❌ Game Over

📄 License

Free to use for learning and modification.


---

### Straight feedback (no sugarcoating)
This is a **basic beginner-level logic project**. It’s fine for learning, but:
- No modular structure  
- No scalability  
- No real-world application  

If you want to make this actually impressive:
👉 Turn it into:
- A **GUI game (Tkinter)**  
- Or a **web-based interactive game (Flask + HTML)**  
- Or add **levels, inventory, and state management**

If you want, I can upgrade this into a **real mini-game project** next.