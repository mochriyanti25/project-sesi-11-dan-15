"""
=================================================================
 DASHBOARD ANALISIS STREAMING MUSIK
 Tugas Sesi 15 - Dasar Pemrograman
 Nama  : Moch Riyan Fauzi
 NIM   : 20250040033
 Kelas : TI25C
=================================================================
Program ini membaca data streaming musik dari file CSV, menampilkan
statistik dasar, lalu membuat 3 visualisasi (line chart, bar chart,
pie chart) menggunakan Matplotlib.
"""

import pandas as pd
import matplotlib.pyplot as plt

# -----------------------------------------------------------------
# 1. MEMBACA DATA
# -----------------------------------------------------------------
df = pd.read_csv("data_streaming_musik.csv")

# Urutan bulan yang benar (bukan alfabetis)
urutan_bulan = ["Januari","Februari","Maret","April","Mei","Juni",
                "Juli","Agustus","September","Oktober","November","Desember"]
df["bulan"] = pd.Categorical(df["bulan"], categories=urutan_bulan, ordered=True)

print("=" * 60)
print("DASHBOARD ANALISIS STREAMING MUSIK")
print("=" * 60)
print(f"\nJumlah data (baris)   : {len(df)}")
print(f"Jumlah lagu unik      : {df['judul_lagu'].nunique()}")
print(f"Jumlah genre          : {df['genre'].nunique()}")

# -----------------------------------------------------------------
# 2. STATISTIK DASAR
# -----------------------------------------------------------------
rata_rata   = df["jumlah_play"].mean()
nilai_max   = df["jumlah_play"].max()
nilai_min   = df["jumlah_play"].min()
lagu_max    = df.loc[df["jumlah_play"].idxmax(), "judul_lagu"]
lagu_min    = df.loc[df["jumlah_play"].idxmin(), "judul_lagu"]

print("\n--- STATISTIK JUMLAH PLAY ---")
print(f"Rata-rata jumlah play : {rata_rata:,.0f}")
print(f"Nilai maksimum        : {nilai_max:,} (lagu: {lagu_max})")
print(f"Nilai minimum         : {nilai_min:,} (lagu: {lagu_min})")

# -----------------------------------------------------------------
# 3. VISUALISASI
# -----------------------------------------------------------------

# --- (a) LINE CHART: Tren total play per bulan ---
play_per_bulan = df.groupby("bulan", observed=True)["jumlah_play"].sum()

plt.figure(figsize=(9, 5))
plt.plot(play_per_bulan.index, play_per_bulan.values,
         marker="o", color="#1DB954", linewidth=2, label="Total Play")
plt.title("Tren Total Jumlah Play Musik per Bulan", fontsize=13, fontweight="bold")
plt.xlabel("Bulan")
plt.ylabel("Total Jumlah Play")
plt.xticks(rotation=45)
plt.legend()
plt.grid(alpha=0.3)
plt.tight_layout()
plt.savefig("1_line_chart_tren_bulanan.png", dpi=150)
plt.close()

# --- (b) BAR CHART: 10 lagu dengan total play tertinggi ---
play_per_lagu = (df.groupby("judul_lagu")["jumlah_play"]
                    .sum()
                    .sort_values(ascending=False)
                    .head(10))

plt.figure(figsize=(9, 5))
bars = plt.bar(play_per_lagu.index, play_per_lagu.values, color="#2E86AB", label="Total Play")
plt.title("10 Lagu dengan Total Play Terbanyak", fontsize=13, fontweight="bold")
plt.xlabel("Judul Lagu")
plt.ylabel("Total Jumlah Play")
plt.xticks(rotation=45, ha="right")
plt.legend()
plt.tight_layout()
plt.savefig("2_bar_chart_top_lagu.png", dpi=150)
plt.close()

# --- (c) PIE CHART: Kontribusi play per genre ---
play_per_genre = df.groupby("genre")["jumlah_play"].sum().sort_values(ascending=False)

plt.figure(figsize=(7, 7))
plt.pie(play_per_genre.values, labels=play_per_genre.index, autopct="%1.1f%%",
        startangle=90, colors=plt.cm.Set2.colors)
plt.title("Kontribusi Jumlah Play per Genre", fontsize=13, fontweight="bold")
plt.legend(play_per_genre.index, title="Genre", loc="best", bbox_to_anchor=(1.1, 0.9))
plt.tight_layout()
plt.savefig("3_pie_chart_genre.png", dpi=150)
plt.close()

print("\nGrafik berhasil disimpan:")
print(" - 1_line_chart_tren_bulanan.png")
print(" - 2_bar_chart_top_lagu.png")
print(" - 3_pie_chart_genre.png")

# -----------------------------------------------------------------
# 4. KESIMPULAN
# -----------------------------------------------------------------
genre_top = play_per_genre.idxmax()
lagu_top  = play_per_lagu.idxmax()
bulan_top = play_per_bulan.idxmax()
bulan_low = play_per_bulan.idxmin()

kesimpulan = f"""
--- KESIMPULAN ---
1. Total play musik cenderung meningkat pada bulan {bulan_top} dan menurun
   pada bulan {bulan_low}, menunjukkan adanya pola musiman dalam kebiasaan
   mendengarkan musik (misalnya lonjakan saat libur akhir/awal tahun).
2. Lagu "{lagu_top}" merupakan lagu dengan jumlah play tertinggi,
   menunjukkan lagu tersebut paling diminati pendengar sepanjang tahun.
3. Genre "{genre_top}" memberikan kontribusi play terbesar dibanding
   genre lain, mengindikasikan preferensi mayoritas pendengar terhadap
   genre tersebut.
4. Rata-rata jumlah play per data adalah {rata_rata:,.0f}, dengan rentang
   dari {nilai_min:,} hingga {nilai_max:,}, menunjukkan variasi popularitas
   yang cukup besar antar lagu.
"""
print(kesimpulan)

with open("kesimpulan.txt", "w") as f:
    f.write(kesimpulan)
