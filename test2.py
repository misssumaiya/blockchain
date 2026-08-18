import hashlib
import time


class Block:
    
    def __init__(self,transactions,previous_block_hash):
        self.timestamp=time.time()
        self.transactions=transactions
        self.previous_block_hash=previous_block_hash
        self.nonce=0
        self.hash=self.calculate_hash()
        
    def calculate_hash(self):
        block_data=(
            str(self.timestamp)
            + str(self.transactions)
            + str(self.previous_block_hash)
            + str(self.nonce)
        )   
        return hashlib.sha256(block_data.encode()).hexdigest()
    
    def mine_block(self,difficulty):
        print("\nMining block....")
        start_time=time.time() 
        
        while self.hash[:difficulty] !="0"*difficulty:
            self.nonce+=1
            self.hash=self.calculate_hash()
            
        end_time=time.time()
        
        print("\nBlock is mined.")   
        print("\nhash: ",self.hash)  
        print("\nNonce: ",self.nonce)
        print("\nTime: ",end_time-start_time,"seconds")
        
        
difficulty=2
print("\ncreating genesis block..")

transactions=[
    "transaction1",
    "transaction2",
    "transaction3"
]
previous_block_hash="0000000000000000000000000000000000000000000000000000000000000000"
block=Block(
    transactions,
    previous_block_hash
)
block.mine_block(difficulty)

print("\nCreating Block2...")
transactions=[
    "transaction4",
    "transaction5",
    "transaction6"
]
previous_block_hash=block.hash
block=Block(
    transactions,
    previous_block_hash
)
block.mine_block(difficulty)

print("\nMining block 3...")
transactions=[
    "transaction7",
    "transaction8",
    "transaction9"
]
previous_block_hash=block.hash
block=Block(
    transactions,
    previous_block_hash
)
block.mine_block(difficulty)
        