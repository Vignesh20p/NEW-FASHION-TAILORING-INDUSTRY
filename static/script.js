function saveCustomer() {

    let name = document.getElementById("name").value;
    let phone = document.getElementById("phone").value;
    let dress = document.getElementById("dress").value;
    let amount = document.getElementById("amount").value;

    if (name === "" || phone === "" || dress === "" || amount === "") {
        document.getElementById("message").innerText =
            "Please fill all fields.";

        return;
    }

    document.getElementById("message").innerText =
        "Customer details entered successfully!";
    console.log("Name:", name);
    console.log("Phone:", phone);
    console.log("Dress:", dress);
    console.log("Amount:", amount);
}
