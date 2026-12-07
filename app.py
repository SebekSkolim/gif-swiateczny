
import streamlit as st
import matplotlib.pyplot as plt
import matplotlib.patches as patches
import random

# ==========================================
# 1. KONFIGURACJA STREAMLIT
# ==========================================

st.set_page_config(
    page_title="Wesołych Świąt!",
    page_icon="☃️",
    layout="centered"
)

st.title("🎄 Wesołych Świąt! 🎄")
st.write("Zimowa kraina z bałwankiem, prezentami i padającym śniegiem ☃️")

# ==========================================
# 2. ŻYCZENIA DLA UŻYTKOWNIKA
# ==========================================

imie = st.text_input("Jak masz na imię?", placeholder="Wpisz swoje imię")

if st.button("🎁 Przygotuj życzenia"):
    if imie.strip():
        zyczenia = f"Wesołych Świąt, {imie.strip()}!"
        st.success(zyczenia)
        st.write("Życzę Ci dużo radości, zdrowia i magicznych chwil! ❤️")
    else:
        st.warning("Wpisz swoje imię!")

# ==========================================
# 3. PRZYCISK NOWEGO ŚNIEGU
# ==========================================

if st.button("❄️ Nowy śnieg"):
    st.rerun()

# ==========================================
# 4. USTAWIENIA RYSUNKU
# ==========================================

fig, ax = plt.subplots(figsize=(9, 10))

ax.set_facecolor("#102A43")
fig.patch.set_facecolor("#102A43")

ax.set_xlim(0, 10)
ax.set_ylim(0, 12)
ax.axis("off")

# ==========================================
# 5. FUNKCJA RYSUJĄCA PŁATKI ŚNIEGU
# ==========================================

def rysuj_snieg(x, y, rozmiar):
    ax.text(
        x, y, "*",
        fontsize=rozmiar,
        color="white",
        ha="center",
        va="center"
    )

# ==========================================
# 6. ŚWIĄTECZNE TŁO
# ==========================================

# Księżyc
ksiezyc = patches.Circle(
    (8.5, 10.5), 0.6,
    color="#FFD166"
)
ax.add_patch(ksiezyc)

# Gwiazdki
for i in range(25):
    x = random.uniform(0.3, 9.7)
    y = random.uniform(7.5, 11.8)

    if i % 2 == 0:
        ax.scatter(x, y, color="#FFD166", s=20)
    else:
        ax.scatter(x, y, color="white", s=10)

# Śnieg na ziemi
ziemia = patches.Rectangle(
    (0, 0), 10, 2,
    color="#EAF6FF"
)
ax.add_patch(ziemia)

# ==========================================
# 7. RYSOWANIE BAŁWANA
# ==========================================

# Dolna kula
dolna_kula = patches.Circle(
    (5, 2.8), 1.65,
    facecolor="white",
    edgecolor="#B8DCEB",
    linewidth=3
)
ax.add_patch(dolna_kula)

# Środkowa kula
srodkowa_kula = patches.Circle(
    (5, 5.3), 1.25,
    facecolor="white",
    edgecolor="#B8DCEB",
    linewidth=3
)
ax.add_patch(srodkowa_kula)

# Głowa
glowa = patches.Circle(
    (5, 7.4), 0.95,
    facecolor="white",
    edgecolor="#B8DCEB",
    linewidth=3
)
ax.add_patch(glowa)

# ==========================================
# 8. CZAPKA MIKOŁAJA
# ==========================================

czapka = patches.Polygon(
    [(4.15, 8.05), (4.35, 9.7),
     (6.2, 8.2), (5.9, 8.05)],
    closed=True,
    facecolor="#D62828",
    edgecolor="#8B0000",
    linewidth=2
)
ax.add_patch(czapka)

# Pompon
pompon = patches.Circle(
    (4.35, 9.7), 0.18,
    color="white"
)
ax.add_patch(pompon)

# Obszycie
obszycie = patches.Rectangle(
    (4.05, 7.95), 1.95, 0.25,
    facecolor="white",
    edgecolor="#B8DCEB",
    linewidth=1
)
ax.add_patch(obszycie)

# ==========================================
# 9. TWARZ BAŁWANA
# ==========================================

# Oczy
for x in [4.65, 5.35]:
    oko = patches.Circle(
        (x, 7.55), 0.09,
        color="black"
    )
    ax.add_patch(oko)

# Nos z marchewki
nos = patches.Polygon(
    [(5, 7.3), (5, 7.05), (5.9, 7.25)],
    closed=True,
    facecolor="#FF8C00",
    edgecolor="#D2691E",
    linewidth=2
)
ax.add_patch(nos)

# Uśmiech
for x, y in [
    (4.65, 6.95), (4.85, 6.82),
    (5.1, 6.78), (5.35, 6.85)
]:
    usmiech = patches.Circle(
        (x, y), 0.045,
        color="black"
    )
    ax.add_patch(usmiech)

# ==========================================
# 10. GUZIKI
# ==========================================

for y in [5.6, 5.1, 4.6, 3.8, 3.2, 2.6]:
    guzik = patches.Circle(
        (5, y), 0.11,
        facecolor="#222222",
        edgecolor="#FFD166",
        linewidth=1
    )
    ax.add_patch(guzik)

# ==========================================
# 11. SZALIK
# ==========================================

szalik = patches.Rectangle(
    (4.05, 6.15), 1.9, 0.3,
    facecolor="#D62828",
    edgecolor="#8B0000",
    linewidth=2
)
ax.add_patch(szalik)

szalik_zwis = patches.Rectangle(
    (5.55, 5.35), 0.3, 0.95,
    facecolor="#D62828",
    edgecolor="#8B0000",
    linewidth=2
)
ax.add_patch(szalik_zwis)

# Frędzle
for y in [5.4, 5.55]:
    ax.plot(
        [5.55, 5.85],
        [y, y - 0.15],
        color="#FFD166",
        linewidth=2
    )

# ==========================================
# 12. RĘCE Z GAŁĘZI
# ==========================================

# Lewa ręka
ax.plot(
    [3.9, 2.8, 2.3],
    [5.5, 6.0, 6.4],
    color="#704214",
    linewidth=5
)

# Prawa ręka
ax.plot(
    [6.1, 7.2, 7.7],
    [5.5, 6.0, 6.4],
    color="#704214",
    linewidth=5
)

# Dodatkowe gałązki
ax.plot(
    [2.8, 2.5],
    [6.0, 6.4],
    color="#704214",
    linewidth=3
)

ax.plot(
    [7.2, 7.5],
    [6.0, 6.4],
    color="#704214",
    linewidth=3
)

# ==========================================
# 13. PREZENTY ŚWIĄTECZNE 🎁
# ==========================================

# Pierwszy prezent - czerwony
prezent1 = patches.Rectangle(
    (0.8, 0.3), 1.3, 1.1,
    facecolor="#D62828",
    edgecolor="#FFD166",
    linewidth=3
)
ax.add_patch(prezent1)

# Wstążka pierwszego prezentu
ax.plot(
    [1.45, 1.45], [0.3, 1.4],
    color="#FFD166",
    linewidth=5
)
ax.plot(
    [0.8, 2.1], [0.85, 0.85],
    color="#FFD166",
    linewidth=5
)

# Kokarda pierwszego prezentu
ax.plot(
    [1.45, 1.2, 1.3, 1.45, 1.6, 1.7, 1.45],
    [1.4, 1.65, 1.8, 1.55, 1.8, 1.65, 1.4],
    color="#FFD166",
    linewidth=3
)

# Drugi prezent - zielony
prezent2 = patches.Rectangle(
    (7.8, 0.3), 1.3, 1.1,
    facecolor="#2A9D8F",
    edgecolor="#FFD166",
    linewidth=3
)
ax.add_patch(prezent2)

# Wstążka drugiego prezentu
ax.plot(
    [8.45, 8.45], [0.3, 1.4],
    color="#FFD166",
    linewidth=5
)
ax.plot(
    [7.8, 9.1], [0.85, 0.85],
    color="#FFD166",
    linewidth=5
)

# Kokarda drugiego prezentu
ax.plot(
    [8.45, 8.2, 8.3, 8.45, 8.6, 8.7, 8.45],
    [1.4, 1.65, 1.8, 1.55, 1.8, 1.65, 1.4],
    color="#FFD166",
    linewidth=3
)

# Trzeci prezent - złoty
prezent3 = patches.Rectangle(
    (2.1, 0.2), 0.9, 0.75,
    facecolor="#FFD166",
    edgecolor="#D62828",
    linewidth=2
)
ax.add_patch(prezent3)

# Wstążka trzeciego prezentu
ax.plot(
    [2.55, 2.55], [0.2, 0.95],
    color="#D62828",
    linewidth=4
)
ax.plot(
    [2.1, 3.0], [0.58, 0.58],
    color="#D62828",
    linewidth=4
)

# Napis świąteczny
ax.text(
    5, 1.5,
    "HO! HO! HO!",
    fontsize=15,
    color="#D62828",
    fontweight="bold",
    ha="center"
)

# ==========================================
# 14. PŁATKI ŚNIEGU
# ==========================================

for i in range(60):
    x = random.uniform(0, 10)
    y = random.uniform(0, 12)
    rozmiar = random.randint(10, 22)

    if y > 8:
        rozmiar += 5

    rysuj_snieg(x, y, rozmiar)

# ==========================================
# 15. NAPISY ŚWIĄTECZNE
# ==========================================

ax.text(
    5, 11.3,
    "WESOŁYCH ŚWIĄT!",
    fontsize=22,
    color="#FFD166",
    fontweight="bold",
    ha="center"
)

ax.text(
    5, 0.7,
    "Magicznych i śnieżnych Świąt!",
    fontsize=13,
    color="#102A43",
    fontweight="bold",
    ha="center"
)

# ==========================================
# 16. WYŚWIETLENIE RYSUNKU
# ==========================================

st.pyplot(fig)

plt.close(fig)

st.success("❄️ Życzymy magicznych i śnieżnych Świąt! 🎅🎁")
