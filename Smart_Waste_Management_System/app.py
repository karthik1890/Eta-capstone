import streamlit as st
import pandas as pd
import plotly.express as px
from datetime import date
from database import initialize_database
from backend import (
    create_report, fetch_reports, update_report_status,
    delete_report, get_dashboard_summary, export_reports
)

st.set_page_config(
    page_title="EcoTrack | Smart Waste Management",
    page_icon="♻️",
    layout="wide"
)
initialize_database()

st.title("♻️ EcoTrack")
st.subheader("Smart Waste Management System")
st.write("Report waste issues, request collection, and monitor cleanup progress.")

with st.sidebar:
    st.header("EcoTrack Menu")
    page = st.radio(
        "Navigate",
        ["Home Dashboard", "Report Waste", "Track Requests", "Admin Panel"]
    )
    st.divider()
    st.caption("Smart Waste Management • Streamlit")

if page == "Home Dashboard":
    summary = get_dashboard_summary()
    st.markdown("### Collection overview")
    c1, c2, c3, c4 = st.columns(4)
    c1.metric("Total requests", summary["total"])
    c2.metric("Pending", summary["pending"])
    c3.metric("In progress", summary["in_progress"])
    c4.metric("Completed", summary["completed"])

    st.markdown("### How EcoTrack works")
    st.markdown("""
    1. **Report waste:** Enter the waste type, location, and quantity.
    2. **Request collection:** Submit the request to the collection team.
    3. **Track progress:** Check whether the request is pending, in progress, or completed.
    4. **Monitor activity:** View waste categories and request statistics in the dashboard.
    """)
    st.info("Demo tip: Submit a sample request from the **Report Waste** page, then update it from the **Admin Panel**.")

    reports = fetch_reports()
    if not reports.empty:
        st.markdown("### Latest requests")
        st.dataframe(
            reports[["id", "waste_type", "location", "quantity", "status", "created_at"]].head(5),
            use_container_width=True,
            hide_index=True
        )
    else:
        st.info("No waste collection requests have been submitted yet.")

elif page == "Report Waste":
    st.markdown("### Submit a waste collection request")
    with st.form("waste_report_form", clear_on_submit=True):
        reporter = st.text_input("Your name (optional)")
        waste_type = st.selectbox(
            "Waste category",
            ["General Waste", "Plastic", "Paper", "Food / Organic",
             "Electronic Waste", "Glass", "Garden Waste", "Other"]
        )
        location = st.text_input("Waste location", placeholder="Example: Near Block B, Main Gate")
        quantity = st.selectbox("Estimated quantity", ["Small", "Medium", "Large"])
        description = st.text_area(
            "Additional details",
            placeholder="Describe the waste and any collection instructions."
        )
        preferred_date = st.date_input("Preferred collection date", min_value=date.today())
        submitted = st.form_submit_button("Submit request", type="primary")

        if submitted:
            if not location.strip():
                st.error("Please enter the waste location.")
            else:
                report_id = create_report(
                    reporter=reporter.strip(),
                    waste_type=waste_type,
                    location=location.strip(),
                    quantity=quantity,
                    description=description.strip(),
                    preferred_date=preferred_date.isoformat()
                )
                st.success(f"Request submitted successfully. Your request ID is #{report_id}.")
                st.write("Save this ID to track your request.")

elif page == "Track Requests":
    st.markdown("### Track collection requests")
    reports = fetch_reports()
    if reports.empty:
        st.info("No requests are available yet.")
    else:
        search = st.text_input("Search by request ID, location, or waste category")
        filtered = reports.copy()
        if search.strip():
            term = search.strip().lower()
            mask = (
                filtered["id"].astype(str).str.contains(term, na=False)
                | filtered["location"].str.lower().str.contains(term, na=False)
                | filtered["waste_type"].str.lower().str.contains(term, na=False)
            )
            filtered = filtered[mask]

        statuses = st.multiselect(
            "Filter by status",
            ["Pending", "In Progress", "Completed"],
            default=["Pending", "In Progress", "Completed"]
        )
        filtered = filtered[filtered["status"].isin(statuses)]
        st.dataframe(
            filtered[["id", "waste_type", "location", "quantity",
                      "preferred_date", "status", "created_at"]],
            use_container_width=True,
            hide_index=True
        )

elif page == "Admin Panel":
    st.markdown("### Admin management panel")
    reports = fetch_reports()
    summary = get_dashboard_summary()

    m1, m2, m3 = st.columns(3)
    m1.metric("All requests", summary["total"])
    m2.metric("Awaiting collection", summary["pending"])
    m3.metric("Completed collections", summary["completed"])

    if reports.empty:
        st.info("There are no requests to manage yet.")
    else:
        left, right = st.columns(2)
        with left:
            category_data = (
                reports.groupby("waste_type").size()
                .reset_index(name="Requests")
            )
            st.plotly_chart(
                px.bar(category_data, x="waste_type", y="Requests",
                       title="Requests by waste category"),
                use_container_width=True
            )
        with right:
            status_data = (
                reports.groupby("status").size()
                .reset_index(name="Requests")
            )
            st.plotly_chart(
                px.pie(status_data, names="status", values="Requests",
                       title="Collection request status", hole=0.4),
                use_container_width=True
            )

        st.markdown("### Update request status")
        selected_id = st.selectbox("Select request ID", reports["id"].tolist())
        selected = reports[reports["id"] == selected_id].iloc[0]
        st.write(f"**{selected['waste_type']}** at **{selected['location']}**")
        status_options = ["Pending", "In Progress", "Completed"]
        new_status = st.selectbox(
            "New status",
            status_options,
            index=status_options.index(selected["status"])
        )
        if st.button("Save status", type="primary"):
            update_report_status(int(selected_id), new_status)
            st.success("Request status updated.")
            st.rerun()

        st.markdown("### Remove an incorrect test request")
        delete_id = st.selectbox(
            "Select request ID to delete",
            reports["id"].tolist(),
            key="delete_request_id"
        )
        if st.button("Delete selected request"):
            delete_report(int(delete_id))
            st.success("Request deleted.")
            st.rerun()

        st.download_button(
            "Download all requests as CSV",
            data=export_reports(),
            file_name="waste_collection_requests.csv",
            mime="text/csv"
        )

st.divider()
st.caption("EcoTrack prototype • Data is stored locally in an SQLite database.")
