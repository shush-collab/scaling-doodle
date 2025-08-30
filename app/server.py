from flask import Flask, jsonify, render_template
from models import db, Product
from products import get_products_list

app = Flask(__name__)
app.config['SQLALCHEMY_DATABASE_URI'] = 'sqlite:///database.db'
app.config['SQLALCHEMY_TRACK_MODIFICATIONS'] = False

db.init_app(app)

@app.route("/")
@app.route('/<name>')
def home(name='Guest'):
    return render_template('index.html', name=name)

def populate_db():
    with app.app_context():
        db.create_all()
        if Product.query.count() == 0:
            for product in get_products_list():
                db.session.add(Product(**product))
            db.session.commit()


if __name__ == '__main__':
    populate_db()
