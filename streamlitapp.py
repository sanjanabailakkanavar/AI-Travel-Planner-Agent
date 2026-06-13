import streamlit as st

from graph import app
from pdf_generator import generate_pdf

st.set_page_config(
    page_title="AI Travel Planner",
    page_icon="✈️",
    layout="wide"
)

st.title("✈️ AI Travel Planner Agent")

st.write(
    "Plan your trip with real-time weather, attractions, hotels, restaurants, budget estimation, and a downloadable itinerary."
)

query = st.text_input(
    "Enter your trip request",
    placeholder="Plan a 5-day trip to Kashmir"
)

if st.button("Generate Itinerary"):

    if query:

        with st.spinner("Planning your trip..."):

            result = app.invoke(
                {
                    "query": query
                }
            )

            itinerary = result["itinerary"]

            st.success("✅ Trip Plan Generated!")

            st.markdown("---")

            st.subheader("📋 Travel Itinerary")

            st.markdown(itinerary)

            pdf_path = generate_pdf(
                itinerary
            )

            st.markdown("---")

            with open(
                pdf_path,
                "rb"
            ) as pdf_file:

                st.download_button(
                    label="📄 Download PDF",
                    data=pdf_file,
                    file_name="trip_itinerary.pdf",
                    mime="application/pdf"
                )

    else:

        st.warning(
            "Please enter a trip request."
        )