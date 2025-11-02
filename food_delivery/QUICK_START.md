# Quick Start Guide

## 🚀 Get Started in 3 Steps

### Step 1: Install Dependencies
```bash
cd food_delivery
python3 -m pip install -r requirements.txt
```

### Step 2: Run the Application
```bash
python3 app.py
```

Or use the start script:
```bash
./start.sh
```

### Step 3: Open Your Browser
```
http://localhost:5000
```

## 📱 What You'll See

### Homepage (http://localhost:5000)
- 4 sample restaurants with images
- Pizza Palace, Burger House, Sushi Express, Taco Fiesta
- Click any restaurant to view menu

### Menu Page
- Browse food items with prices
- Add items to cart
- Cart counter updates automatically

### Cart Page
- Review your order
- Adjust quantities
- See total price
- Proceed to checkout

### Checkout Page
- Enter your name and phone
- Add delivery address
- Click on map to set location (optional)
- Place your order

### Tracking Page
- See your order details
- View delivery location on map
- Real-time driver location updates
- Order status updates

### Driver Dashboard (http://localhost:5000/driver)
- Enter order ID
- Add driver details
- Update location in real-time
- Simulate movement for testing

## 🧪 Test Real-Time Tracking

1. **Place an Order**
   - Browse → Add to Cart → Checkout → Place Order
   - Note the Order ID (e.g., Order #1)

2. **Open Tracking**
   - You'll be redirected automatically
   - Keep this tab open

3. **Open Driver Dashboard**
   - New tab: http://localhost:5000/driver
   - Enter the Order ID
   - Enter driver name and phone
   - Click "Start Delivery"

4. **Simulate Movement**
   - Click "Simulate Movement" button
   - Watch the tracking page update in real-time!
   - Driver marker moves on the map
   - Location updates every 3 seconds

5. **Update Status**
   - Click status buttons: Confirmed → Preparing → On the Way → Delivered
   - Watch status change on tracking page

## 🎯 Key Features to Try

✅ Browse restaurants with ratings and delivery times
✅ Add multiple items to cart
✅ Adjust quantities in cart
✅ Select delivery location on map
✅ Track order in real-time
✅ See driver location updates
✅ Test WebSocket communication
✅ Update order status
✅ Simulate driver movement

## 📊 Sample Data

The application comes with:
- 4 Restaurants
- 12 Menu Items
- Various cuisines (Italian, American, Japanese, Mexican)
- Price range: $7.99 - $14.99

## 🔧 Troubleshooting

**Port 5000 already in use?**
Edit `app.py`, change the last line:
```python
socketio.run(app, debug=True, host='0.0.0.0', port=5001)
```

**Dependencies not installing?**
Try:
```bash
python3 -m pip install --user -r requirements.txt
```

**Database issues?**
Delete and restart:
```bash
rm food_delivery.db
python3 app.py
```

**WebSocket not working?**
Use `localhost` not `127.0.0.1`:
```
http://localhost:5000  ✅
http://127.0.0.1:5000  ❌
```

## 📁 Project Structure

```
food_delivery/
├── app.py              # Main application
├── models.py           # Database models
├── requirements.txt    # Dependencies
├── templates/          # HTML pages
│   ├── index.html     # Homepage
│   ├── menu.html      # Restaurant menu
│   ├── cart.html      # Shopping cart
│   ├── checkout.html  # Checkout form
│   ├── track.html     # Order tracking
│   └── driver.html    # Driver dashboard
└── static/            # CSS & JavaScript
    ├── css/style.css
    └── js/cart.js
```

## 🌟 Technologies Used

- **Backend**: Python Flask
- **Database**: SQLite
- **Real-time**: WebSocket (Socket.IO)
- **Maps**: Leaflet.js + OpenStreetMap
- **Frontend**: HTML5, CSS3, JavaScript

## 📚 More Information

- **README.md** - Full documentation
- **INSTALLATION.md** - Detailed setup guide
- **PROJECT_SUMMARY.md** - Technical overview

## 💡 Tips

1. Keep the tracking page and driver dashboard open side-by-side
2. Use "Simulate Movement" for easy testing
3. Try multiple orders with different restaurants
4. Test on mobile devices (responsive design)
5. Check browser console for WebSocket messages

## 🎉 Enjoy!

You now have a fully functional food delivery platform with real-time tracking!

---

**Need help?** Check the other documentation files or verify your setup with:
```bash
python3 verify_structure.py
```
