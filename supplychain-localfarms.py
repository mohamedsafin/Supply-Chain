# supplychain-localfarms.py

import hashlib
import json
from time import time
from uuid import uuid4
from flask import Flask, jsonify, request

class SupplyChainBlockchain:
    def __init__(self):
        self.chain = []
        self.current_products = []

        # Create the genesis block
        self.new_block(previous_hash='1', proof=100)

    def new_block(self, proof, previous_hash=None):
        block = {
            'index': len(self.chain) + 1,
            'timestamp': time(),
            'products': self.current_products,
            'proof': proof,
            'previous_hash': previous_hash or self.hash(self.chain[-1]),
        }

        self.current_products = []
        self.chain.append(block)
        return block

    def add_product(self, farm_name, product_name, location, harvest_date, status):
        self.current_products.append({
            'farm': farm_name,
            'product': product_name,
            'location': location,
            'harvest_date': harvest_date,
            'status': status
        })
        return self.last_block['index'] + 1

    @staticmethod
    def hash(block):
        block_string = json.dumps(block, sort_keys=True).encode()
        return hashlib.sha256(block_string).hexdigest()

    @property
    def last_block(self):
        return self.chain[-1]

    def proof_of_work(self, last_proof):
        proof = 0
        while self.valid_proof(last_proof, proof) is False:
            proof += 1
        return proof

    @staticmethod
    def valid_proof(last_proof, proof):
        guess = f'{last_proof}{proof}'.encode()
        guess_hash = hashlib.sha256(guess).hexdigest()
        return guess_hash[:4] == "0000"

# === Flask Setup ===
app = Flask(__name__)
node_id = str(uuid4()).replace('-', '')
blockchain = SupplyChainBlockchain()

@app.route('/mine', methods=['GET'])
def mine():
    last_proof = blockchain.last_block['proof']
    proof = blockchain.proof_of_work(last_proof)

    blockchain.add_product(
        farm_name="System",
        product_name="Block Reward",
        location="N/A",
        harvest_date=str(time()),
        status="Mined"
    )

    block = blockchain.new_block(proof)

    return jsonify({
        'message': "New Block Mined",
        'block': block
    }), 200

@app.route('/add_product', methods=['POST'])
def add_product():
    values = request.get_json()
    required = ['farm', 'product', 'location', 'harvest_date', 'status']
    if not all(k in values for k in required):
        return 'Missing data', 400

    index = blockchain.add_product(
        values['farm'], values['product'], values['location'],
        values['harvest_date'], values['status']
    )
    return jsonify({'message': f'Product will be added to Block {index}'}), 201

@app.route('/chain', methods=['GET'])
def full_chain():
    return jsonify({
        'chain': blockchain.chain,
        'length': len(blockchain.chain),
    }), 200

if __name__ == '__main__':
    app.run(debug=True, port=5001)
