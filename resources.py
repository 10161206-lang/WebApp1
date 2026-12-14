import streamlit as st
import backend
import pandas as pd
# Title
st.title("Resources")


# Header
st.header("Learn More About Potholes")
st.write("These websites explain how potholes form and show where they are in Philadelphia:")
st.markdown(
    """
    * Maryland Department of Transportation State Highway Administration. "Potholes." *MDOT SHA*, https://roads.maryland.gov/mdotsha/pages/index.aspx?PageId=815. Accessed 7 Dec. 2026.
    * Pennsylvania Department of Transportation. "How Potholes Form." *PennDOT*, https://www.penndot.gov/about-us/MaintenanceActivities/Documents/pothole.pdf. Accessed 7 Dec. 2026.
    * "Philadelphia's Pothole Problems." *Axios Philadelphia*, 13 Mar. 2023, https://www.axios.com/local/philadelphia/2023/03/13/philadelphia-worst-potholes-problems. Accessed 7 Dec. 2026.
    * Philadelphia Streets Department. *StreetSmartPHL*. City of Philadelphia, https://streetsmartphl.phila.gov. Accessed 7 Dec. 2026.
    * Savage, Henry, and Lizzie Mulvey. "Where Potholes Rule: Ranking Philly's Most Plagued Neighborhoods." *The Philadelphia Inquirer*, 19 May 2025, https://www.inquirer.com/news/philadelphia/a/philadelphia-potholes-map-city-streets-repairs-damage-20250519.html. Accessed 7 Dec. 2026.
    """
)

st.divider()


# Head Title
st.header("Sources")
st.markdown(
    """
    * American Automobile Association. "Pothole Damage Costs U.S. Drivers Billions Annually." *AAA NewsRoom*, 2022, https://newsroom.aaa.com/. Accessed 30 Nov. 2026.
    * City of Philadelphia. "Report a Pothole." *Phila.gov*, City of Philadelphia Streets Department, https://www.phila.gov/services/streets-sidewalks-alleys/report-a-problem-on-a-city-street-sidewalk-or-alley/report-a-pothole/. Accessed 30 Nov. 2026.
    * Federal Highway Administration. *Pothole Primer: A Public Administrator's Guide to Understanding and Managing the Pothole Problem*. U.S. Department of Transportation, https://www.fhwa.dot.gov/. Accessed 30 Nov. 2026.
    * National Asphalt Pavement Association. *Best Practices for Pothole Repair and Pavement Preservation*. NAPA, https://www.asphaltpavement.org/. Accessed 30 Nov. 2026.
    * OpenDataPhilly. "311 Service and Information Requests." *OpenDataPhilly*, City of Philadelphia, https://opendataphilly.org/datasets/311-service-and-information-requests/. Accessed 30 Nov. 2026.
    """
)