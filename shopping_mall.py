"""
Shopping Mall System - Zudio-like Mall
A simple shopping mall application with product catalog, shopping cart, and checkout
"""

from datetime import datetime
from typing import List, Dict, Optional


class Product:
    """Represents a product in the mall"""
    
    def __init__(self, product_id: int, name: str, category: str, price: float, stock: int, brand: str):
        self.product_id = product_id
        self.name = name
        self.category = category
        self.price = price
        self.stock = stock
        self.brand = brand
    
    def __str__(self):
        return f"[{self.product_id}] {self.name} by {self.brand} - ₹{self.price} (Stock: {self.stock})"
    
    def reduce_stock(self, quantity: int):
        """Reduce stock after purchase"""
        if quantity <= self.stock:
            self.stock -= quantity
            return True
        return False


class CartItem:
    """Represents an item in the shopping cart"""
    
    def __init__(self, product: Product, quantity: int):
        self.product = product
        self.quantity = quantity
    
    def get_total(self):
        """Calculate total price for this cart item"""
        return self.product.price * self.quantity
    
    def __str__(self):
        return f"{self.product.name} x{self.quantity} = ₹{self.get_total():.2f}"


class ShoppingCart:
    """Manages the shopping cart"""
    
    def __init__(self):
        self.items: List[CartItem] = []
    
    def add_item(self, product: Product, quantity: int):
        """Add product to cart"""
        if product.stock < quantity:
            print(f"❌ Not enough stock for {product.name}. Available: {product.stock}")
            return False
        
        # Check if product already in cart
        for item in self.items:
            if item.product.product_id == product.product_id:
                item.quantity += quantity
                print(f"✅ Updated quantity of {product.name} to {item.quantity}")
                return True
        
        # Add new item
        self.items.append(CartItem(product, quantity))
        print(f"✅ Added {quantity} x {product.name} to cart")
        return True
    
    def remove_item(self, product_id: int):
        """Remove product from cart"""
        self.items = [item for item in self.items if item.product.product_id != product_id]
        print(f"✅ Item removed from cart")
    
    def update_quantity(self, product_id: int, quantity: int):
        """Update quantity of product in cart"""
        for item in self.items:
            if item.product.product_id == product_id:
                if quantity <= 0:
                    self.remove_item(product_id)
                else:
                    item.quantity = quantity
                    print(f"✅ Updated quantity to {quantity}")
                return True
        print("❌ Product not found in cart")
        return False
    
    def get_total(self):
        """Calculate total cart value"""
        return sum(item.get_total() for item in self.items)
    
    def get_item_count(self):
        """Get total items in cart"""
        return sum(item.quantity for item in self.items)
    
    def display_cart(self):
        """Display cart contents"""
        if not self.items:
            print("🛒 Your cart is empty")
            return
        
        print("\n" + "="*60)
        print("🛒 SHOPPING CART")
        print("="*60)
        for i, item in enumerate(self.items, 1):
            print(f"{i}. {item}")
        print("-"*60)
        print(f"Total Items: {self.get_item_count()}")
        print(f"Total Amount: ₹{self.get_total():.2f}")
        print("="*60 + "\n")
    
    def clear_cart(self):
        """Clear all items from cart"""
        self.items.clear()
        print("✅ Cart cleared")


class Customer:
    """Represents a customer"""
    
    def __init__(self, customer_id: int, name: str, email: str):
        self.customer_id = customer_id
        self.name = name
        self.email = email
        self.cart = ShoppingCart()
        self.purchase_history: List[Dict] = []
    
    def __str__(self):
        return f"Customer: {self.name} ({self.email})"


class Order:
    """Represents an order"""
    
    def __init__(self, order_id: int, customer: Customer, items: List[CartItem], total: float):
        self.order_id = order_id
        self.customer = customer
        self.items = items
        self.total = total
        self.order_date = datetime.now()
        self.status = "Confirmed"
    
    def display_invoice(self):
        """Display order invoice"""
        print("\n" + "="*60)
        print("📄 ORDER INVOICE")
        print("="*60)
        print(f"Order ID: #{self.order_id}")
        print(f"Date: {self.order_date.strftime('%d-%m-%Y %H:%M:%S')}")
        print(f"Customer: {self.customer.name}")
        print(f"Email: {self.customer.email}")
        print("-"*60)
        print("Items:")
        for item in self.items:
            print(f"  • {item.product.name} x{item.quantity} = ₹{item.get_total():.2f}")
        print("-"*60)
        print(f"Total Amount: ₹{self.total:.2f}")
        print(f"Status: {self.status}")
        print("="*60)
        print("Thank you for shopping at Zudio Mall! 🛍️\n")


class ShoppingMall:
    """Main shopping mall system"""
    
    def __init__(self, mall_name: str):
        self.mall_name = mall_name
        self.products: Dict[int, Product] = {}
        self.customers: Dict[int, Customer] = {}
        self.orders: List[Order] = []
        self.next_product_id = 1
        self.next_customer_id = 1
        self.next_order_id = 1
    
    def add_product(self, name: str, category: str, price: float, stock: int, brand: str):
        """Add product to mall"""
        product = Product(self.next_product_id, name, category, price, stock, brand)
        self.products[self.next_product_id] = product
        self.next_product_id += 1
        print(f"✅ Product added: {product}")
        return product
    
    def register_customer(self, name: str, email: str):
        """Register a new customer"""
        customer = Customer(self.next_customer_id, name, email)
        self.customers[self.next_customer_id] = customer
        self.next_customer_id += 1
        print(f"✅ Customer registered: {customer}")
        return customer
    
    def display_products(self, category: Optional[str] = None):
        """Display all products or by category"""
        if category:
            products = [p for p in self.products.values() if p.category.lower() == category.lower()]
            print(f"\n📦 Products in {category}:")
        else:
            products = list(self.products.values())
            print(f"\n📦 All Products in {self.mall_name}:")
        
        if not products:
            print("No products found")
            return
        
        print("="*60)
        for product in products:
            print(product)
        print("="*60 + "\n")
    
    def checkout(self, customer: Customer):
        """Process checkout for customer"""
        if not customer.cart.items:
            print("❌ Cart is empty. Add items before checkout.")
            return None
        
        # Reduce stock for each item
        for item in customer.cart.items:
            item.product.reduce_stock(item.quantity)
        
        # Create order
        order = Order(
            self.next_order_id,
            customer,
            customer.cart.items.copy(),
            customer.cart.get_total()
        )
        self.orders.append(order)
        self.next_order_id += 1
        
        # Update customer history
        customer.purchase_history.append({
            'order_id': order.order_id,
            'total': order.total,
            'date': order.order_date,
            'items_count': customer.cart.get_item_count()
        })
        
        # Clear cart
        customer.cart.clear_cart()
        
        # Display invoice
        order.display_invoice()
        return order
    
    def get_sales_report(self):
        """Display sales report"""
        if not self.orders:
            print("No orders yet")
            return
        
        total_revenue = sum(order.total for order in self.orders)
        total_orders = len(self.orders)
        
        print("\n" + "="*60)
        print("📊 SALES REPORT")
        print("="*60)
        print(f"Total Orders: {total_orders}")
        print(f"Total Revenue: ₹{total_revenue:.2f}")
        print(f"Average Order Value: ₹{total_revenue/total_orders:.2f}")
        print("-"*60)
        print("Recent Orders:")
        for order in self.orders[-5:]:
            print(f"  Order #{order.order_id} - ₹{order.total:.2f} ({order.order_date.strftime('%d-%m-%Y')})")
        print("="*60 + "\n")


# ==================== DEMO USAGE ====================

def main():
    """Main function to demonstrate the shopping mall system"""
    
    # Create shopping mall
    mall = ShoppingMall("Zudio Mall")
    print(f"\n🏬 Welcome to {mall.mall_name}!\n")
    
    # Add products
    print("📦 Loading Products...\n")
    mall.add_product("Casual Shirt", "Mens", 799, 50, "Zudio")
    mall.add_product("Denim Jeans", "Mens", 1299, 40, "Zudio")
    mall.add_product("Summer Dress", "Womens", 1199, 35, "Zudio")
    mall.add_product("Sports T-Shirt", "Unisex", 599, 60, "Zudio")
    mall.add_product("Jacket", "Mens", 2499, 20, "Zudio")
    mall.add_product("Crop Top", "Womens", 699, 45, "Zudio")
    
    # Register customer
    print("\n👤 Registering Customer...\n")
    customer = mall.register_customer("Priya Singh", "priya.singh@email.com")
    
    # Display products
    mall.display_products()
    mall.display_products("Mens")
    
    # Add items to cart
    print("🛒 Adding items to cart...\n")
    customer.cart.add_item(mall.products[1], 2)  # 2 Casual Shirts
    customer.cart.add_item(mall.products[2], 1)  # 1 Denim Jeans
    customer.cart.add_item(mall.products[3], 3)  # 3 Sports T-Shirts
    
    # Display cart
    customer.cart.display_cart()
    
    # Update quantity
    print("Updating quantity...\n")
    customer.cart.update_quantity(1, 1)
    
    # Display updated cart
    customer.cart.display_cart()
    
    # Checkout
    print("💳 Processing Checkout...\n")
    mall.checkout(customer)
    
    # Sales report
    mall.get_sales_report()
    
    # Another customer
    print("\n" + "="*60)
    customer2 = mall.register_customer("Rahul Gupta", "rahul.gupta@email.com")
    print("="*60 + "\n")
    
    customer2.cart.add_item(mall.products[4], 1)  # 1 Jacket
    customer2.cart.add_item(mall.products[6], 2)  # 2 Crop Tops
    customer2.cart.display_cart()
    mall.checkout(customer2)
    
    # Final sales report
    mall.get_sales_report()


if __name__ == "__main__":
    main()
