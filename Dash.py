import streamlit as st
import pandas as pd
import numpy as np
import matplotlib.pyplot as plt
import seaborn as sns
import plotly.express as px

company_list = [
    r'C:\\Users\\PC\\Desktop\\Udemy\\S&P_resources\\individual_stocks_5yr\\AAPL_data.csv' , 
    r'C:\\Users\\PC\\Desktop\\Udemy\\S&P_resources\\individual_stocks_5yr\\AMZN_data.csv' , 
    r'C:\\Users\\PC\\Desktop\\Udemy\\S&P_resources\\individual_stocks_5yr\\GOOG_data.csv' , 
    r'C:\\Users\\PC\\Desktop\\Udemy\\S&P_resources\\individual_stocks_5yr\\MSFT_data.csv'
    
]
df = pd.concat((pd.read_csv(file) for file in company_list), ignore_index=True)
df['date'] = pd.to_datetime(df['date'])
tech_list = df["Name"].unique()




st.set_page_config(page_title="Stocks Analysis Dashboard", page_icon=":bar_chart:", layout="wide")
st.title("Tech Stocks Analysis")
st.sidebar.title("Choose a company")

selected_company = st.sidebar.selectbox("Select a Stock", tech_list)
company_df = df[df["Name"] == selected_company]
company_df.sort_values(by="date", inplace=True)
##1st plot
st.subheader(f"1. {selected_company} Closing Price Over Time")
fig = px.line(company_df, x="date", y="close", title=f"{selected_company} Closing Price Over Time")
st.plotly_chart(fig,use_container_width=True)

#2nd plot
st.subheader(f"2. {selected_company} Closing Price with Moving Averages")
ma_day = [10,20,30]

for ma in ma_day:
    company_df['close_'+str(ma)] = company_df['close'].rolling(ma).mean()

fig2= px.line(company_df, x="date", y=["close",'close_10','close_20','close_30'])
st.plotly_chart(fig2,use_container_width=True)

#3rd plot
st.subheader(f"3. {selected_company} Closing Price Distribution")
fig3 = px.histogram(company_df, x="close", nbins=30, title=f"{selected_company} Closing Price Distribution")
st.plotly_chart(fig3,use_container_width=True)

#4th plot

## Plotting Line-plot of "date" vs "Daily return(in %)"..
st.subheader(f"4. {selected_company} Daily Return Over Time")
company_df['Daily return %'] = company_df['close'].pct_change()*100
fig4 = px.line(company_df, x='date', y='Daily return %')
fig4.update_layout(title=f"{selected_company} Daily Return Over Time")
st.plotly_chart(fig4,use_container_width=True)

#5th plot Performing resampling analysis of closing price
st.subheader(f"5. {selected_company} Resampling Closing Price")
company_df.set_index('date', inplace=True)
time_frame = st.radio("Select Time Frame", ["monthly", "quarterly", "yearly"])

if time_frame == "monthly":
    resampled_df = company_df['close'].resample("M").mean()
elif time_frame == "quarterly":
    resampled_df = company_df['close'].resample("Q").mean()
else:
    resampled_df = company_df['close']  .resample("Y").mean()

fg5 = px.line(resampled_df,
     x=resampled_df.index, y="close", title=f"{selected_company} Resampled Closing Price ({time_frame.capitalize()})")
st.plotly_chart(fg5,use_container_width=True)

#6th plot 6.. Whether closing prices of these tech companies (Amazon,Apple,Google,Microsoft) are correlated or not !
app = pd.read_csv(company_list[0])
amzn = pd.read_csv(company_list[1])
google = pd.read_csv(company_list[2])
msft = pd.read_csv(company_list[3])
closing_price = pd.DataFrame()
closing_price['Apple'] = app['close']
closing_price['Amazon'] = amzn['close']
closing_price['Google'] = google['close']
closing_price['Microsoft'] = msft['close']
st.subheader("6. Correlation between Closing Prices of Tech Companies")
sns.set_style("whitegrid")
sns.set_palette("viridis")

# Création du pairplot
g = sns.pairplot(
    closing_price,
    kind="scatter",    # Ajoute un scatter plot
    diag_kind="kde",   # Courbes lissées sur la diagonale
    markers="o",
    plot_kws={"alpha": 0.7, "s": 40},  # Transparence et taille des points
    diag_kws={"shade": True},
    corner=True        # Affiche seulement le triangle inférieur pour plus de lisibilité
)
# Affichage
st.pyplot(g.fig)

fig6, ax = plt.subplots()
sns.heatmap(closing_price.corr(), annot=True, fmt=".2f", cmap="coolwarm", ax=ax)
st.pyplot(fig6)

