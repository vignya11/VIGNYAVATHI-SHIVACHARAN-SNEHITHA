import hashlib
import datetime


def generate_hash(driver,status):

    data = (
        driver +
        status +
        str(datetime.datetime.now())
    )


    hash_value = hashlib.sha256(
        data.encode()
    ).hexdigest()


    return hash_value



def store_on_cardano(driver,status):

    hash_value = generate_hash(
        driver,
        status
    )


    # Later connect Blockfrost API here

    tx_id = "cardano_testnet_" + hash_value[:20]


    return {

        "hash":hash_value,

        "transaction_id":tx_id,

        "network":"Cardano Preprod"

    }



if __name__=="__main__":

    result = store_on_cardano(
        "Driver01",
        "Drowsy"
    )

    print(result)