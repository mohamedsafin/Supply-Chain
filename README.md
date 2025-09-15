# Supply Chain Blockchain for Local Farms
> Developed by **Mohamed Safin - 220071601147**

This is a simple blockchain-based system to track products from local farms through the supply chain.

## Features

- Add farm product data (e.g. name, harvest date, location, etc.)
- Mine blocks with proof-of-work
- View the full blockchain

## Getting Started

### 1. Clone the repo

```bash
git clone https://github.com/mohamedsafin/Supply-Chain.git
cd Supply-Chain/
```

### 2. Install dependencies
```bash 
python -m venv  # virtual environment
source venv\Scripts\activate
pip install -r requirements.txt

```

### 3. Run the app
```bash
python supplychain-localfarms.py
```

### 4. Interact with the API
Use Postman or curl:
Add a product:
```bash
curl -X POST http://127.0.0.1:5001/add_product \
-H "Content-Type: application/json" \
-d '{
  "farm": "Green Valley",
  "product": "Organic Tomatoes",
  "location": "California, USA",
  "harvest_date": "2025-09-07",
  "status": "Harvested"
}'
```

## Check the program

### Mine a block:
```bash
curl http://127.0.0.1:5001/mine
```

### View full chain:
```bash
curl http://127.0.0.1:5001/chain
```

