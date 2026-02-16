# 🍕 LEGACY Cafe Management System

A comprehensive Python-based cafe management system with an extensive menu covering beverages, food items, and desserts. This system allows customers to browse menus, place orders, and generate bills automatically.

## 📋 Features

- **Extensive Menu Categories**: 
  - ☕ Coffee (7 varieties with 3 sizes each)
  - 🍵 Tea (4 varieties with 3 sizes each)
  - 🥐 Pastries (5 items)
  - 🍰 Cakes (5 varieties)
  - 🥤 Smoothies (6 flavors)
  - 🥛 Shakes (6 flavors)
  - 🧃 Juices (5 types)
  - 🌯 Wraps (9 varieties)
  - 🥪 Sandwiches (7 types)
  - 🍦 Ice Cream (19 flavors)
  - 🍕 Pizza (12 varieties)
  - 🍝 Pasta (8 dishes)
  - 🍔 Burgers (20 varieties)
  - 🥤 Drinks (4 options)

- **Interactive Ordering System**: Browse through all menu categories and select multiple items
- **Automatic Bill Generation**: Calculates total amount with itemized breakdown
- **Multiple Order Support**: Place multiple orders in one session
- **User-Friendly Interface**: Simple command-line interface with clear prompts

## 🚀 Getting Started

### Prerequisites

- Python 3.x installed on your system

### Installation

1. Clone the repository:
```bash
git clone https://github.com/MUHAMMAD-DAWOOD1/Cafe_management_backend.git
cd Cafe_management_backend
```

2. Run the program:
```bash
python cafe.py
```

## 💻 Usage

1. **Launch the System**: Run the script to start the cafe management system
2. **Browse Menu**: All available items with prices (in PKR) will be displayed
3. **Place Order**: 
   - Enter items from each category when prompted
   - Separate multiple items with commas
   - Type `.` to skip a category or finish ordering
4. **View Bill**: Automatically generated bill with total amount
5. **Continue or Exit**: Choose to place another order or exit the system

### Example Order Flow

```
Welcome to the LEGACY Cafe!

--- Coffee Menu ---
espresso s: 400 PKR
cappuccino m: 550 PKR
...

Enter the items you want to order from coffee menu: cappuccino m, latte l
Enter the items you want to order from tea menu: .
Enter the items you want to order from pastry menu: croissant, brownie
...

----- BILL -----
cappuccino m: 550 PKR
latte l: 650 PKR
croissant: 400 PKR
brownie: 280 PKR
Total Amount: 1880 PKR
----------------
```

## 📊 Menu Highlights

### Popular Items

| Category | Item | Price (PKR) |
|----------|------|-------------|
| Coffee | Cappuccino (M) | 550 |
| Pizza | Supreme Pizza | 1200 |
| Burger | Triple Decker Burger | 1000 |
| Ice Cream | Ferrero Rocher | 1200 |
| Wrap | Shawarma Wrap | 750 |

## 🛠️ Technical Details

- **Language**: Python 3
- **Data Structure**: Dictionary-based menu system
- **Input Handling**: Case-insensitive with whitespace trimming
- **Currency**: Pakistani Rupees (PKR)

## 📝 Code Structure

```
cafe.py
├── Menu Dictionaries (14 categories)
├── display_menu() - Displays all available items
├── take_order() - Interactive order placement
├── generate_bill() - Bill calculation and display
└── cafe_system() - Main program loop
```

## 🔄 Future Enhancements

- [ ] Add quantity selection for items
- [ ] Implement discount/coupon system
- [ ] Add order history tracking
- [ ] Database integration for persistent storage
- [ ] GUI interface using Tkinter or PyQt
- [ ] Export bills to PDF/text files
- [ ] Admin panel for menu management
- [ ] Multi-language support

## 👨‍💻 Author

**Muhammad Dawood**
- GitHub: [@MUHAMMAD-DAWOOD1](https://github.com/MUHAMMAD-DAWOOD1)

## 📄 License

This project is open source and available under the [MIT License](LICENSE).

## 🤝 Contributing

Contributions, issues, and feature requests are welcome! Feel free to check the [issues page](https://github.com/MUHAMMAD-DAWOOD1/Cafe_management_backend/issues).

## ⭐ Show Your Support

Give a ⭐️ if this project helped you!

---

**Made with ❤️ for cafe management**
