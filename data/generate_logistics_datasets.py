import pandas as pd
import numpy as np
import random
from datetime import datetime, timedelta
import os

np.random.seed(42)
random.seed(42)

out_dir = os.path.join(os.path.dirname(__file__), "..", "data_outputs")
os.makedirs(out_dir, exist_ok=True)

# Suppliers
suppliers = pd.DataFrame({
    "supplier_id": [f"S{i:03d}" for i in range(1, 11)],
    "supplier_name": [f"Supplier_{i}" for i in range(1, 11)],
    "location": random.choices(["Pune", "Delhi", "Mumbai", "Chennai", "Kolkata", "Bengaluru"], k=10),
    "avg_lead_days": np.random.randint(2, 7, 10),
    "on_time_percent": np.random.uniform(85, 99, 10).round(2)
})
suppliers.to_csv(os.path.join(out_dir, "suppliers.csv"), index=False)

# Plants
plants = pd.DataFrame({
    "plant_id": [f"P{i:02d}" for i in range(1, 6)],
    "plant_name": [f"Tata_Plant_{i}" for i in range(1, 6)],
    "city": ["Pune", "Jamshedpur", "Sanand", "Lucknow", "Pantnagar"]
})
plants.to_csv(os.path.join(out_dir, "plants.csv"), index=False)

# Parts
parts = pd.DataFrame({
    "part_id": [f"PART{i:03d}" for i in range(1, 16)],
    "part_name": [
        "Engine", "Axle", "Gearbox", "Wheel", "Seat", "Battery", "Brake",
        "Chassis", "Suspension", "Radiator", "Door", "Headlight",
        "Mirror", "Fuel Tank", "Steering"
    ],
    "unit_cost": np.random.randint(5000, 50000, 15),
    "category": random.choices(["Mechanical", "Electrical", "Body"], k=15)
})
parts.to_csv(os.path.join(out_dir, "parts.csv"), index=False)

# Purchase orders
num_pos = 500
po_start_date = datetime(2025, 1, 1)
purchase_orders = []

for i in range(num_pos):
    supplier = random.choice(suppliers["supplier_id"])
    plant = random.choice(plants["plant_id"])
    part = random.choice(parts["part_id"])
    order_date = po_start_date + timedelta(days=random.randint(0, 300))
    qty = np.random.randint(10, 100)
    promised_date = order_date + timedelta(days=int(suppliers.loc[suppliers.supplier_id == supplier, "avg_lead_days"].values[0]))
    purchase_orders.append([f"PO{i:04d}", supplier, plant, part, qty, order_date.date(), promised_date.date(), "CREATED"])

purchase_orders = pd.DataFrame(purchase_orders, columns=[
    "po_id", "supplier_id", "plant_id", "part_id", "qty_ordered", "order_date", "promised_date", "status"
])
purchase_orders.to_csv(os.path.join(out_dir, "purchase_orders.csv"), index=False)

# Shipments (one per PO)
shipments = []
for i, po in purchase_orders.iterrows():
    ship_date = datetime.combine(po["order_date"], datetime.min.time()) + timedelta(days=np.random.randint(1, 3))
    est_transit = np.random.randint(1, 5)
    eta_date = ship_date + timedelta(days=est_transit)
    delay = np.random.choice([0, 0, 0, 1], p=[0.6, 0.2, 0.1, 0.1])  # ~10% delayed
    status = "DELIVERED" if not delay else "DELAYED"
    shipments.append([f"SHP{i:05d}", po["po_id"], random.choice(["CarrierA", "CarrierB", "CarrierC"]), ship_date, eta_date, status, round(random.uniform(300, 1200),1)])

shipments = pd.DataFrame(shipments, columns=["shipment_id", "po_id", "carrier", "ship_date", "eta_date", "status", "distance_km"])
shipments.to_csv(os.path.join(out_dir, "shipments.csv"), index=False)

# GPS events
gps_events = []
for i, row in shipments.iterrows():
    ship_id = row["shipment_id"]
    lat, lon = np.random.uniform(18, 23), np.random.uniform(73, 78)  # India region baseline
    updates = np.random.randint(5, 15)
    for t in range(updates):
        ts = (row["ship_date"] + pd.Timedelta(hours=t)).strftime("%Y-%m-%d %H:%M:%S")
        gps_events.append([ship_id, ts, lat + np.random.uniform(-0.2, 0.2), lon + np.random.uniform(-0.2, 0.2), np.random.randint(20, 80)])

gps_df = pd.DataFrame(gps_events, columns=["shipment_id", "timestamp", "latitude", "longitude", "speed_kmph"])
gps_df.to_csv(os.path.join(out_dir, "gps_events.csv"), index=False)

print("Generated CSVs into:", out_dir)
