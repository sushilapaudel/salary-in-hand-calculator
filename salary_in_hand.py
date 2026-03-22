import streamlit as st

st.set_page_config(page_title="Salary In-hand Calculator", page_icon="💰")

st.title("💰 Salary In-hand Calculator")
st.header("Calculate your yearly and monthly in-hand salary")

st.write("Enter your yearly gross salary, deductions, and marital status.")

# Inputs
gross_salary = st.number_input("Yearly Gross Salary (NPR)", min_value=0.0, step=1000.0)
ssf = st.number_input("SSF Deduction (Yearly) (NPR)", min_value=0.0, step=1000.0)
cit = st.number_input("CIT / Provident Fund Deduction (Yearly) (NPR)", min_value=0.0, step=1000.0)
other_deductions = st.number_input("Other Deductions (Insurance, etc.) (Yearly) (NPR)", min_value=0.0, step=1000.0)

is_married = st.checkbox("Married")

def calculate_tax(taxable_income, married, ssf_amount):
    tax = 0

    if married:
        slabs = [
            (600000, 0.00 if ssf_amount > 0 else 0.01),
            (800000, 0.10),
            (1100000, 0.20),
            (2000000, 0.30),
            (5000000, 0.36),
            (float("inf"), 0.39)
        ]
    else:
        slabs = [
            (500000, 0.00 if ssf_amount > 0 else 0.01),
            (700000, 0.10),
            (1000000, 0.20),
            (2000000, 0.30),
            (5000000, 0.36),
            (float("inf"), 0.39)
        ]

    previous_limit = 0

    for limit, rate in slabs:
        if taxable_income > previous_limit:
            taxable_part = min(taxable_income, limit) - previous_limit
            tax += taxable_part * rate
            previous_limit = limit
        else:
            break

    return tax

if st.button("Calculate"):
    taxable_income = gross_salary - ssf - cit

    if taxable_income < 0:
        taxable_income = 0

    tax = calculate_tax(taxable_income, is_married, ssf)

    yearly_in_hand = gross_salary - ssf - cit - other_deductions - tax
    monthly_in_hand = yearly_in_hand / 12

    st.subheader("Results")
    st.write(f"**Taxable Income:** NPR {taxable_income:,.2f}")
    st.write(f"**Tax Amount:** NPR {tax:,.2f}")
    st.write(f"**Yearly In-hand Salary:** NPR {yearly_in_hand:,.2f}")
    st.write(f"**Monthly In-hand Salary:** NPR {monthly_in_hand:,.2f}")

    st.info("Note: Tax is calculated after SSF and CIT deduction.")