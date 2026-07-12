from cardano import store_on_cardano

def save_to_blockchain(driver, status):
    result = store_on_cardano(driver, status)
    return result["transaction_id"]
