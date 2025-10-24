import sys
from PySide6.QtWidgets import (
    QApplication,
    QWidget,
    QPushButton,
    QLabel,
    QTextEdit,
    QVBoxLayout,
    QHBoxLayout
)

# ------------------
# Global state
# ------------------
current_order = []  # list of (item_name, price) tuples

menu = {
    "Burger": 8.99,
    "Pizza": 12.99,
    "Salad": 6.50,
    "Fries": 3.50,
    "Drink": 2.99
}

# ------------------
# Functions required by assignment
# ------------------

def add_to_order(item, price):
    """
    Add an item (name + price) to the current order list
    and then refresh the display.
    """
    current_order.append((item, price))
    update_display()


def calculate_subtotal():
    """
    Return subtotal = sum of prices for all items in current_order.
    """
    return sum(price for (_, price) in current_order)


def calculate_tax(subtotal):
    """
    Return 6% tax on the subtotal.
    """
    return subtotal * 0.06


def calculate_total():
    """
    Return subtotal + tax.
    """
    subtotal = calculate_subtotal()
    tax = calculate_tax(subtotal)
    return subtotal + tax


def update_display():
    """
    Update:
      - order_display QTextEdit with line items
      - subtotal_label, tax_label, total_label
    """
    # 1. Build the order text
    lines = []
    for item, price in current_order:
        lines.append(f"{item} - ${price:.2f}")
    order_text = "\n".join(lines)
    order_display.setText(order_text)

    # 2. Update money labels
    subtotal_val = calculate_subtotal()
    tax_val = calculate_tax(subtotal_val)
    total_val = subtotal_val + tax_val

    subtotal_label.setText(f"Subtotal: ${subtotal_val:.2f}")
    tax_label.setText(f"Tax (6%): ${tax_val:.2f}")
    total_label.setText(f"Total: ${total_val:.2f}")


def clear_order():
    """
    Clear the order list and reset the display.
    """
    current_order.clear()
    update_display()


# ------------------
# Button click handlers for each item
# ------------------

def on_burger_clicked():
    add_to_order("Burger", menu["Burger"])

def on_pizza_clicked():
    add_to_order("Pizza", menu["Pizza"])

def on_salad_clicked():
    add_to_order("Salad", menu["Salad"])

def on_fries_clicked():
    add_to_order("Fries", menu["Fries"])

def on_drink_clicked():
    add_to_order("Drink", menu["Drink"])


# ------------------
# Build the UI
# ------------------

app = QApplication(sys.argv)
window = QWidget()
window.setWindowTitle("Restaurant Ordering System")

# Menu buttons row
burger_btn = QPushButton(f"Burger (${menu['Burger']:.2f})")
pizza_btn = QPushButton(f"Pizza (${menu['Pizza']:.2f})")
salad_btn = QPushButton(f"Salad (${menu['Salad']:.2f})")
fries_btn = QPushButton(f"Fries (${menu['Fries']:.2f})")
drink_btn = QPushButton(f"Drink (${menu['Drink']:.2f})")

burger_btn.clicked.connect(on_burger_clicked)
pizza_btn.clicked.connect(on_pizza_clicked)
salad_btn.clicked.connect(on_salad_clicked)
fries_btn.clicked.connect(on_fries_clicked)
drink_btn.clicked.connect(on_drink_clicked)

# Text area to show current order
order_display = QTextEdit()
order_display.setReadOnly(True)

# Labels for subtotal / tax / total
subtotal_label = QLabel("Subtotal: $0.00")
tax_label = QLabel("Tax (6%): $0.00")
total_label = QLabel("Total: $0.00")

# Clear order button
clear_btn = QPushButton("Clear Order")
clear_btn.clicked.connect(clear_order)

# Layouts
main_layout = QVBoxLayout()

menu_layout = QHBoxLayout()
menu_layout.addWidget(burger_btn)
menu_layout.addWidget(pizza_btn)
menu_layout.addWidget(salad_btn)
menu_layout.addWidget(fries_btn)
menu_layout.addWidget(drink_btn)

main_layout.addLayout(menu_layout)

main_layout.addWidget(QLabel("Current Order:"))
main_layout.addWidget(order_display)

main_layout.addWidget(subtotal_label)
main_layout.addWidget(tax_label)
main_layout.addWidget(total_label)

main_layout.addWidget(clear_btn)

window.setLayout(main_layout)
window.show()

# Make sure labels are correct initially
update_display()

sys.exit(app.exec())
