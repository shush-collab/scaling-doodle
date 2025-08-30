from flask import Flask
from models import db, Product

app = Flask(__name__)
app.config['SQLALCHEMY_DATABASE_URI'] = 'sqlite:///database.db'
app.config['SQLALCHEMY_TRACK_MODIFICATIONS'] = False

db.init_app(app)

# Sample data for the database
products = [
    {"name": "Laptop Lenovo", "description": "Powerful laptop for work", "price": 750.99, "stock": 10, "category": "Electronics"},
    {"name": "Smartphone Samsung", "description": "Flagship smartphone", "price": 999.99, "stock": 15, "category": "Electronics"},
    {"name": "Philips Coffee Maker", "description": "Automatic coffee maker", "price": 129.99, "stock": 7, "category": "Home Appliances"},
    {"name": "Sony Headphones", "description": "Wireless noise-canceling headphones", "price": 199.99, "stock": 20, "category": "Accessories"},
    {"name": "Book 'Python for Everyone'", "description": "Python programming guide", "price": 29.99, "stock": 50, "category": "Books"},
]

with app.app_context():
    db.create_all()
    for product in products:
        new_product = Product(**product)
        db.session.add(new_product)
    db.session.commit()
    print("Data successfully added to the database!")
