from flask import Flask, render_template, request, jsonify
from flask_socketio import SocketIO, emit
from flask_cors import CORS
from models import db, Restaurant, MenuItem, Order, OrderItem, DeliveryTracking
from datetime import datetime
import os

app = Flask(__name__)
app.config['SECRET_KEY'] = 'your-secret-key-here'
app.config['SQLALCHEMY_DATABASE_URI'] = 'sqlite:///food_delivery.db'
app.config['SQLALCHEMY_TRACK_MODIFICATIONS'] = False

db.init_app(app)
CORS(app)
socketio = SocketIO(app, cors_allowed_origins="*")

# Routes
@app.route('/')
def index():
    return render_template('index.html')

@app.route('/restaurant/<int:restaurant_id>')
def restaurant_menu(restaurant_id):
    return render_template('menu.html', restaurant_id=restaurant_id)

@app.route('/cart')
def cart():
    return render_template('cart.html')

@app.route('/checkout')
def checkout():
    return render_template('checkout.html')

@app.route('/track/<int:order_id>')
def track_order(order_id):
    return render_template('track.html', order_id=order_id)

@app.route('/driver')
def driver_dashboard():
    return render_template('driver.html')

# API Routes
@app.route('/api/restaurants', methods=['GET'])
def get_restaurants():
    restaurants = Restaurant.query.all()
    return jsonify([r.to_dict() for r in restaurants])

@app.route('/api/restaurant/<int:restaurant_id>', methods=['GET'])
def get_restaurant(restaurant_id):
    restaurant = Restaurant.query.get_or_404(restaurant_id)
    return jsonify(restaurant.to_dict())

@app.route('/api/restaurant/<int:restaurant_id>/menu', methods=['GET'])
def get_menu(restaurant_id):
    menu_items = MenuItem.query.filter_by(restaurant_id=restaurant_id).all()
    return jsonify([item.to_dict() for item in menu_items])

@app.route('/api/orders', methods=['POST'])
def create_order():
    data = request.json
    
    order = Order(
        customer_name=data['customer_name'],
        customer_phone=data['customer_phone'],
        delivery_address=data['delivery_address'],
        delivery_lat=data.get('delivery_lat'),
        delivery_lng=data.get('delivery_lng'),
        total_amount=data['total_amount'],
        status='pending'
    )
    
    db.session.add(order)
    db.session.flush()
    
    for item in data['items']:
        order_item = OrderItem(
            order_id=order.id,
            menu_item_id=item['menu_item_id'],
            quantity=item['quantity'],
            price=item['price']
        )
        db.session.add(order_item)
    
    tracking = DeliveryTracking(
        order_id=order.id,
        driver_name='Assigning driver...',
        estimated_time='Calculating...'
    )
    db.session.add(tracking)
    
    db.session.commit()
    
    return jsonify({'order_id': order.id, 'message': 'Order placed successfully'}), 201

@app.route('/api/order/<int:order_id>', methods=['GET'])
def get_order(order_id):
    order = Order.query.get_or_404(order_id)
    return jsonify(order.to_dict())

@app.route('/api/order/<int:order_id>/tracking', methods=['GET'])
def get_tracking(order_id):
    tracking = DeliveryTracking.query.filter_by(order_id=order_id).first()
    if tracking:
        return jsonify(tracking.to_dict())
    return jsonify({'message': 'Tracking not available'}), 404

@app.route('/api/order/<int:order_id>/status', methods=['PUT'])
def update_order_status(order_id):
    data = request.json
    order = Order.query.get_or_404(order_id)
    order.status = data['status']
    db.session.commit()
    
    socketio.emit('order_status_update', {
        'order_id': order_id,
        'status': data['status']
    }, room=f'order_{order_id}')
    
    return jsonify({'message': 'Status updated'})

@app.route('/api/tracking/<int:order_id>/location', methods=['PUT'])
def update_location(order_id):
    data = request.json
    tracking = DeliveryTracking.query.filter_by(order_id=order_id).first()
    
    if tracking:
        tracking.current_lat = data['lat']
        tracking.current_lng = data['lng']
        tracking.estimated_time = data.get('estimated_time', tracking.estimated_time)
        tracking.driver_name = data.get('driver_name', tracking.driver_name)
        tracking.driver_phone = data.get('driver_phone', tracking.driver_phone)
        tracking.last_updated = datetime.utcnow()
        db.session.commit()
        
        socketio.emit('location_update', {
            'order_id': order_id,
            'lat': tracking.current_lat,
            'lng': tracking.current_lng,
            'estimated_time': tracking.estimated_time,
            'driver_name': tracking.driver_name
        }, room=f'order_{order_id}')
        
        return jsonify({'message': 'Location updated'})
    
    return jsonify({'message': 'Tracking not found'}), 404

# WebSocket Events
@socketio.on('join_order')
def handle_join_order(data):
    order_id = data['order_id']
    from flask_socketio import join_room
    join_room(f'order_{order_id}')
    emit('joined', {'order_id': order_id})

@socketio.on('leave_order')
def handle_leave_order(data):
    order_id = data['order_id']
    from flask_socketio import leave_room
    leave_room(f'order_{order_id}')

def init_db():
    with app.app_context():
        db.create_all()
        
        if Restaurant.query.count() == 0:
            restaurants = [
                Restaurant(
                    name='Pizza Palace',
                    description='Authentic Italian pizzas with fresh ingredients',
                    image_url='https://images.unsplash.com/photo-1513104890138-7c749659a591?w=500',
                    rating=4.5,
                    delivery_time='30-40 min',
                    cuisine_type='Italian'
                ),
                Restaurant(
                    name='Burger House',
                    description='Juicy burgers and crispy fries',
                    image_url='https://images.unsplash.com/photo-1568901346375-23c9450c58cd?w=500',
                    rating=4.3,
                    delivery_time='25-35 min',
                    cuisine_type='American'
                ),
                Restaurant(
                    name='Sushi Express',
                    description='Fresh sushi and Japanese cuisine',
                    image_url='https://images.unsplash.com/photo-1579584425555-c3ce17fd4351?w=500',
                    rating=4.7,
                    delivery_time='35-45 min',
                    cuisine_type='Japanese'
                ),
                Restaurant(
                    name='Taco Fiesta',
                    description='Authentic Mexican tacos and burritos',
                    image_url='https://images.unsplash.com/photo-1565299585323-38d6b0865b47?w=500',
                    rating=4.4,
                    delivery_time='20-30 min',
                    cuisine_type='Mexican'
                )
            ]
            
            for restaurant in restaurants:
                db.session.add(restaurant)
            
            db.session.commit()
            
            menu_items = [
                MenuItem(restaurant_id=1, name='Margherita Pizza', description='Classic tomato and mozzarella', price=12.99, category='Pizza', is_vegetarian=True, image_url='https://images.unsplash.com/photo-1574071318508-1cdbab80d002?w=300'),
                MenuItem(restaurant_id=1, name='Pepperoni Pizza', description='Loaded with pepperoni', price=14.99, category='Pizza', image_url='https://images.unsplash.com/photo-1628840042765-356cda07504e?w=300'),
                MenuItem(restaurant_id=1, name='Veggie Supreme', description='Fresh vegetables and cheese', price=13.99, category='Pizza', is_vegetarian=True, image_url='https://images.unsplash.com/photo-1511689660979-10d2b1aada49?w=300'),
                
                MenuItem(restaurant_id=2, name='Classic Burger', description='Beef patty with lettuce and tomato', price=9.99, category='Burgers', image_url='https://images.unsplash.com/photo-1568901346375-23c9450c58cd?w=300'),
                MenuItem(restaurant_id=2, name='Cheese Burger', description='Double cheese and beef', price=11.99, category='Burgers', image_url='https://images.unsplash.com/photo-1550547660-d9450f859349?w=300'),
                MenuItem(restaurant_id=2, name='Veggie Burger', description='Plant-based patty', price=10.99, category='Burgers', is_vegetarian=True, image_url='https://images.unsplash.com/photo-1520072959219-c595dc870360?w=300'),
                
                MenuItem(restaurant_id=3, name='California Roll', description='Crab, avocado, cucumber', price=8.99, category='Sushi', image_url='https://images.unsplash.com/photo-1579584425555-c3ce17fd4351?w=300'),
                MenuItem(restaurant_id=3, name='Salmon Nigiri', description='Fresh salmon on rice', price=10.99, category='Sushi', image_url='https://images.unsplash.com/photo-1617196034796-73dfa7b1fd56?w=300'),
                MenuItem(restaurant_id=3, name='Vegetable Tempura', description='Crispy fried vegetables', price=7.99, category='Appetizers', is_vegetarian=True, image_url='https://images.unsplash.com/photo-1541529086526-db283c563270?w=300'),
                
                MenuItem(restaurant_id=4, name='Beef Tacos', description='Three soft tacos with beef', price=9.99, category='Tacos', image_url='https://images.unsplash.com/photo-1565299585323-38d6b0865b47?w=300'),
                MenuItem(restaurant_id=4, name='Chicken Burrito', description='Large burrito with chicken', price=11.99, category='Burritos', image_url='https://images.unsplash.com/photo-1626700051175-6818013e1d4f?w=300'),
                MenuItem(restaurant_id=4, name='Veggie Quesadilla', description='Cheese and vegetables', price=8.99, category='Quesadillas', is_vegetarian=True, image_url='https://images.unsplash.com/photo-1618040996337-56904b7850b9?w=300'),
            ]
            
            for item in menu_items:
                db.session.add(item)
            
            db.session.commit()

if __name__ == '__main__':
    init_db()
    socketio.run(app, debug=True, host='0.0.0.0', port=5000)
