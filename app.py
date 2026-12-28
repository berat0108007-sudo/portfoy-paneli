import streamlit as st
import yfinance as yf
import matplotlib.pyplot as plt
import matplotlib.dates as mdates
from datetime import datetime

st.set_page_config(page_title="Portfoy Paneli", page_icon="📈", layout="wide")

st.title("📈 Kisisel Portfoy & Kar Takip Paneli")

# Sol ayar paneli
st.sidebar.header("Portfoy Bilgileri")
sembol = st.sidebar.text_input("Hisse Sembolu", value="NVDA").upper()
alis = st.sidebar.number_input("Alis Fiyati ($)", value=133.28, step=0.5, format="%.2f")
yatirim = st.sidebar.number_input("Yatirim Tutari ($)", value=1332.80, step=10.0, format="%.2f")
donem = st.sidebar.selectbox("Grafik Suresi", ["1mo", "3mo", "6mo", "1y"], index=1)

if st.sidebar.button("🔄 Veriyi Yenile"):
    st.rerun()

# Veriyi cek
hisse = yf.Ticker(sembol)
gecmis = hisse.history(period=donem)

if gecmis.empty:
    st.error("Bu sembol icin veri bulunamadi. Ornek: NVDA, AAPL, TSLA")
    st.stop()

guncel = gecmis["Close"].iloc[-1]
adet = yatirim / alis if alis > 0 else 0
yeni_deger = adet * guncel
kar_zarar = yeni_deger - yatirim
yuzde = (kar_zarar / yatirim) * 100 if yatirim > 0 else 0

# Ustte 3 buyuk metrik karti
col1, col2, col3, col4 = st.columns(4)
col1.metric("Hisse", f"${sembol}", f"Adet: {adet:.2f}")
col2.metric("Son Fiyat", f"${guncel:.2f}")
col3.metric("Guncel Deger", f"${yeni_deger:.2f}")
col4.metric("Kar / Zarar", f"${kar_zarar:+.2f}", f"%{yuzde:+.2f}")

st.caption(f"Son guncelleme: {datetime.now().strftime('%H:%M:%S')} (Kaynak: Yahoo Finance)")

# Koyu temali grafik
plt.style.use("dark_background")
fig, ax = plt.subplots(figsize=(12, 5))
fig.patch.set_facecolor("#0e1117")
ax.set_facecolor("#0e1117")
ax.grid(True, color="#262730", linestyle="--", linewidth=0.7)

ax.plot(gecmis.index, gecmis["Close"], color="#58a6ff", linewidth=2, label=f"{sembol} Kapanis")
ax.axhline(y=alis, color="#ff7b72", linestyle="--", linewidth=1.4, label=f"Alis (${alis:.2f})")

ax.fill_between(gecmis.index, gecmis["Close"], alis,
                where=(gecmis["Close"] >= alis), color="#2ea043", alpha=0.22, interpolate=True)
ax.fill_between(gecmis.index, gecmis["Close"], alis,
                where=(gecmis["Close"] < alis), color="#f85149", alpha=0.22, interpolate=True)

ax.set_ylabel("Fiyat ($)")
ax.legend(loc="upper left", facecolor="#161b22", edgecolor="#30363d")
ax.xaxis.set_major_formatter(mdates.DateFormatter("%d %b"))
plt.xticks(rotation=25)
plt.tight_layout()

st.pyplot(fig)
