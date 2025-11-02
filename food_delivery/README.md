# FoodExpress - Food Delivery Website with Real-Time Tracking

A complete food delivery web application built with Flask (Python) that features real-time order tracking using WebSockets and interactive maps.

## Features

- 🍕 Browse restaurants and menus
- 🛒 Shopping cart functionality
- 📍 Real-time delivery tracking with live map
- 🏍️ Driver dashboard for location updates
- 📱 Responsive design for all devices
- 🔄 WebSocket integration for live updates
- 🗺️ Interactive maps using Leaflet.js

## Installation

1. Install dependencies:
```bash
cd food_delivery
pip install -r requirements.txt
```

2. Run the application:
```bash
python app.py
```

3. Open your browser and navigate to:
```
http://localhost:5000
```

## Usage

### For Customers:

1. **Browse Restaurants**: Visit the homepage to see available restaurants
2. **View Menu**: Click on a restaurant to see their menu
3. **Add to Cart**: Add items to your cart
4. **Checkout**: Enter delivery details and place your order
5. **Track Order**: View real-time delivery tracking on the map

### For Delivery Drivers:

1. Visit `/driver` to access the driver dashboard
2. Enter the order ID you want to deliver
3. Enter your name and phone number
4. Click "Start Delivery"
5. Use "Update My Location" to send your current location to customers
6. Use "Simulate Movement" to test the real-time tracking feature
7. Update order status as you progress

## API Endpoints

- `GET /api/restaurants` - Get all restaurants
- `GET /api/restaurant/<id>` - Get restaurant details
- `GET /api/restaurant/<id>/menu` - Get restaurant menu
- `POST /api/orders` - Create new order
- `GET /api/order/<id>` - Get order details
- `GET /api/order/<id>/tracking` - Get delivery tracking info
- `PUT /api/order/<id>/status` - Update order status
- `PUT /api/tracking/<id>/location` - Update driver location

## WebSocket Events

- `join_order` - Join order room for real-time updates
- `location_update` - Receive driver location updates
- `order_status_update` - Receive order status changes

## Technology Stack

- **Backend**: Flask, Flask-SocketIO, SQLAlchemy
- **Frontend**: HTML5, CSS3, JavaScript
- **Real-time**: WebSockets (Socket.IO)
- **Maps**: Leaflet.js with OpenStreetMap
- **Database**: SQLite

## Project Structure

```
food_delivery/
├── app.py                 # Main Flask application
├── models.py              # Database models
├── requirements.txt       # Python dependencies
├── templates/            # HTML templates
│   ├── base.html
│   ├── index.html
│   ├── menu.html
│   ├── cart.html
│   ├── checkout.html
│   ├── track.html
│   └── driver.html
└── static/               # Static files
    ├── css/
    │   └── style.css
    └── js/
        └── cart.js
```

## Testing the Real-Time Tracking

1. Place an order as a customer and note the order ID
2. Open the tracking page for that order
3. In a new tab/window, open the driver dashboard (`/driver`)
4. Enter the order ID and driver details
5. Click "Simulate Movement" to see the driver's location update in real-time on the customer's tracking page

## Notes

- The application uses SQLite database which is created automatically on first run
- Sample restaurants and menu items are seeded automatically
- The map uses OpenStreetMap tiles (free and open-source)
- WebSocket connections enable real-time updates without page refresh

## License

MIT License
