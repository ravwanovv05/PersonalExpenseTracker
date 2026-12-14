"use strict";

function formatMoney(amount) {
    return new Intl.NumberFormat("en-US", {
        maximumFractionDigits: 0
    }).format(amount) + " UZS";
}

function calculateSummary(transactions) {
    let totalIncome = 0;
    let totalExpenses = 0;

    for (const transaction of transactions) {
        const amount = Number(transaction.amount);

        if (transaction.type === "income") {
            totalIncome += amount;
        } else if (transaction.type === "expense") {
            totalExpenses += amount;
        }
    }

    return {
        totalIncome,
        totalExpenses,
        balance: totalIncome - totalExpenses
    };
}

function updateDashboard(summary) {
    document.getElementById("balance").textContent =
        formatMoney(summary.balance);

    document.getElementById("income").textContent =
        formatMoney(summary.totalIncome);

    document.getElementById("expenses").textContent =
        formatMoney(summary.totalExpenses);
}

async function loadTransactions() {
    try {
        const response = await fetch("/api/transactions/");

        console.log("HTTP status:", response.status);

        if (!response.ok) {
            throw new Error(`HTTP error: ${response.status}`);
        }

        const transactions = await response.json();

        console.log("Transactions from backend:", transactions);

        const summary = calculateSummary(transactions);
        updateDashboard(summary);

    } catch (error) {
        console.error("Failed to load transactions:", error);
    } 
}

loadTransactions();

const transactionForm = 
    document.getElementById("transaction-form");

transactionForm.addEventListener("submit", async function (event) {
    event.preventDefault();

    const formData = new FormData(transactionForm);

    const transaction = {
        type: formData.get("type"),
        title: formData.get("title").trim(),
        category: formData.get("category").trim(),
        amount: Number(formData.get("amount")),
        transaction_date: formData.get("transaction_date")
    };

    try {
        const response = await fetch(
            "/api/transactions/create/",
            {
                method: "POST",
                headers: {
                    "Content-Type": "application/json"
                },
                body: JSON.stringify(transaction)
            }
        );

        const result = await response.json();

        if (!response.ok) {
            throw new Error(JSON.stringify(result));
        }

        alert("Transaction saved successfully!");

        transactionForm.reset();
        await loadTransactions();

    } catch (error) {
        console.error("Failed to save transaction:", error);
        alert("Could not save transaction. Check the browser console.");
    }
});

