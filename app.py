import streamlit as st
from electricity import calculate_electricity_bill
from expense_tracker import analyze_expenses

st.set_page_config(page_title="Financial Utilities", page_icon="💡", layout="wide")

st.title("💡 Financial Utilities Dashboard")
st.caption("Electricity billing and personal expense tracking")

tab1, tab2 = st.tabs(["⚡ Electricity Bill Calculator", "💰 Personal Expense Tracker"])

with tab1:
    st.header("Electricity Billing & Slab Rate Utility")
    units = st.number_input(
        "Enter monthly electricity units consumed (kWh)",
        min_value=0.0, value=150.0, step=1.0
    )
    if st.button("Calculate Monthly Bill", type="primary", key="bill"):
        result = calculate_electricity_bill(units)
        st.metric("Total bill", f"₹{result['final_bill']:.2f}")
        a, b, c = st.columns(3)
        a.metric("Units consumed", f"{units:.1f} kWh")
        b.metric("Base bill", f"₹{result['base_bill']:.2f}")
        c.metric("Surcharge", f"₹{result['surcharge']:.2f}")
        st.subheader("Itemized slab charges")
        st.dataframe(result["slabs"], use_container_width=True, hide_index=True)
        if result["surcharge"] > 0:
            st.info("A 10% surcharge was applied because the base bill exceeds ₹500.")
        else:
            st.success("No surcharge applied.")

    with st.expander("Slab rates and boundary checks"):
        st.markdown(
            "- First 100 units: ₹1.50 per unit\n"
            "- Next 100 units (101–200): ₹2.00 per unit\n"
            "- Above 200 units: ₹3.00 per unit\n"
            "- A 10% surcharge applies when the base bill is greater than ₹500."
        )
        st.write("Try 100, 101, 200 and 201 units to verify slab transitions.")

with tab2:
    st.header("Personal Expense Tracker")
    st.write("Enter expense amounts in rupees. Negative values are rejected.")
    raw = st.text_area(
        "Enter expenses separated by commas",
        value="450, 1200, 850",
        help="Example: 450, 1200, 850"
    )
    if st.button("Analyze Expenses", type="primary", key="expenses"):
        try:
            amounts = [float(item.strip()) for item in raw.split(",") if item.strip()]
            if not amounts:
                st.warning("Please enter at least one expense.")
            else:
                result = analyze_expenses(amounts)
                if result is None:
                    st.error("Invalid input: negative expenses are not allowed.")
                else:
                    total, category = result
                    st.metric("Total expenditure", f"₹{total:.2f}")
                    st.success(category)
                    st.dataframe(
                        [{"Expense #": i, "Amount (₹)": amount}
                         for i, amount in enumerate(amounts, start=1)],
                        use_container_width=True, hide_index=True
                    )
        except ValueError:
            st.error("Please enter valid numbers separated by commas.")

st.divider()
st.caption("Educational project • Python + Streamlit")
