import streamlit as st
import pandas as pd
import plotly.express as px

# පිටුවේ සැකසුම් (Page Config)
st.set_page_config(page_title="Professional Graph Maker", layout="wide")

# මාතෘකාව (Title)
st.markdown("<h1 style='text-align: center; color: #4A90E2;'>📊 Smart Graph Designer</h1>", unsafe_allow_html=True)
st.write("---")

# වම් පැත්තේ මෙනුව (Sidebar)
st.sidebar.header("📈 ප්‍රස්ථාරයේ දත්ත ඇතුළත් කරන්න")

# දත්ත ලබා ගැනීම (Data Input)
labels = st.sidebar.text_input("නම් (Labels) - කොමාවකින් වෙන් කරන්න", "අයිතම A, අයිතම B, අයිතම C")
values = st.sidebar.text_input("අගයන් (Values) - කොමාවකින් වෙන් කරන්න", "40, 60, 80")

# ප්‍රස්ථාර වර්ගය තෝරා ගැනීම
chart_type = st.sidebar.selectbox("ප්‍රස්ථාර වර්ගය තෝරන්න", ["Bar Chart", "Line Chart", "Pie Chart", "Area Chart"])

# වර්ණ තෝරා ගැනීම
color_theme = st.sidebar.color_picker("ප්‍රස්ථාරයේ වර්ණය තෝරන්න", "#4A90E2")

# දත්ත සකස් කිරීම (Data Processing)
try:
    label_list = [x.strip() for x in labels.split(",")]
    value_list = [float(x.strip()) for x in values.split(",")]
    
    if len(label_list) != len(value_list):
        st.warning("නම් ගණන සහ අගයන් ගණන සමාන විය යුතුය!")
    else:
        df = pd.DataFrame({"Category": label_list, "Value": value_list})

        # ප්‍රස්ථාරය නිර්මාණය කිරීම (Creating Charts)
        if chart_type == "Bar Chart":
            fig = px.bar(df, x="Category", y="Value", title="ඔබේ දත්ත විශ්ලේෂණය", color_discrete_sequence=[color_theme])
        elif chart_type == "Line Chart":
            fig = px.line(df, x="Category", y="Value", title="ඔබේ දත්ත විශ්ලේෂණය", markers=True)
            fig.update_traces(line_color=color_theme)
        elif chart_type == "Pie Chart":
            fig = px.pie(df, names="Category", values="Value", title="ඔබේ දත්ත විශ්ලේෂණය")
        else:
            fig = px.area(df, x="Category", y="Value", title="ඔබේ දත්ත විශ්ලේෂණය", color_discrete_sequence=[color_theme])

        # ප්‍රස්ථාරය පෙන්වීම
        st.plotly_chart(fig, use_container_width=True)

        # දත්ත වගුවක් ලෙස පෙන්වීම
        with st.expander("දත්ත වගුව බලන්න (View Data Table)"):
            st.table(df)

except Exception as e:
    st.error(f"දත්ත ඇතුළත් කිරීමේදී දෝෂයක් පවතී: {e}")
