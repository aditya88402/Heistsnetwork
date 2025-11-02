# Installation and Setup Guide

## Prerequisites

- Python 3.7 or higher
- pip (Python package manager)

## Installation Steps

### 1. Install Dependencies

If you have pip installed:
```bash
cd food_delivery
pip install -r requirements.txt
```

Or using pip3:
```bash
pip3 install -r requirements.txt
```

Or using python module:
```bash
python3 -m pip install -r requirements.txt
```

### 2. Run the Application

```bash
python3 app.py
```

The application will:
- Initialize the SQLite database
- Create sample restaurants and menu items
- Start the Flask server on http://localhost:5000

### 3. Access the Application

Open your web browser and navigate to:
- **Homepage**: http://localhost:5000
- **Driver Dashboard**: http://localhost:5000/driver

## Manual Dependency Installation

If you encounter issues with pip, install dependencies manually:

```bash
python3 -m pip install Flask==3.0.0
python3 -m pip install Flask-SQLAlchemy==3.1.1
python3 -m pip install Flask-SocketIO==5.3.5
python3 -m pip install Flask-CORS==4.0.0
python3 -m pip install python-socketio==5.10.0
python3 -m pip install python-engineio==4.8.0
python3 -m pip install eventlet==0.33.3
```

## Testing the Application

### Test Order Flow:

1. **Browse Restaurants**
   - Visit http://localhost:5000
   - You should see 4 sample restaurants

2. **View Menu**
   - Click on any restaurant
   - Browse menu items with prices and images

3. **Add to Cart**
   - Click "Add to Cart" on menu items
   - Cart count should update in the navbar

4. **Checkout**
   - Click on the cart icon
   - Review your items
   - Click "Proceed to Checkout"
   - Fill in delivery information
   - Optionally click on the map to set delivery location
   - Click "Place Order"

5. **Track Order**
   - After placing order, you'll be redirected to tracking page
   - Note the Order ID

### Test Real-Time Tracking:

1. **Open Tracking Page**
   - Keep the tracking page open (from step 5 above)

2. **Open Driver Dashboard**
   - In a new browser tab/window, visit http://localhost:5000/driver
   - Enter the Order ID from your order
   - Enter driver name and phone number
   - Click "Start Delivery"

3. **Update Location**
   - Click "Simulate Movement" to automatically update location every 3 seconds
   - Watch the tracking page update in real-time
   - The driver marker should move on the map

4. **Update Status**
   - Use the status buttons to update order status
   - Watch the status change on the tracking page in real-time

## Troubleshooting

### Port Already in Use
If port 5000 is already in use, modify `app.py`:
```python
socketio.run(app, debug=True, host='0.0.0.0', port=5001)
```

### Database Issues
Delete the database file and restart:
```bash
rm food_delivery.db
python3 app.py
```

### WebSocket Connection Issues
Make sure you're accessing via http://localhost:5000 (not 127.0.0.1)

## Features to Test

- ✅ Restaurant listing with images and ratings
- ✅ Menu browsing with categories
- ✅ Shopping cart with quantity controls
- ✅ Order placement with delivery address
- ✅ Map-based location selection
- ✅ Real-time order tracking
- ✅ Live driver location updates
- ✅ WebSocket communication
- ✅ Order status updates
- ✅ Responsive design

## API Testing

You can also test the API endpoints using curl:

```bash
# Get all restaurants
curl http://localhost:5000/api/restaurants

# Get restaurant menu
curl http://localhost:5000/api/restaurant/1/menu

# Get order details
curl http://localhost:5000/api/order/1

# Get tracking info
curl http://localhost:5000/api/order/1/tracking
```

## Notes

- The application uses SQLite database (file-based, no server needed)
- Sample data is automatically created on first run
- WebSocket connections enable real-time updates
- Maps use OpenStreetMap (free, no API key needed)
- All features work offline except map tiles
