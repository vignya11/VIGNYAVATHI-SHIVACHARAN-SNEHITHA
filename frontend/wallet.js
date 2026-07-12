// DriveSafeChain - Cardano Lace Wallet

let walletApi = null;

async function connectWallet() {

    if (!window.cardano) {
        alert("No Cardano wallet detected. Please install Lace Wallet.");
        return;
    }

    try {

        let walletName = null;

        // Detect installed wallet
        if (window.cardano.lace) {
            walletName = "lace";
        } else {
            const wallets = Object.keys(window.cardano);

            if (wallets.length > 0) {
                walletName = wallets[0];
            }
        }

        if (!walletName) {
            alert("No supported Cardano wallet found.");
            return;
        }

        walletApi = await window.cardano[walletName].enable();

        document.getElementById("walletStatus").innerHTML =
            "✅ Connected";

        const used = await walletApi.getUsedAddresses();

        const unused = await walletApi.getUnusedAddresses();

        let address = "";

        if (used.length > 0) {

            address = used[0];

        } else if (unused.length > 0) {

            address = unused[0];

        } else {

            address = "Wallet Connected";
        }

        document.getElementById("walletAddress").innerHTML = address;

        alert("Wallet Connected Successfully!");

    }
    catch (err) {

        console.error(err);

        alert("Wallet Connection Failed");

    }

}