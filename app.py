# ============================================================
# Ethereum Transfer Script using Web3.py + Ganache + MetaMask
# ============================================================

from web3 import Web3
from eth_account import Account

# ------------------------------------------------------------
# GANACHE CONNECTION
# ------------------------------------------------------------

GANACHE_URL = "http://127.0.0.1:7545"

# Connect to Ganache
web3 = Web3(Web3.HTTPProvider(GANACHE_URL))

# Check connection
if web3.is_connected():
    print("Connected to Ganache")
else:
    print("Connection Failed")
    exit()

# ------------------------------------------------------------
# ACCOUNT DETAILS
# ------------------------------------------------------------

# Sender Account (Account A)
sender_address = "0xa1A5916D51200ce5b2E39677B1017021D150CB7f"

# Private key of sender account
private_key = "0x8288e8605b1714aa34e5ac66f9824ce55a6c3160995a5cfe2f825f2b4680a9d1"

# Receiver Account (Account B)
receiver_address = "0x9AF365232B7c92665BaAf0f943034C4f207ccE72"

# ------------------------------------------------------------
# TRANSACTION DETAILS (UPDATED FOR SWEEPING EXACTLY 89 ETH)
# ------------------------------------------------------------

# Gas settings for a standard ETH transfer
gas_limit = 21000
gas_price = web3.to_wei('50', 'gwei')

# Calculate the total gas cost in Wei
total_gas_cost_wei = gas_limit * gas_price

# Convert the total 0.9979 ETH to Wei
target_balance_wei = web3.to_wei(0.9979, 'ether')

# Calculate the exact amount to send (0.9979 ETH minus the gas cost)
amount_in_wei = target_balance_wei - total_gas_cost_wei

# Verify the sender actually has at least 0.9979 ETH before attempting
current_balance = web3.eth.get_balance(sender_address)
if current_balance < target_balance_wei:
    print(f"Error: Account only has {web3.from_wei(current_balance, 'ether')} ETH.")
    print("You need at least 1 ETH to run this transaction.")
    exit()

# Get nonce (transaction count)
nonce = web3.eth.get_transaction_count(sender_address)

# ------------------------------------------------------------
# CREATE TRANSACTION
# ------------------------------------------------------------

transaction = {
    'nonce': nonce,
    'to': receiver_address,
    'value': amount_in_wei,
    'gas': gas_limit,
    'gasPrice': gas_price,
    'chainId': 1337  # Ganache Chain ID
}

# ------------------------------------------------------------
# SIGN TRANSACTION
# ------------------------------------------------------------

signed_txn = web3.eth.account.sign_transaction(
    transaction,
    private_key
)

# ------------------------------------------------------------
# SEND TRANSACTION
# ------------------------------------------------------------

tx_hash = web3.eth.send_raw_transaction(
    signed_txn.raw_transaction
)

# ------------------------------------------------------------
# PRINT TRANSACTION HASH
# ------------------------------------------------------------

print("\nTransaction Successful!")
print("Transaction Hash:")
print(web3.to_hex(tx_hash))

# ------------------------------------------------------------
# WAIT FOR RECEIPT
# ------------------------------------------------------------

receipt = web3.eth.wait_for_transaction_receipt(tx_hash)

print("\nTransaction Confirmed!")
print("Block Number:", receipt.blockNumber)
print("Gas Used:", receipt.gasUsed)

# ------------------------------------------------------------
# CHECK UPDATED BALANCES
# ------------------------------------------------------------

sender_balance = web3.eth.get_balance(sender_address)
receiver_balance = web3.eth.get_balance(receiver_address)

print("\nUpdated Balances:")
print("Sender Balance:",
      web3.from_wei(sender_balance, 'ether'), "ETH")

print("Receiver Balance:",
      web3.from_wei(receiver_balance, 'ether'), "ETH")