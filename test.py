from bitcoinlib.transactions import Transaction
from bitcoinlib.keys import Key

sender_key=Key()
receiver_key=Key()

print("\nsender private key: ")
print(sender_key.wif())

print("\nsender address: ")
print(sender_key.address())

print("\nreceiver address: ")
print(receiver_key.address())

#create previous transaction
previous_tx=Transaction()
previous_tx.add_output(
    value=200000,
    address=sender_key.address()
)
print("\nprevious transaction successfully created.")

previous_txid=previous_tx.txid
print("\nPrevious transaction ID: ")
print(previous_txid)

#create new transaction
tx=Transaction()
print("\nNew transaction is created.")
tx.add_input(
    prev_txid=previous_txid,
    output_n=0
)
print("\nInput added.")
tx.add_output(
    value=100000,
    address=receiver_key.address()
)
print("\nOutput added.")

#sign the transaction
tx.sign(sender_key)
print("\nTransaction signed successfully.")

initial_value=previous_tx.outputs[0].value
amount_sent=tx.outputs[0].value
remaining_value=initial_value-amount_sent

print("\nMoney flow summary : ")

print(f"\nsenders initial value: {initial_value:,} satoshi")
print(f"\namount sent: {amount_sent:,} satoshi")
print(f"\nremaining balance: {remaining_value:,}satoshi")

print(f"\nverification {initial_value:,}={amount_sent:,}+{remaining_value:,}")

signature_valid=tx.verify()

if signature_valid:
    print(" signature is valid.")
else:
    print("\nsignature is invalid.") 
    
expected_address=receiver_key.address()
actual_address=tx.outputs[0].address

address_valid=(expected_address==actual_address)
if address_valid:
    print("\nreceiver address is valid")
else:
    print("\nreceiver address is invalid.")
    
if  signature_valid and address_valid:
    print("\ntransaction is successful")
else:
    print("\ntransaction is failed")                  