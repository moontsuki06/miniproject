import streamlit as st #dashboard
import pandas as pd #file excel yg dh cleaning
import seaborn as sns
import matplotlib.pyplot as plt #buat graf
import numpy as np
import plotly.express as px   #buat graf,,

#st.image(r'C:\Users\welcome\Desktop\BSMS1306\streamlit\Header.png')  #klu nk masukkan image( location)
#st.image('comel.jpg') #image(file gmbr)


st.date_input("Select a date")

st.title("""Welcome to my Dashboard
This is my first time using streamlit.""")

#upload data
#upload_file = st.file_uploader("Please upload here:", type = 'csv')


#df = pd.read_csv(r"C:\Users\welcome\Desktop\BSMS1306\streamlit\Tips.csv")
df = pd.read_csv("Social_Media_Effects.csv")
#df = pd.read_csv(upload_file)

#show data
st.subheader("Raw Data")
st.write(df)

#OBJECTIVE 1


# Load dataset
DF = pd.read_csv("Social_Media_Effects.csv")

st.title("Mini Project: Social Media & Gadget Addiction")

# --- Daily Social Media Hours by Age ---
grouped_data = DF.groupby('Age')['Daily social media(h)'].mean()
fig1, ax1 = plt.subplots()
grouped_data.plot(kind='bar', ax=ax1)
ax1.set_title('Daily Social Media Hours by Age')
ax1.set_ylabel('Hours')
st.pyplot(fig1)

# --- Gadget Addiction by Age ---
add = DF.groupby('Age')['Gadget_addiction'].mean()
fig2, ax2 = plt.subplots()
add.plot(kind='bar', ax=ax2, color='orange')
ax2.set_title('Gadget Addiction by Age')
ax2.set_ylabel('Addiction Level')
st.pyplot(fig2)

# --- Platform Usage Distribution ---
platform_counts = DF['Platform usage'].value_counts()
fig3, ax3 = plt.subplots()
platform_counts.plot(kind='pie', ax=ax3, autopct='%1.0f%%')
ax3.set_title('Platform Usage Distribution')
ax3.set_ylabel('')
st.pyplot(fig3)



# Load dataset
df = pd.read_csv("Social_Media_Effects.csv")  # tukar ikut nama file anda

st.title("Relationship Between Social Media Hours and Mental Health")

# Scatter Plot: Social Media Hours vs Mental Health
fig, ax = plt.subplots()
sns.scatterplot(
    x="Daily social media(h)", 
    y="Mental Health",
    hue="Gender", 
    data=df, 
    palette={"male": "green", "female": "pink"},
    ax=ax
)

ax.set_title("Relationship Between Social Media Hours and Mental Health")
ax.set_xlabel("Daily Social Media Hours")
ax.set_ylabel("Mental Health Score")

st.pyplot(fig)



#OBJECTIVE 2


# Load dataset
df = pd.read_csv("Social_Media_Effects.csv")

st.title("Average Sleep, CGPA, and Stress by Age")

# Kira purata ikut Age
avg_by_age = df.groupby("Age")[["Sleep(h)", "CGPA", "Stress"]].mean().round(2).reset_index()

# Papar data table
st.subheader("Data Table")
st.dataframe(avg_by_age)

# Plot line chart
fig, ax = plt.subplots(figsize=(10,6))
ax.plot(avg_by_age["Age"], avg_by_age["Sleep(h)"], marker="o", color="blue", label="Average Sleep Hours")
ax.plot(avg_by_age["Age"], avg_by_age["CGPA"], marker="s", color="green", label="Average CGPA")
ax.plot(avg_by_age["Age"], avg_by_age["Stress"], marker="^", color="red", label="Average Stress")

ax.set_title("Average Sleep, CGPA, and Stress by Age")
ax.set_xlabel("Age")
ax.set_ylabel("Values (rounded)")
ax.legend()
ax.grid(True, linestyle="--", alpha=0.6)

st.pyplot(fig)




# Load dataset
df = pd.read_csv("Social_Media_Effects.csv")

st.title("Average CGPA and Stress by Sleep Category")

# Buat kategori tidur
def categorize_sleep(hours):
    if hours < 5:
        return "Poor Sleep"
    elif 5 <= hours < 7:
        return "Moderate Sleep"
    else:
        return "Good Sleep"

df["Sleep_Category"] = df["Sleep(h)"].apply(categorize_sleep)

# Rata-rata CGPA dan Stress ikut kategori tidur
avg_values = df.groupby("Sleep_Category")[["CGPA", "Stress"]].mean().round(2).reset_index()

# Papar data table
st.subheader("Data Table")
st.dataframe(avg_values)

# Side-by-side bar chart
x = np.arange(len(avg_values["Sleep_Category"]))  # posisi kategori
width = 0.35  # lebar bar

fig, ax = plt.subplots(figsize=(8,6))
ax.bar(x - width/2, avg_values["CGPA"], width, label="Average CGPA", color="skyblue")
ax.bar(x + width/2, avg_values["Stress"], width, label="Average Stress", color="salmon")

ax.set_xticks(x)
ax.set_xticklabels(avg_values["Sleep_Category"])
ax.set_title("Average CGPA and Stress by Sleep Category")
ax.set_xlabel("Sleep Category")
ax.set_ylabel("Values")
ax.legend()

st.pyplot(fig)



#OBJECTIVE 3

# Load dataset
df = pd.read_csv("Social_Media_Effects.csv")

st.title("Average Movement and Mental Health by Age")

# Kira purata Movement dan Mental Health ikut Age
avg_data = df.groupby("Age")[["Movement(h)", "Mental Health"]].mean().reset_index()

# Papar data table
st.subheader("Data Table")
st.dataframe(avg_data)

# Plot grouped bar chart
bar_width = 0.35
ages = avg_data["Age"]

fig, ax = plt.subplots(figsize=(10,6))
ax.bar(ages - bar_width/2, avg_data["Movement(h)"], 
       width=bar_width, color="skyblue", label="Average Movement (h)")
ax.bar(ages + bar_width/2, avg_data["Mental Health"], 
       width=bar_width, color="lightgreen", label="Average Mental Health")

ax.set_xlabel("Age")
ax.set_ylabel("Average Value")
ax.set_title("Average Movement and Mental Health by Age")
ax.legend()
ax.set_xticks(ages)

st.pyplot(fig)





# Load dataset
df = pd.read_csv("Social_Media_Effects.csv")

st.title("Average Mental Health by Sociability Level")

# Kira purata Mental Health ikut Sociability_Level
avg_data = df.groupby("Sociability_Level")["Mental Health"].mean().reset_index()

# Papar data table
st.subheader("Data Table")
st.dataframe(avg_data)

# Plot pie chart
fig, ax = plt.subplots(figsize=(7,7))
ax.pie(
    avg_data["Mental Health"],
    labels=avg_data["Sociability_Level"],
    autopct="%.2f%%",
    colors=["pink","lightgreen","skyblue"],
    startangle=90
)

ax.set_title("Average Mental Health by Sociability Level")
st.pyplot(fig)






# Load dataset
df = pd.read_csv("Social_Media_Effects.csv")

st.title("Mental Health by Sociability Level (Sorted High → Low)")

# Susun ikut Mental Health (descending)
df_sorted = df.sort_values(by="Mental Health", ascending=False)

# Plot bar chart interaktif
fig = px.bar(
    df_sorted,
    x="Sociability_Level",
    y="Mental Health",
    hover_data=["Age","Gender","Daily social media(h)"],
    color="Sociability_Level",
    title="Mental Health by Sociability Level (Sorted High → Low)",
    height=700
)

st.plotly_chart(fig)

