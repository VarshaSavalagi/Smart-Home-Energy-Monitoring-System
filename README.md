# ⚡ Smart Home Energy Monitoring System

## 📌 Overview

The Smart Home Energy Monitoring System is an IoT-based project that simulates real-time electricity consumption, processes energy data, and visualizes insights through an interactive dashboard.

This system follows an industry-style architecture using MQTT for real-time data streaming, enabling users to monitor power usage, track energy consumption, estimate costs, and detect abnormal usage patterns.

---

## ❗ Problem Statement

Electricity consumption is often invisible to users, leading to:

* Unnecessary energy wastage
* High electricity bills
* Lack of awareness of appliance-level usage

This project addresses the problem by:

* Providing real-time monitoring
* Enabling data-driven insights
* Detecting high consumption and inefficiencies

---

## 🧩 Components Used

### Software Components

* Python
* Pandas
* Streamlit
* MQTT (Mosquitto Broker)

### Logical Modules

* Simulator → Generates energy usage
* Processor → Calculates power, energy, cost
* Publisher → Sends data via MQTT
* Subscriber → Receives and logs data
* Logger → Stores data in CSV
* Dashboard → Visualizes data

---

## 🏗️ Architecture

```
Simulator → Processor → MQTT Publisher → MQTT Broker → MQTT Subscriber → CSV Logger → Dashboard
```

### Flow Explanation

1. Simulator generates appliance-based energy usage
2. Processor calculates power, energy, and cost
3. Publisher sends data to MQTT broker
4. Subscriber receives and logs data
5. Dashboard reads CSV and visualizes insights

---

## 🚀 Features

* Real-time energy simulation (no hardware required)
* MQTT-based data streaming pipeline
* Power (W), Energy (kWh), Cost (₹) calculation
* Alert system for abnormal consumption
* Interactive dashboard using Streamlit
* Time-series data logging
* Modular and scalable architecture

---

## ⚙️ Setup

### 1. Clone Repository

```bash
git clone https://github.com/VarshaSavalagi/Smart-Home-Energy-Monitoring-System.git
cd Smart-Home-Energy-Monitoring-System
```

### 2. Create Virtual Environment

```bash
python -m venv venv
venv\Scripts\activate
```

### 3. Install Dependencies

```bash
pip install -r requirements.txt
```

### 4. Start MQTT Broker

```bash
mosquitto
```

---

## ▶️ Execution

### Step 1 — Start Subscriber

```bash
python -m python_simulation.subscriber
```

### Step 2 — Start Publisher

```bash
python -m python_simulation.publisher
```

### Step 3 — Launch Dashboard

```bash
streamlit run dashboard/app.py
```

---

## 📊 Dashboard

The dashboard provides:

* **Power (W):** Real-time consumption
* **Energy (kWh):** Cumulative usage
* **Cost (₹):** Estimated electricity cost
* **Alerts:** High load / idle waste detection

### Graphs

* Power vs Time
* Energy vs Time
* Cost vs Time

---

## 📈 Sample Output

```
Power: 1590 W
Energy: 0.025 kWh
Cost: ₹0.15
Alert: NORMAL
```

### Interpretation

* Power spikes → appliance usage
* Energy increases → total consumption
* Cost reflects tariff-based calculation

---

## 🔮 Future Improvements

* Appliance-level monitoring
* AI-based energy prediction
* Mobile app integration
* Cloud deployment (AWS/Azure)
* Smart automation (auto switch-off)
* Integration with real IoT hardware
* Solar energy optimization

---

## 🎯 Conclusion

This project demonstrates:

* IoT architecture design
* Real-time data streaming using MQTT
* Data processing and analytics
* Dashboard visualization
* Industry-relevant system design without hardware

It bridges the gap between academic learning and real-world energy monitoring systems.
