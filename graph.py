import pandas as pd
import matplotlib.pyplot as plt

# 1. Excel dosyasını oku
file_path = "ARKA SOKAKLAR BÜTÜN BÖLÜMLER _ FULL HD.xlsx"
df = pd.read_excel(file_path, sheet_name="Playlist data")

# 2. Bölüm numarasını Title sütunundan çıkar ve sırala
df["Episode"] = df["Title"].str.extract(r"(\d+)")[0].astype(int)
df = df.sort_values("Episode").reset_index(drop=True)

# 3. Sezon numarasını 'SEZON FİNALİ' ifadelerine göre otomatik belirle
is_finale = df["Title"].str.contains("SEZON FİNALİ", case=False, na=False)
df["Season"] = is_finale.shift(1, fill_value=False).cumsum() + 1

# 4. Aşırı kısa/hatalı video süresini (513. bölüm: 26.12 dk) filtrele
df_clean = df[df["Duration in minutes"] >= 50].copy()

# Not: Örnek grafiklerdeki gibi yalnızca ilk 19 sezonu çizmek isterseniz
# aşağıdaki satırın başındaki '#' işaretini kaldırabilirsiniz:
# df_clean = df_clean[df_clean["Season"] <= 19]

# Sezon bazlı ortalama ve standart sapma hesapla
season_stats = (
    df_clean.groupby("Season")["Duration in minutes"]
    .agg(["mean", "std"])
    .reset_index()
)

# =============================================================================
# GRAFİK 1: Sezonlara Göre Ortalama ve Standart Sapma (a.pdf)
# =============================================================================
fig1, ax1 = plt.subplots(figsize=(12, 5.5))

ax1.grid(True, color="#d3d3d3", linestyle="-", linewidth=0.8, zorder=0)
for spine in ax1.spines.values():
    spine.set_edgecolor("#cccccc")
    spine.set_linewidth(1.0)

# Standart sapma hata çubukları (kırmızı)
ax1.errorbar(
    season_stats["Season"],
    season_stats["mean"],
    yerr=season_stats["std"],
    fmt="none",
    ecolor="#e31a1c",
    elinewidth=2.2,
    capsize=8,
    capthick=2.2,
    zorder=2,
)

# Ortalama çizgisi ve noktaları (mavi)
ax1.plot(
    season_stats["Season"],
    season_stats["mean"],
    color="#3b7db5",
    linewidth=2.5,
    marker="o",
    markersize=10,
    zorder=3,
)

# Değer etiketlerini tek sezonlarda yukarı, çift sezonlarda aşağı yerleştir
for _, row in season_stats.iterrows():
    season = int(row["Season"])
    mean_val = row["mean"]
    std_val = row["std"]

    if season % 2 == 1:
        y_pos = mean_val + std_val + 4.0
        va = "bottom"
    else:
        y_pos = mean_val - std_val - 4.0
        va = "top"

    ax1.text(
        season,
        y_pos,
        f"{mean_val:.1f}",
        ha="center",
        va=va,
        fontsize=10,
        fontweight="bold",
        color="#222222",
        bbox=dict(
            boxstyle="square,pad=0.2",
            facecolor="#ffffcc",
            edgecolor="none",
            alpha=0.85,
        ),
        zorder=4,
    )

ax1.set_title("Episode Durations by Season - Average and Std Deviation", fontsize=14, pad=12)
ax1.set_xlabel("Season", fontsize=12, labelpad=8)
ax1.set_ylabel("Duration (minutes)", fontsize=12, labelpad=8)
ax1.set_xticks(season_stats["Season"])
ax1.set_xlim(0.2, season_stats["Season"].max() + 0.8)
ax1.set_ylim(
    (season_stats["mean"] - season_stats["std"]).min() - 14,
    (season_stats["mean"] + season_stats["std"]).max() + 14,
)
ax1.tick_params(axis="both", labelsize=11, length=0)

plt.tight_layout()
plt.savefig("grafik_1_sezon_ortalamalari.pdf", dpi=300)
plt.show()

# =============================================================================
# GRAFİK 2: Bölüm Süresi Dağılımı (b.pdf)
# =============================================================================
fig2, ax2 = plt.subplots(figsize=(12, 5.5))

ax2.grid(True, color="#e0e0e0", linestyle="-", linewidth=0.8, zorder=0)
ax2.scatter(
    df_clean["Episode"],
    df_clean["Duration in minutes"],
    s=90,
    c="blue",
    alpha=0.55,
    edgecolors="#333333",
    linewidths=1.2,
    zorder=3,
)

ax2.set_title("Arka Sokaklar - Episode Duration Distribution", fontsize=14, pad=12)
ax2.set_xlabel("Episode Number", fontsize=12, labelpad=8)
ax2.set_ylabel("Duration (Minutes)", fontsize=12, labelpad=8)
ax2.tick_params(axis="both", labelsize=11)

plt.tight_layout()
plt.savefig("grafik_2_bolum_dagilimi.pdf", dpi=300)
plt.show()