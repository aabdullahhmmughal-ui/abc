# app.py

import streamlit as st

# Page Config
st.set_page_config(
    page_title="Mechanical Unit Converter & Density Checker",
    page_icon="⚙️",
    layout="centered"
)

# Header
st.title("⚙️ Mechanical Unit Converter & Material Density Checker")

st.markdown("### Student Information")
st.write("**Full Name:** Muhammad Abdullah")
st.write("**Roll Number:** 25-ME-51")

st.markdown("---")

# Sidebar
option = st.sidebar.selectbox(
    "Choose Tool",
    ["Unit Converter", "Material Density Checker"]
)

# ---------------- UNIT CONVERTER ---------------- #

if option == "Unit Converter":

    st.header("🔄 Mechanical Unit Converter")

    conversion_type = st.selectbox(
        "Select Conversion Type",
        ["Length", "Pressure", "Temperature"]
    )

    # Length Converter
    if conversion_type == "Length":

        value = st.number_input("Enter Value", value=0.0)

        from_unit = st.selectbox(
            "From",
            ["Meter", "Centimeter", "Millimeter"]
        )

        to_unit = st.selectbox(
            "To",
            ["Meter", "Centimeter", "Millimeter"]
        )

        # Convert to meters first
        conversion_to_meter = {
            "Meter": 1,
            "Centimeter": 0.01,
            "Millimeter": 0.001
        }

        value_in_meters = value * conversion_to_meter[from_unit]
        result = value_in_meters / conversion_to_meter[to_unit]

        st.success(f"Converted Value: {result:.4f} {to_unit}")

    # Pressure Converter
    elif conversion_type == "Pressure":

        value = st.number_input("Enter Pressure Value", value=0.0)

        from_unit = st.selectbox(
            "From Pressure Unit",
            ["Pascal", "kPa", "Bar"]
        )

        to_unit = st.selectbox(
            "To Pressure Unit",
            ["Pascal", "kPa", "Bar"]
        )

        conversion_to_pascal = {
            "Pascal": 1,
            "kPa": 1000,
            "Bar": 100000
        }

        value_in_pascal = value * conversion_to_pascal[from_unit]
        result = value_in_pascal / conversion_to_pascal[to_unit]

        st.success(f"Converted Pressure: {result:.4f} {to_unit}")

    # Temperature Converter
    elif conversion_type == "Temperature":

        value = st.number_input("Enter Temperature", value=0.0)

        from_unit = st.selectbox(
            "From Temperature Unit",
            ["Celsius", "Fahrenheit", "Kelvin"]
        )

        to_unit = st.selectbox(
            "To Temperature Unit",
            ["Celsius", "Fahrenheit", "Kelvin"]
        )

        # Convert to Celsius first
        if from_unit == "Celsius":
            celsius = value
        elif from_unit == "Fahrenheit":
            celsius = (value - 32) * 5/9
        else:
            celsius = value - 273.15

        # Convert from Celsius to target
        if to_unit == "Celsius":
            result = celsius
        elif to_unit == "Fahrenheit":
            result = (celsius * 9/5) + 32
        else:
            result = celsius + 273.15

        st.success(f"Converted Temperature: {result:.2f} {to_unit}")

# ---------------- DENSITY CHECKER ---------------- #

elif option == "Material Density Checker":

    st.header("🧱 Material Density Checker")

    materials = {
        "Steel": 7850,
        "Aluminum": 2700,
        "Copper": 8960,
        "Brass": 8500,
        "Cast Iron": 7200
    }

    material = st.selectbox(
        "Select Material",
        list(materials.keys())
    )

    density = materials[material]

    st.info(f"Density of {material}: {density} kg/m³")

    # Simple Classification
    if density > 8000:
        st.success("This is a HIGH density material.")
    elif density > 5000:
        st.warning("This is a MEDIUM density material.")
    else:
        st.error("This is a LOW density material.")

st.markdown("---")
st.caption("Developed using Streamlit & GitHub")
